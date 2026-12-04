'use strict';
const { request } = require('./http');
const { NotConfigured } = require('./errors');

const MAX_PAGES = 5;

function create(settings, token, fetchImpl) {
  const repo = `https://api.github.com/repos/${settings.owner}/${settings.repository}`;
  const headers = {
    Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json',
    'Content-Type': 'application/json', 'X-GitHub-Api-Version': '2022-11-28',
  };
  const send = (url, method = 'GET', body) => request(url, { method, headers, body, fetchImpl });
  const call = (url, method, body) => send(url, method, body).then(r => r.data);
  const who = x => `${x.user?.login}${x.author_association && x.author_association !== 'NONE' ? ` [${x.author_association}]` : ''}`;

  // All pages, up to a limit. `truncated` says whether something was left out.
  async function list(url) {
    const items = [];
    let next = `${url}?per_page=100`;
    for (let page = 0; next && page < MAX_PAGES; page += 1) {
      const { data, link } = await send(next);
      items.push(...data);
      next = /<([^>]+)>;\s*rel="next"/.exec(link || '')?.[1] || null;
    }
    return { items, truncated: Boolean(next) };
  }

  // A token may not be allowed to read checks; say so instead of showing none.
  async function optional(url) {
    try { return await call(url); } catch (error) { if (error.status === 403) return null; throw error; }
  }

  return {
    describe: () => `GitHub ${settings.owner}/${settings.repository}`,

    validate(action, target) {
      if (action === 'set-state' && !['open', 'closed'].includes(target.state)) throw new NotConfigured('A GitHub issue state is "open" or "closed"');
      if (action === 'create-item' && target.parent) throw new NotConfigured('A parent is not supported for GitHub issues');
    },

    async inspect(id) {
      const found = await call(`${repo}/issues/${Number(id)}`);
      return {
        title: found.title, type: found.pull_request ? 'pull request' : 'issue', state: found.state,
        description: found.body || '', version: found.updated_at, notes: [], isPullRequest: Boolean(found.pull_request),
      };
    },

    async readCard(id) {
      const found = await call(`${repo}/issues/${Number(id)}`);
      const comments = await list(`${repo}/issues/${Number(id)}/comments`);
      return {
        id: found.number, type: found.pull_request ? 'pull request' : 'issue', title: found.title, state: found.state,
        description: found.body || '', acceptanceCriteria: '', tags: (found.labels || []).map(l => l.name).join(', '), links: [],
        comments: comments.items.map(c => ({ author: who(c), date: c.created_at, text: c.body })),
        truncated: comments.truncated,
      };
    },

    async readPullRequest(number) {
      const n = Number(number);
      const pr = await call(`${repo}/pulls/${n}`);
      const reviews = await list(`${repo}/pulls/${n}/reviews`);
      const inline = await list(`${repo}/pulls/${n}/comments`);
      const talk = await list(`${repo}/issues/${n}/comments`);
      const runs = await optional(`${repo}/commits/${pr.head.sha}/check-runs?per_page=100`);
      const status = await optional(`${repo}/commits/${pr.head.sha}/status?per_page=100`);
      const unreadable = name => [{ name, result: 'NOT READABLE with this token' }];
      return {
        number: pr.number, title: pr.title, state: pr.merged ? 'merged' : pr.state, base: pr.base.ref, head: pr.head.ref,
        description: pr.body || '',
        reviews: reviews.items.map(r => ({ author: who(r), state: r.state, text: r.body || '' })),
        comments: [
          ...talk.items.map(c => ({ author: who(c), date: c.created_at, text: c.body })),
          ...inline.items.map(c => ({ author: who(c), file: c.path, line: c.line ?? c.original_line, text: c.body })),
        ],
        checks: [
          ...(runs ? runs.check_runs.map(c => ({ name: c.name, result: c.conclusion || c.status })) : unreadable('check runs')),
          ...(status ? status.statuses.map(s => ({ name: s.context, result: s.state })) : unreadable('commit statuses')),
        ],
        truncated: reviews.truncated || inline.truncated || talk.truncated || (runs?.total_count ?? 0) > 100,
      };
    },

    async comment({ item }, body) {
      return (await call(`${repo}/issues/${Number(item)}/comments`, 'POST', { body })).html_url;
    },
    async updateDescription({ item }, body) {
      return (await call(`${repo}/issues/${Number(item)}`, 'PATCH', { body })).html_url;
    },
    async setState({ item, state }) {
      return (await call(`${repo}/issues/${Number(item)}`, 'PATCH', { state })).html_url;
    },
    async createItem(target, title, body) {
      return (await call(`${repo}/issues`, 'POST', { title, body })).html_url;
    },
    async createPullRequest({ head, base }, title, body) {
      return (await call(`${repo}/pulls`, 'POST', { head, base, title, body })).html_url;
    },
  };
}

module.exports = { create };
