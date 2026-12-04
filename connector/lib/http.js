'use strict';
// One request to an official host. Redirects are refused so a token never leaves it.
const ALLOWED = new Set(['dev.azure.com', 'api.github.com']);

async function request(url, { method = 'GET', headers = {}, body, fetchImpl = fetch, allow404 = false } = {}) {
  const host = new URL(url).host;
  if (!ALLOWED.has(host)) throw new Error(`Refused: ${host} is not an official host`);
  const response = await fetchImpl(url, {
    method,
    headers: { 'User-Agent': 'workflow-connector', Accept: 'application/json', ...headers },
    body: body === undefined ? undefined : JSON.stringify(body),
    redirect: 'error',
    signal: AbortSignal.timeout(30000),
  });
  if (allow404 && response.status === 404) return null;
  const text = await response.text();
  if (!response.ok) throw new Error(`${method} ${new URL(url).pathname} failed: ${response.status} ${text.slice(0, 300)}`);
  // Azure DevOps answers a bad token with 203 and a sign-in page.
  if (response.status === 203) throw new Error('The token was rejected (sign-in page returned)');
  return { data: text ? JSON.parse(text) : null, etag: response.headers.get('etag') };
}

module.exports = { request };
