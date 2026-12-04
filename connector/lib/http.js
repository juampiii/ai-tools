'use strict';
// One request to an official host. Redirects are refused so a token never leaves it.
const ALLOWED = new Set(['dev.azure.com', 'api.github.com']);

async function request(url, { method = 'GET', headers = {}, body, fetchImpl = fetch } = {}) {
  const { host, pathname } = new URL(url);
  if (!ALLOWED.has(host)) throw new Error(`Refused: ${host} is not an official host`);
  let response;
  try {
    response = await fetchImpl(url, {
      method,
      headers: { 'User-Agent': 'workflow-connector', Accept: 'application/json', ...headers },
      body: body === undefined ? undefined : JSON.stringify(body),
      redirect: 'error',
      signal: AbortSignal.timeout(30000),
    });
  } catch (error) {
    throw new Error(`${method} ${pathname} got no answer: ${error.cause?.message || error.message}`);
  }
  const text = await response.text();
  // Azure DevOps can answer a bad token with 203 and a sign-in page.
  const status = response.status === 203 ? 401 : response.status;
  if (status >= 300) {
    const hint = status === 401 ? 'the token was rejected' : text.slice(0, 300);
    throw Object.assign(new Error(`${method} ${pathname} failed: ${status} ${hint}`), { status, body: text });
  }
  return { data: text ? JSON.parse(text) : null, etag: response.headers.get('etag'), link: response.headers.get('link') };
}

module.exports = { request };
