import { analyticsEvents } from './analytics-events';

type AnalyticsWindow = Window & { dataLayer?: unknown[]; gtag?: (...args: unknown[]) => void };

export async function initializeAnalytics() {
  const id = document.querySelector<HTMLMetaElement>('meta[name="venture-ga4"]')?.content;
  const control = document.querySelector<HTMLDetailsElement>('#privacy-settings');
  if (!id || !control || location.origin !== 'https://codex-venture.com') return;

  const providers: AnalyticsWindow = window;
  const queue = providers.dataLayer ??= [];
  function gtag(..._args: unknown[]) { queue.push(arguments); }
  providers.gtag = gtag;
  gtag('consent', 'default', {
    analytics_storage: 'denied',
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
  });

  const key = 'venture-privacy-v1';
  const disableKey = 'ga-disable-' + id;
  let preference: boolean | undefined;
  let canSavePreference = false;
  try {
    const saved = JSON.parse(localStorage.getItem(key) ?? 'null');
    if (typeof saved?.analytics === 'boolean') preference = saved.analytics;
    localStorage.setItem(key + '-probe', '1');
    localStorage.removeItem(key + '-probe');
    canSavePreference = true;
  } catch {}
  const nav = navigator as Navigator & { globalPrivacyControl?: boolean };
  const privacySignal = nav.globalPrivacyControl === true || nav.doNotTrack === '1';
  const checkbox = control.querySelector<HTMLInputElement>('input[name="analytics"]')!;
  const choice = document.querySelector<HTMLElement>('#analytics-choice');
  let started = false;

  const removeCookies = () => {
    for (const name of ['_ga', '_ga_' + id.slice(2)]) {
      document.cookie = name + '=; Max-Age=0; Path=/';
      document.cookie = name + '=; Max-Age=0; Path=/; Domain=' + location.hostname;
    }
  };
  const apply = (allowed: boolean) => {
    checkbox.checked = allowed;
    Object.assign(window, { [disableKey]: !allowed });
    if (!allowed) {
      removeCookies();
      if (started) {
        gtag('consent', 'update', { analytics_storage: 'denied' });
        location.reload();
      }
      return;
    }
    if (started) return;
    started = true;
    gtag('consent', 'update', { analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', id, { allow_google_signals: false, allow_ad_personalization_signals: false });
    const tag = document.createElement('script');
    tag.async = true;
    tag.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
    document.head.append(tag);
    analyticsEvents(gtag);
  };
  const save = (allowed: boolean) => {
    preference = allowed;
    try { localStorage.setItem(key, JSON.stringify({ analytics: allowed })); } catch {
      if (!allowed) {
        Object.assign(window, { [disableKey]: true });
        removeCookies();
        gtag('consent', 'update', { analytics_storage: 'denied' });
        checkbox.checked = false;
        return;
      }
    }
    if (choice) choice.hidden = true;
    apply(allowed && !privacySignal);
  };

  control.querySelector('form')?.addEventListener('submit', (event) => {
    event.preventDefault();
    save(checkbox.checked);
  });
  for (const button of choice?.querySelectorAll<HTMLButtonElement>('[data-analytics-choice]') ?? []) {
    button.addEventListener('click', () => save(button.dataset.analyticsChoice === 'accept'));
  }
  if (privacySignal) {
    checkbox.disabled = true;
    const message = control.querySelector<HTMLElement>('[data-privacy-signal]');
    if (message) message.hidden = false;
    apply(false);
    return;
  }
  if (preference !== undefined) {
    apply(preference);
    return;
  }

  try {
    const response = await fetch('/_analytics/region');
    if (!response.ok) return;
    const { mode } = await response.json();
    if (preference !== undefined) return;
    if (mode === 'default' && canSavePreference) apply(true);
    if (mode === 'prompt' && choice) choice.hidden = false;
  } catch {
    // The footer remains available if the region cannot be determined.
  }
}
