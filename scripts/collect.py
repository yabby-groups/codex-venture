import hashlib
import http.client
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.robotparser
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from pathlib import Path

from collection_budget import CollectionPaused, record, reserve
from public_http import request as https_request

AGENT = 'CodexVentureBot'
CATEGORIES = {'models', 'coding', 'image', 'video', 'audio', 'agents', 'open-source'}


def load(path, default):
    return json.loads(path.read_text()) if path.exists() else default


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    temporary.replace(path)


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def canonical(url):
    parts = urlsplit(url)
    if (parts.scheme != 'https' or not parts.hostname or parts.username or parts.password
            or re.search(r'[\\<>"\s\x00-\x1f]', url)):
        raise ValueError('expected a public HTTPS URL')
    query = sorted((key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True)
                   if not key.lower().startswith('utm_') and key.lower() not in {'fbclid', 'gclid'})
    return urlunsplit(('https', parts.netloc.lower(), parts.path.rstrip('/') or '/', urlencode(query), ''))


def clean(value):
    return ' '.join(unescape(re.sub(r'<[^>]*>', ' ', value or '')).split())


def request(url, headers=None):
    request_headers = {'User-Agent': AGENT, **(headers or {})}
    parts = urlsplit(url)
    token = os.getenv('VENTURE_GITHUB_READ_TOKEN')
    if token and parts.netloc == 'api.github.com' and not parts.path.startswith('/robots.txt'):
        request_headers['Authorization'] = 'Bearer ' + token
    return https_request(url, request_headers, before_request=reserve, after_request=record)


def robots(origin):
    path = Path('.venture-runtime/robots.json')
    cache = load(path, {})
    previous = cache.get(origin, {})
    checked = time.time()
    parser = urllib.robotparser.RobotFileParser()
    if checked < previous.get('checked', 0) + 3600:
        parser.parse(previous['body'])
        return parser
    try:
        body, headers = request(origin + '/robots.txt', previous.get('validators', {}))
        lines = body.decode('utf-8', errors='replace').splitlines()
        validators = {key: headers[value] for key, value in
                      [('If-None-Match', 'ETag'), ('If-Modified-Since', 'Last-Modified')] if value in headers}
    except urllib.error.HTTPError as error:
        if error.code == 304 and previous:
            lines, validators = previous['body'], previous.get('validators', {})
        elif error.code in (404, 410) or (origin == 'https://api.stackexchange.com' and error.code == 400):
            # This documented API maps a missing method/robots route to HTTP 400.
            lines, validators = [], {}
        else:
            raise
    parser.parse(lines)
    if sum(len(line) for line in lines) <= 131072:
        cache[origin] = dict(body=lines, checked=checked, validators=validators)
        save(path, dict(sorted(cache.items(), key=lambda pair: pair[1]['checked'])[-256:]))
    return parser


def fetch(url, headers):
    parts = urlsplit(url)
    rules = robots(f'{parts.scheme}://{parts.netloc}')
    if not rules.can_fetch(AGENT, url):
        raise ValueError('blocked by robots.txt')
    delay = rules.crawl_delay(AGENT) or 0
    if delay > 20:
        raise ValueError('crawl delay exceeds collection window')
    for attempt in range(2):
        time.sleep(max(0.25, delay))
        try:
            return request(url, headers)
        except urllib.error.HTTPError as error:
            if error.code == 304:
                return None, error.headers
            if error.code not in (500, 502, 503, 504) or error.headers.get('Retry-After') or attempt:
                raise
        except CollectionPaused:
            raise
        except OSError:
            if attempt:
                raise
        time.sleep(2)
    raise RuntimeError('unreachable')


def feed_rows(body):
    root = ET.fromstring(body)
    channel = root.find('channel')
    if channel is not None:
        for item in channel.findall('item'):
            yield item.findtext('title'), item.findtext('link'), item.findtext('pubDate'), item.findtext('description')
        return
    atom = '{http://www.w3.org/2005/Atom}'
    if root.tag != atom + 'feed':
        raise ValueError('unsupported feed XML')
    for entry in root.findall(atom + 'entry'):
        link = next((node.get('href') for node in entry.findall(atom + 'link')
                     if node.get('rel', 'alternate') == 'alternate'), None)
        yield (entry.findtext(atom + 'title'), link,
               entry.findtext(atom + 'published') or entry.findtext(atom + 'updated'),
               entry.findtext(atom + 'summary') or entry.findtext(atom + 'content'))


def timestamp(value):
    try:
        date = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        date = parsedate_to_datetime(value)
    if date.tzinfo is None:
        raise ValueError('missing timezone')
    return date.astimezone(timezone.utc)


def collect(days=7, extra=(), only_extra=False, refresh=False):
    config = json.loads(subprocess.check_output([
        'node', '--input-type=module', '-e',
        "import {parse} from 'yaml'; import {readFileSync} from 'node:fs';"
        "console.log(JSON.stringify(parse(readFileSync('config/sources.yaml','utf8'))));",
    ]))['sources']
    config = list(extra) if only_extra else config + list(extra)
    items_path = Path('state/items.json')
    health_path = Path('.venture-runtime/health.json')
    items, health = load(items_path, {}), load(health_path, {})
    now = datetime.now(timezone.utc)
    deadline = time.monotonic() + (170 if refresh else 240)
    config.sort(key=lambda source: health.get(source['id'], {}).get('last_success', ''))
    known = {item['fingerprint']: key for key, item in items.items()}
    healthy = 0
    attempted = failed = duplicate = discovered = paused = 0
    for source in config:
        if time.monotonic() >= deadline:
            print("Collection time budget elapsed", flush=True)
            break
        key, kind = source['id'], source['kind']
        if source['category'] not in CATEGORIES or kind not in ('github', 'feed', 'discovery'):
            raise ValueError(f'{key}: invalid source configuration')
        if source.get('enabled') is False or (source.get('interval_hours', 1) > 1 and not refresh
                and health.get(key, {}).get('last_success')
                and now - timestamp(health[key]['last_success']) < timedelta(hours=source['interval_hours'])):
            continue
        url = ('https://api.github.com/repos/' + source['repo'] + '/releases?per_page=10'
               if kind == 'github' else source['url'])
        canonical(url)
        status = health.setdefault(key, {})
        if status.get('retry_after') and timestamp(status['retry_after']) > now:
            print(f'{key}: backoff', flush=True)
            continue
        validators = status.get('validators', {}) if status.get('url') == url and not refresh and not source.get('check_without_validators') else {}
        before_source = discovered
        attempted += 1
        try:
            body, headers = fetch(url, validators)
            if body is not None:
                rows = ((row['name'] or row['tag_name'], row['html_url'], row['published_at'], row['body'])
                        for row in json.loads(body) if not row['draft'] and not row['prerelease']) if kind == 'github' else feed_rows(body) if kind == 'feed' else ()
                if kind == 'discovery':
                    rows = source['parse'](body)
                for row in rows:
                    title, link, published, summary = row[:4]
                    details = row[4] if len(row) > 4 else {}
                    if not (title and link and published):
                        continue
                    try:
                        date, link = timestamp(published), canonical(link)
                    except (ValueError, TypeError):
                        continue
                    window = max(days, 14 if kind == 'github' else 30 if details.get('repository_id') else days)
                    if date > now + timedelta(minutes=5) or (
                            not source.get('content_type') and date < now - timedelta(days=window)):
                        continue
                    title, summary = clean(title)[:300], clean(summary)[:3200]
                    if not title or not summary:
                        continue
                    fingerprint = digest((title + '\n' + summary).casefold())
                    item_id = digest(link)
                    if item_id in items:
                        duplicate += 1
                        entry = items[item_id]
                        entry.setdefault('discovery', {}).update(details)
                        if source.get('content_type') and (not entry.get('content_type') or source['content_type'] == 'skills'):
                            entry['content_type'] = source['content_type']
                        if entry['fingerprint'] != fingerprint:
                            entry.update(title=title, summary=summary[:3200], fingerprint=fingerprint,
                                         updated=now.isoformat())
                            known[fingerprint] = item_id
                        continue
                    if fingerprint in known:
                        duplicate += 1
                        continue
                    items[item_id] = dict(url=link, published=date.isoformat(), discovered=now.isoformat(),
                                          source=key, source_url=url, category=source['category'], title=title,
                                          summary=summary[:3200], fingerprint=fingerprint, status='pending', discovery=details)
                    if source.get('content_type'):
                        items[item_id]['content_type'] = source['content_type']
                    known[fingerprint] = item_id
                    discovered += 1
                validators = {request_header: headers[response_header] for request_header, response_header in
                              [('If-None-Match', 'ETag'), ('If-Modified-Since', 'Last-Modified')] if response_header in headers}
            status['candidates'] = status.get('candidates', 0) + discovered - before_source
            status['successes'] = status.get('successes', 0) + 1
            status.pop('first_failure', None)
            status.pop('budget_pause', None)
            status.update(url=url, validators=validators, last_success=now.isoformat(), failures=0,
                          error=None, retry_after=None)
            healthy += 1
            print(f'{key}: {"unchanged" if body is None else "ok"}', flush=True)
        except CollectionPaused as error:
            paused += 1
            status['budget_pause'] = {'reason': error.reason, 'resume': error.resume}
            print(f'{key}: {error}', flush=True)
        except (ValueError, OSError, ET.ParseError, KeyError, TypeError, http.client.HTTPException) as error:
            status['failed_requests'] = status.get('failed_requests', 0) + 1
            status.setdefault('first_failure', now.isoformat())
            failures = status.get('failures', 0) + 1
            delay = timedelta(hours=min(24, 2 ** min(failures - 1, 5)))
            if isinstance(error, urllib.error.HTTPError) and error.headers.get('Retry-After'):
                retry = error.headers['Retry-After']
                if retry.isdigit():
                    delay = max(delay, timedelta(seconds=int(retry)))
                else:
                    try:
                        delay = max(delay, timestamp(retry) - now)
                    except (TypeError, ValueError):
                        pass
            status.update(error=str(error), failures=failures, retry_after=(now + delay).isoformat())
            failed += 1
            print(f'{key}: {type(error).__name__}: {error}', flush=True)
    save(items_path, items)
    save(health_path, health)
    if 'RUNNER_TEMP' in os.environ:
        path = Path(os.environ['RUNNER_TEMP']) / 'venture' / 'collection.json'
        counts = load(path, {})
        counts['collection_service_cost_usd'] = 0
        counts['candidate_backlog'] = sum(item['status'] == 'pending' for item in items.values())
        for key, count in dict(attempted=attempted, succeeded=healthy, failed=failed,
                               duplicates=duplicate, discovered=discovered, paused=paused).items():
            counts[key] = counts.get(key, 0) + count
        save(path, counts)

    return items
