"""Private demand, refresh and distribution records for the VPS operator."""
from datetime import date, datetime, timedelta, timezone
import json
import re
from urllib.parse import urlencode

from collect import collect, digest, load, save, timestamp
from community import hn_rows
from original import issues


QUESTION = re.compile(r"\?|^(how|why|can|does|what|which|anyone|is there|looking for)\b", re.I)
HN_TOPIC = re.compile(r'\b(llms?|local models?|ollama|codex|chatgpt|claude|openrouter|ai|stable diffusion|comfyui)\b', re.I)
WEIGHTS = dict(demand=25, utility=20, click=15, novelty=15, search=10, longevity=10, sharing=5)


def question_rows(parser, topic=None):
    def parse(body):
        for title, url, published, summary, details in parser(body):
            if QUESTION.search(title) and (topic is None or topic.search(title)):
                yield title, url, published, summary, {**details, 'demand_question': title}
    return parse


def stack_questions(body):
    for row in json.loads(body)['items']:
        summary = row.get('body')
        if summary:
            yield (row['title'], row['link'], datetime.fromtimestamp(row['creation_date'], timezone.utc).isoformat(),
                   summary, {'demand_question': row['title'], 'discussion': row['link'],
                             'source_license': row.get('content_license')})


def sources():

    github = urlencode(dict(q='repo:openai/codex is:issue is:open comments:>1', sort='updated', per_page=20))
    hn = [
        dict(id=provider, kind='discovery', category=category, content_type='tutorials',
             url='https://hn.algolia.com/api/v1/search_by_date?' +
             urlencode(dict(query=query, tags='ask_hn', hitsPerPage=20)),
             parse=question_rows(hn_rows, HN_TOPIC))
        for provider, query, category in (
            ('demand-hn', 'LLM', 'models'),
            ('demand-hn-chatgpt', 'ChatGPT', 'models'),
            ('demand-hn-ollama', 'Ollama', 'models'),
            ('demand-hn-creation', 'AI image', 'models'),
            ('demand-hn-automation', 'AI automation', 'agents'),
        )
    ]
    stack = [
        dict(id=f"demand-stack-{site}-{query.lower().replace(' ', '-')}", kind='discovery', category='models',
             content_type='tutorials', interval_hours=24, parse=stack_questions,
             url='https://api.stackexchange.com/2.3/search/advanced?' + urlencode({
                 'site': site, 'title': query, 'sort': 'creation', 'order': 'desc',
                 'pagesize': 12, 'filter': 'withbody',
             }))
        for site, query in (('superuser', 'ChatGPT'), ('webapps', 'ChatGPT'), ('graphicdesign', 'AI image'))
    ]
    return stack + hn + [
        dict(id='demand-github', kind='discovery', category='coding', content_type='tutorials',
             url='https://api.github.com/search/issues?' + github, parse=question_rows(issues)),
    ]


def tokens(title):
    return set(re.findall(r'[a-z0-9]+', title.casefold())) - {
        'how', 'can', 'what', 'does', 'the', 'with', 'you', 'use', 'for', 'to', 'my', 'a', 'in', 'i', 'ask', 'hn'
    }


def similar(left, right):
    return bool(left and right) and len(left & right) / len(left | right) >= 0.72


def active_lead(lead, now):
    # Evergreen desktop and office questions remain leads until current docs can verify them.
    days = 180 if lead['source'].endswith('stackexchange.com') or lead['source'] == 'superuser.com' else 30
    return timestamp(lead['published']) >= now - timedelta(days=days)


def discover(root, items_path, health_path, now):
    providers = sources()
    collect(30, providers, only_extra=True)
    health = load(health_path, {})
    items = load(items_path, {})
    path = root / 'opportunities.json'
    pool = load(path, {'version': 1, 'opportunities': {}})['opportunities']
    index = {lead: key for key, opportunity in pool.items() for lead in opportunity['evidence']}
    for item_id, item in sorted(items.items()):
        details = item.get('discovery', {})
        question = details.get('demand_question')
        if (not question or (item['source'].startswith('demand-hn') and not HN_TOPIC.search(question))
                or not active_lead({'source': item['url'].split('/')[2], 'published': item['published']}, now)):
            continue
        url = details.get('discussion') or item['url']
        key = index.get(url) or next((
            key for key, candidate in pool.items() if similar(tokens(question), tokens(candidate['question']))
        ), digest(url))
        row = pool.setdefault(key, {'question': question, 'evidence': {},
                                    'first_seen': item['discovered']})
        row['evidence'][url] = {'item_id': item_id, 'published': item['published'],
                                'observed': item['discovered'], 'source': url.split('/')[2]}
        index[url] = key
    for item in items.values():
        details = item.get('discovery', {})
        details.pop('demand_id', None)
        details.pop('demand_priority', None)
    for key, row in list(pool.items()):
        if any(lead['source'] == 'news.ycombinator.com' for lead in row['evidence'].values()) and not HN_TOPIC.search(row['question']):
            del pool[key]
            continue
        evidence = list(row['evidence'].values())
        active = [lead for lead in evidence if active_lead(lead, now)]
        coverage = sorted({route for lead in evidence
                           for route in items.get(lead['item_id'], {}).get('articles', [])})
        week = sum(timestamp(lead['published']) >= now - timedelta(days=7) for lead in active)
        prior = sum(now - timedelta(days=14) <= timestamp(lead['published']) < now - timedelta(days=7)
                    for lead in active)
        domains = len({lead['source'] for lead in active})
        score = dict.fromkeys(WEIGHTS)
        score['demand'] = min(WEIGHTS['demand'], len(active) * 4 + domains * 3)
        score['search'] = None
        row.update(last_seen=max(lead['observed'] for lead in evidence), independent_source_domains=domains,
                   recent_discussions=week, prior_discussions=prior, trend_delta=week - prior,
                   audience='AI tool users and developers', demand_type='public question',
                   intent='problem solving', covered_routes=coverage, score=score,
                   measured_score=sum(value for value in score.values() if value is not None),
                   research_difficulty='unknown', evidence_completeness='community_leads',
                   status='covered' if coverage else 'research' if active else 'expired')
        if not active and timestamp(row['last_seen']) < now - timedelta(days=90):
            del pool[key]
    statuses = {}
    for provider in providers:
        key = provider['id']
        entry = health.get(key, {})
        statuses[key] = dict(status='unavailable' if entry.get('failures') else
                             'available' if entry.get('last_success') else 'unknown',
                             last_success=entry.get('last_success'), reason=entry.get('error'),
                             retry_after=entry.get('retry_after'), budget_pause=entry.get('budget_pause'))
    save(path, dict(version=1, scanned_at=now.isoformat(), sources=statuses, opportunities=pool))
    for key, candidate in pool.items():
        if candidate['status'] != 'research':
            continue
        for lead in candidate['evidence'].values():
            item = items.get(lead['item_id'])
            if item and active_lead(lead, now):
                item['discovery'].update(demand_id=key, demand_priority=candidate['measured_score'])
    save(items_path, items)
    return {'demand_research': sum(row['status'] == 'research' for row in pool.values()),
            'providers': {key: row['status'] for key, row in statuses.items()}}


def attach_product_help(items):
    from collection_budget import CollectionPaused
    from evidence import document, record

    help_pages = (
        (r'(?=.*\bChatGPT\b)(?=.*\bWindows\b)',
         'https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app'),
        (r'(?=.*\bWindows\b)(?=.*\b(app|store|install|update|reinstall)\b)',
         'https://support.microsoft.com/en-us/account-billing/microsoft-store-doesn-t-open-126a875d-8b72-def1-0af6-d325276a058b'),
        (r'(?=.*\bChatGPT\b)(?=.*\bmemory\b)',
         'https://help.openai.com/en/articles/8590148-memory-faq'),
    )
    for pattern, url in help_pages:
        targets = [item for item in items.values() if item['status'] == 'pending'
                   and item.get('discovery', {}).get('demand_id')
                   and re.search(pattern, item['title'], re.I)
                   and not any(doc['url'] == url for doc in item.get('evidence', []))]
        if not targets:
            continue
        try:
            source = record(url, 'Official product support', document(url))
        except CollectionPaused:
            break
        except (OSError, ValueError):
            continue
        if source['excerpt']:
            for item in targets:
                item['evidence'] = [source] + item.get('evidence', [])[:3]


def research_product_docs(items, keys):
    from evidence import document, record
    from collection_budget import CollectionPaused
    from urllib.parse import urlsplit

    office = re.compile(r'\b(OneNote|PowerPoint|Excel|Microsoft Word|Copilot|Outlook)\b', re.I)
    eligible = [items[key] for key in keys if items[key]['research'].get('official_lookup') != 2
                and office.search(items[key]['title'])]
    for item in eligible[:2]:
        product = office.search(item['title']).group()
        feature = re.search(r'\b(equations?|formulas?|charts?|tables?|macros?|transcripts?|templates?|shortcuts?)\b',
                            item['title'], re.I)
        query = product + ' ' + (feature.group() if feature else item['title'][:100])
        url = 'https://learn.microsoft.com/api/search?' + urlencode(
            {'search': query, 'locale': 'en-us', '$top': 12})
        try:
            rows = json.loads(document(url))['results']
        except CollectionPaused:
            break
        except (OSError, ValueError, KeyError):
            continue
        docs = []
        for row in rows:
            if (product.casefold() not in row['title'].casefold() or urlsplit(row['url']).hostname != 'learn.microsoft.com' or '/answers/' in row['url']
                    or not office.search(row['title'])):
                continue
            try:
                source = record(row['url'], 'Microsoft Learn — ' + row['title'], document(row['url']))
            except CollectionPaused:
                break
            except (OSError, ValueError):
                continue
            if source['excerpt']:
                docs.append(source)
            if len(docs) == 2:
                break
        existing = item.get('evidence', [])
        item['evidence'] = list({doc['url']: doc for doc in docs + existing}.values())[:4]
        item['research']['official_lookup'] = 2


def sync_feedback(analytics, token):
    if not token:
        return {'status': 'disabled', 'reason': 'Private analytics read credential unavailable'}
    from analytics_sources import api, result
    from urllib.parse import quote
    import base64

    repository = 'https://api.github.com/repos/yabby-groups/codex-venture-analytics'

    def read():
        if api(repository, token).get('visibility') != 'private':
            raise ValueError('Analytics store must be private')
        tree = api(repository + '/git/trees/main?recursive=1', token)
        if tree['truncated']:
            raise ValueError('Incomplete analytics tree')
        prefixes = ('traffic', 'search/google', 'search/bing', 'commerce/ga4',
                    'commerce/edge', 'commerce/adsense', 'costs/myna')
        cutoff = (datetime.now(timezone.utc).date() - timedelta(days=35)).isoformat()
        state = analytics / 'private-import.json'
        imported = load(state, {})
        count = 0
        for entry in tree['tree']:
            path = entry['path']
            match = re.fullmatch(r'analytics/(.+)/(\d{4}-\d{2}-\d{2})\.json', path)
            if (not match or match[1] not in prefixes or match[2] < cutoff
                    or entry.get('type') != 'blob' or entry.get('size', 0) > 2_000_000
                    or imported.get(path) == entry['sha']):
                continue
            destination = analytics / match[1] / (match[2] + '.json')
            raw = api(repository + '/git/blobs/' + quote(entry['sha'], safe=''), token)
            snapshot = json.loads(base64.b64decode(raw['content']))
            if snapshot.get('status') == 'available' or not destination.exists():
                save(destination, snapshot)
            imported[path] = entry['sha']
            count += 1
            if count == 25:
                break
        save(state, imported)
        return {'imported': count}

    return result(read)


def track_publication(root, publication, routes, published_on):
    for route in routes:
        route = '/' + route.strip('/') + '/'
        path = root / 'experiments' / (digest(publication + route) + '.json')
        if not path.exists():
            save(path, {'route': route, 'publication_sha': publication, 'date': published_on.isoformat(),
                        'decision': 'observe',
                        'observation_dates': [(published_on + timedelta(days=days)).isoformat()
                                              for days in (7, 28)]})


def daily(root, analytics, stamp, articles):
    from analytics import content, enabled_data, report
    end = date.fromisoformat(stamp)
    inventory = content(articles)
    windows = {days: report(analytics, end - timedelta(days=days - 1), end, inventory)
               for days in (1, 7, 28)}
    refresh = [dict(row, reason='low search CTR', status='research')
               for row in windows[28]['google_pages']
               if row['impressions'] >= 100 and row['clicks'] / row['impressions'] < 0.02]
    demand = load(root / 'opportunities.json', {})
    opportunities = sorted(demand.get('opportunities', {}).items(),
                           key=lambda pair: pair[1]['measured_score'], reverse=True)
    experiments = {}
    for path in sorted((root / 'experiments').glob('*.json')):
        experiment = load(path, {})
        observations = {}
        for days, review_day in zip((7, 28), experiment.get('observation_dates', [])):
            deadline = date.fromisoformat(review_day)
            if end < deadline:
                continue
            window = report(analytics, deadline - timedelta(days=days - 1), deadline, inventory)
            performance = window['reader_performance']
            page = performance['articles'].get(experiment['route'], {})
            tool_days = 0
            tool_events = {}
            if experiment.get('kind') == 'tool':
                for day in window['monetization'].values():
                    snapshot = day['ga4']
                    result = enabled_data(snapshot, 'tool_events') if isinstance(snapshot, dict) else None
                    if result is None or result.get('metadata', {}).get('subjectToThresholding'):
                        continue
                    tool_days += 1
                    for row in result.get('rows', []):
                        route, event = [value['value'] for value in row['dimensionValues']]
                        if route == experiment['route']:
                            tool_events[event] = tool_events.get(event, 0) + int(row['metricValues'][0]['value'])
                page = {'tool_events': tool_events, 'observed_days': tool_days, 'result': 'INCONCLUSIVE'}
            observations[days] = {
                'start': window['start'], 'end': window['end'],
                'provider_days': window['observed_days'],
                'engagement_provider_days': performance['observed_days'],
                'page': page,
            }
        experiments[path.stem] = {
            'route': experiment['route'], 'observations': observations,
            'decision': experiment['decision'],
        }
    save(root / 'reports' / (stamp + '.json'), {
        'version': 1, 'facts': {'windows': windows, 'demand_sources': demand.get('sources', {}),
                               'distribution_drafts': len(list((root / 'distribution').glob('*.json')))
                               if (root / 'distribution').exists() else None},
        'inferences': {'refresh_candidates': refresh, 'experiments': experiments},
        'hypotheses': {'demand': [dict(row, id=key) for key, row in opportunities
                                  if row['status'] == 'research'][:12]},
        'executed': ['read provider snapshots', 'search CTR scan'],
        'planned': ['review source evidence for leading opportunities'],
        'blocked': ['automatic social distribution requires channel authorization'],
    })
    return {'refresh_candidates': len(refresh), 'tracked_experiments': len(experiments)}


def distribution(root, routes, articles, sha):
    route_set = {'/' + route.strip('/') + '/' for route in routes}
    count = 0
    for article in articles:
        route = f"/{article['collection']}/{article['slug']}/"
        if route not in route_set:
            continue
        title, summary = article.get('titleEn'), article.get('summaryEn')
        if not (title and summary):
            continue
        revision = digest(route + '\n' + title + '\n' + summary)
        path = root / 'distribution' / (revision + '.json')
        if path.exists():
            continue
        def link(channel):
            return 'https://codex-venture.com' + route + '?' + urlencode(
                dict(utm_source=channel, utm_medium='social', utm_campaign='editorial'))
        save(path, {'version': 1, 'sha': sha, 'route': route, 'variants': {
            'x': {'status': 'draft_only', 'text': title[:180] + '\n' + link('x')},
            'bluesky': {'status': 'draft_only', 'text': summary[:170].rsplit(' ', 1)[0] + '\n' + link('bluesky')},
            'hacker_news': {'status': 'requires_approval', 'title': title, 'url': link('hacker_news')},
            'dev': {'status': 'disabled', 'reason': 'Requires standalone article and canonical review'},
            'reddit': {'status': 'requires_approval', 'reason': 'Requires subreddit rule review'},
            'github': {'status': 'disabled', 'reason': 'Requires a reusable project artifact'},
        }})
        count += 1
    return count


def relevant_coverage(articles, candidates):
    """Keep exact source matches and a small set of title matches."""
    urls = {candidate.get('url') for candidate in candidates.values()}
    urls.update(doc['url'] for candidate in candidates.values() for doc in candidate.get('documents', []))
    titles = [tokens(candidate.get('title', '')) for candidate in candidates.values()]
    ranked = []
    for index, article in enumerate(articles):
        exact = any(source['url'] in urls for source in article.get('sources', []))
        words = tokens(article.get('titleEn', ''))
        overlap = max((len(words & title) for title in titles), default=0)
        if exact or overlap >= 2:
            ranked.append((not exact, -overlap, index, article))
    return [row[3] for row in sorted(ranked)[:12]]


def syndicate_bluesky(root, routes, credential):
    if not credential:
        return {'status': 'authorization_required'}
    from analytics_sources import api
    from urllib.error import HTTPError
    from urllib.parse import quote

    account = json.loads(credential)
    server = 'https://bsky.social/xrpc/'
    route_set = {'/' + route.strip('/') + '/' for route in routes}
    receipts = []
    session = None
    for path in sorted((root / 'distribution').glob('*.json')):
        draft = load(path, {})
        if draft.get('route') not in route_set:
            continue
        variant = draft['variants']['bluesky']
        if variant['status'] == 'published':
            receipts.append(variant['url'])
            continue
        if session is None:
            session = api(server + 'com.atproto.server.createSession', data={
                'identifier': account['identifier'], 'password': account['app_password'],
            })
        collection = 'app.bsky.feed.post'
        rkey = 'venture-' + digest(draft['route'])[:32]
        query = urlencode(dict(repo=session['did'], collection=collection, rkey=rkey))
        token = session['accessJwt']
        try:
            record = api(server + 'com.atproto.repo.getRecord?' + query, token)
        except HTTPError as error:
            if error.code not in (400, 404):
                raise
            text = variant['text']
            summary, _, link = text.rpartition('\n')
            if not summary or not link.startswith('https://codex-venture.com'):
                raise ValueError('Missing reader takeaway or canonical destination')
            record = api(server + 'com.atproto.repo.createRecord', token, {
                'repo': session['did'], 'collection': collection, 'rkey': rkey,
                'record': {'$type': collection, 'text': text,
                           'createdAt': datetime.now(timezone.utc).isoformat(),
                           'facets': [{'index': {'byteStart': len((summary + '\n').encode()),
                                                 'byteEnd': len(text.encode())},
                                       'features': [{'$type': 'app.bsky.richtext.facet#link', 'uri': link}]}]},
            })
        uri, cid = record['uri'], record['cid']
        if uri != f"at://{session['did']}/{collection}/{rkey}" or not cid:
            raise ValueError('Unexpected Bluesky publication receipt')
        url = 'https://bsky.app/profile/' + quote(session['did'], safe=':') + '/post/' + rkey
        variant.update(status='published', url=url, uri=uri, cid=cid,
                       observed_at=datetime.now(timezone.utc).isoformat())
        save(path, draft)
        receipts.append(url)
    return {'status': 'published' if receipts else 'no_eligible_draft', 'urls': receipts}
