'use strict';
const { request } = require('./http');

function create(settings, token, fetchImpl) {
  const repo = `https://api.github.com/repos/${settings.owner}/${settings.repository}`;
  const headers = { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' };
  const call = (url, method = 'GET', body) => request(url, { method, headers, body, fetchImpl }).then(r => r.data);
  const who = x => x.user?.login;

  return {
    describe: () => `GitHub ${settings.owner}/${settings.repository}`,

    async readCard(id) {
      const issue = await call(`${repo}/issues/${Number(id)}`);
      const comments = await call(`${repo}/issues/${Number(id)}/comments?per_page=100`);
      return {
        id: issue.number, type: 'issue', title: issue.title, state: issue.state, description: issue.body || '',
        acceptanceCriteria: '', tags: (issue.labels || []).map(l => l.name).join(', '), links: [],
        comments: comments.map(c => ({ author: who(c), date: c.created_at, text: c.body })),
        truncated: comments.length === 100,
      };
    },
    async readPullRequest(number) {
      const pr = await call(`${repo}/pulls/${Number(number)}`);
      const reviews = await call(`${repo}/pulls/${Number(number)}/reviews?per_page=100`);
      const comments = await call(`${repo}/pulls/${Number(number)}/comments?per_page=100`);
      const checks = await call(`${repo}/commits/${pr.head.sha}/check-runs?per_page=100`);
      return {
        number: pr.number, title: pr.title, state: pr.merged ? 'merged' : pr.state, base: pr.base.ref, head: pr.head.ref,
        description: pr.body || '',
        reviews: reviews.map(r => ({ author: who(r), state: r.state, text: r.body || '' })),
        comments: comments.map(c => ({ author: who(c), file: c.path, line: c.line, text: c.body })),
        checks: checks.check_runs.map(c => ({ name: c.name, result: c.conclusion || c.status })),
        truncated: comments.length === 100 || reviews.length === 100 || checks.total_count > 100,
      };
    },

    async comment({ item }, body) {
      return (await call(`${repo}/issues/${Number(item)}/comments`, 'POST', { body })).html_url;
    },
    async updateDescription({ item }, body) {
      return (await call(`${repo}/issues/${Number(item)}`, 'PATCH', { body })).html_url;
    },
    async setState({ item, state }) {
      if (!['open', 'closed'].includes(state)) throw new Error('A GitHub issue state is "open" or "closed"');
      return (await call(`${repo}/issues/${Number(item)}`, 'PATCH', { state })).html_url;
    },
    async createItem({ parent }, title, body) {
      if (parent) throw new Error('A parent is not supported for GitHub issues');
      return (await call(`${repo}/issues`, 'POST', { title, body })).html_url;
    },
    async createPullRequest({ head, base }, title, body) {
      return (await call(`${repo}/pulls`, 'POST', { head, base, title, body })).html_url;
    },
  };
}

module.exports = { create };
