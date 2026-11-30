// Default measurement is enabled only in jurisdictions covered by this policy.
const consentPromptCountries = new Set([
  'AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR',
  'HU', 'IS', 'IE', 'IT', 'LV', 'LI', 'LT', 'LU', 'MT', 'NL', 'NO', 'PL',
  'PT', 'RO', 'SK', 'SI', 'ES', 'SE', 'GB', 'CH', 'CN',
]);

export default {
  fetch(request, env) {
    if (new URL(request.url).pathname !== '/_analytics/region') {
      return env.ASSETS.fetch(request);
    }
    const country = request.cf?.country;
    const mode = country === 'US' ? 'default' :
      consentPromptCountries.has(country) ? 'prompt' : 'optional';
    return Response.json({ mode }, { headers: { 'Cache-Control': 'private, no-store' } });
  },
};
