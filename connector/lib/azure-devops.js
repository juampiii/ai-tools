'use strict';
const { request } = require('./http');

const COMMENTS_API = '7.2-preview.4';
const PARENT = 'System.LinkTypes.Hierarchy-Reverse';
const CHILD = 'System.LinkTypes.Hierarchy-Forward';

function plain(value) {
  if (!value) return '';
  if (!/<\/?(div|p|br|ul|ol|li|span|h\d|table|b|i|strong|em)\b/i.test(value)) return value.trim();
  return value.replace(/<(br|\/p|\/div|\/li|\/h\d|\/tr)\b[^>]*>/gi, '\n').replace(/<li\b[^>]*>/gi, '- ')
    .replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&').replace(/\n{3,}/g, '\n\n').trim();
}

function create(settings, token, fetchImpl) {
  const org = `https://dev.azure.com/${settings.organization}`;
  const base = `${org}/${encodeURIComponent(settings.project)}/_apis`;
  const auth = { Authorization: `Basic ${Buffer.from(`:${token}`).toString('base64')}` };
  const json = { ...auth, 'Content-Type': 'application/json' };
  const patch = { ...auth, 'Content-Type': 'application/json-patch+json' };
  const get = (url, options = {}) => request(url, { headers: auth, fetchImpl, ...options });
  const itemUrl = id => `${base}/wit/workitems/${Number(id)}?api-version=7.1`;
  const wikiName = () => encodeURIComponent(settings.wiki || `${settings.project}.wiki`);
  const pageUrl = (path, extra = '') =>
    `${base}/wiki/wikis/${wikiName()}/pages?path=${encodeURIComponent(path)}${extra}&api-version=7.1`;
  const descriptionOps = body => [
    { op: 'add', path: '/fields/System.Description', value: body },
    { op: 'add', path: '/multilineFieldsFormat/System.Description', value: 'Markdown' },
  ];
  const webItem = id => `${org}/${encodeURIComponent(settings.project)}/_workitems/edit/${id}`;

  return {
    describe: () => `Azure DevOps ${settings.organization}/${settings.project}`,

    async readCard(id) {
      const { data: item } = await get(`${base}/wit/workitems/${Number(id)}?$expand=relations&api-version=7.1`);
      const links = (item.relations || []).filter(r => r.rel === PARENT || r.rel === CHILD)
        .map(r => ({ kind: r.rel === PARENT ? 'parent' : 'child', id: Number(r.url.split('/').pop()) }));
      if (links.length) {
        const ids = links.map(l => l.id).slice(0, 200).join(',');
        const { data } = await get(`${base}/wit/workitems?ids=${ids}&fields=System.Title,System.State,System.WorkItemType&api-version=7.1`);
        for (const link of links) {
          const found = data.value.find(v => v.id === link.id);
          if (found) Object.assign(link, { type: found.fields['System.WorkItemType'], title: found.fields['System.Title'], state: found.fields['System.State'] });
        }
      }
      const { data: comments } = await get(`${base}/wit/workItems/${Number(id)}/comments?api-version=${COMMENTS_API}`);
      const f = item.fields;
      return {
        id: item.id, type: f['System.WorkItemType'], title: f['System.Title'], state: f['System.State'],
        description: plain(f['System.Description'] || f['Microsoft.VSTS.TCM.ReproSteps']),
        acceptanceCriteria: plain(f['Microsoft.VSTS.Common.AcceptanceCriteria']),
        tags: f['System.Tags'] || '', links,
        comments: (comments.comments || []).map(c => ({ author: c.createdBy?.displayName, date: c.createdDate, text: plain(c.text) })),
        truncated: Boolean(comments.continuationToken),
      };
    },

    async readWiki(path) {
      const found = await get(pageUrl(path, '&includeContent=true'), { allow404: true });
      return found ? { exists: true, content: found.data.content || '', etag: found.etag } : { exists: false, content: '', etag: null };
    },

    async comment({ item }, body) {
      await request(`${base}/wit/workItems/${Number(item)}/comments?format=0&api-version=${COMMENTS_API}`,
        { method: 'POST', headers: json, body: { text: body }, fetchImpl });
      return webItem(Number(item));
    },
    async updateDescription({ item }, body) {
      await request(itemUrl(item), { method: 'PATCH', headers: patch, body: descriptionOps(body), fetchImpl });
      return webItem(Number(item));
    },
    async setState({ item, state }) {
      await request(itemUrl(item), { method: 'PATCH', headers: patch, body: [{ op: 'add', path: '/fields/System.State', value: state }], fetchImpl });
      return webItem(Number(item));
    },
    async createItem({ type, parent }, title, body) {
      if (!type) throw new Error('create-item needs target.type in Azure DevOps');
      const ops = [{ op: 'add', path: '/fields/System.Title', value: title }, ...descriptionOps(body)];
      if (parent) ops.push({ op: 'add', path: '/relations/-', value: { rel: PARENT, url: `${org}/_apis/wit/workItems/${Number(parent)}` } });
      const { data } = await request(`${base}/wit/workitems/$${encodeURIComponent(type)}?api-version=7.1`,
        { method: 'POST', headers: patch, body: ops, fetchImpl });
      return webItem(data.id);
    },
    async upsertWiki({ path }, body, current) {
      const headers = current.etag ? { ...json, 'If-Match': current.etag } : json;
      const { data } = await request(pageUrl(path), { method: 'PUT', headers, body: { content: body }, fetchImpl });
      return data.remoteUrl || path;
    },
  };
}

module.exports = { create, plain };
