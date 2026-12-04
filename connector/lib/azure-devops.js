'use strict';
const { request } = require('./http');

const COMMENTS_API = '7.2-preview.4';
// This version documents `multilineFieldsFormat`, which says whether a field is Markdown.
const ITEM_API = '7.2-preview.3';
const PARENT = 'System.LinkTypes.Hierarchy-Reverse';
const CHILD = 'System.LinkTypes.Hierarchy-Forward';
const LINKS = { [PARENT]: 'parent', [CHILD]: 'child', 'System.LinkTypes.Related': 'related' };
const HTML_TAG = /<\/?(a|b|blockquote|br|code|div|em|font|h[1-6]|hr|i|img|li|ol|p|pre|span|strong|table|tbody|td|th|thead|tr|u|ul)(\s[^<>]*)?\/?>/gi;

const decode = value => value.replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');

// Azure DevOps drops what looks like a tag, so "<" travels encoded (as Microsoft's client does).
const encodeField = value => value.replace(/</g, '&lt;');
const encodeComment = value => value.replace(/&/g, '&amp;').replace(/</g, '&lt;');

// Writes list items as "- " or "1. ", indented by how deep their list is.
function markLists(html) {
  const lists = [];
  // Spaces between two tags would indent the next item.
  const joined = html.replace(/>[ \t]+<(?=\/?(ol|ul|li|p|h[1-6])\b)/gi, '><');
  return joined.replace(/<(\/?)(ol|ul|li)\b([^<>]*)>/gi, (tag, closing, name, attributes) => {
    if (name.toLowerCase() === 'li') {
      if (closing) return tag;
      const list = lists[lists.length - 1];
      const indent = '  '.repeat(Math.max(lists.length - 1, 0));
      return `${indent}${list?.ordered ? `${list.next++}. ` : '- '}`;
    }
    if (closing) { lists.pop(); return tag; }
    const start = Number(/\bstart="(\d+)"/i.exec(attributes)?.[1] || 1);
    lists.push({ ordered: name.toLowerCase() === 'ol', next: start });
    // A list inside an item starts on its own line.
    return lists.length > 1 ? `\n${tag}` : tag;
  });
}

// Reads a field or comment as text. Only real HTML tags are removed.
function plain(value, markdown = false) {
  if (!value) return '';
  if (markdown || !new RegExp(HTML_TAG.source, 'i').test(value)) return decode(value).trim();
  const text = markLists(value).replace(/<a\s[^<>]*href="([^"]*)"[^<>]*>([\s\S]*?)<\/a>/gi, '$2 ($1)')
    .replace(/<img\s[^<>]*src="([^"]*)"[^<>]*>/gi, '[image: $1]')
    .replace(/<(br|\/p|\/div|\/li|\/h[1-6]|\/tr)\b[^<>]*>/gi, '\n').replace(/<h([1-6])\b[^<>]*>[ \t]*/gi, (tag, level) => `\n${'#'.repeat(Number(level))} `)
    .replace(HTML_TAG, '');
  return decode(text).replace(/[ \t]+$/gm, '').replace(/\n{3,}/g, '\n\n').trim();
}

function create(settings, token, fetchImpl) {
  const org = `https://dev.azure.com/${settings.organization}`;
  const project = encodeURIComponent(settings.project);
  const base = `${org}/${project}/_apis`;
  const wiki = settings.wiki || `${settings.project}.wiki`;
  const auth = { Authorization: `Basic ${Buffer.from(`:${token}`).toString('base64')}`, 'X-TFS-FedAuthRedirect': 'Suppress' };
  const json = { ...auth, 'Content-Type': 'application/json' };
  const patch = { ...auth, 'Content-Type': 'application/json-patch+json' };
  const send = (url, method, headers, body) => request(url, { method, headers, body, fetchImpl });
  const get = url => send(url, 'GET', auth);
  const itemUrl = id => `${base}/wit/workitems/${Number(id)}?api-version=7.1`;
  const pageUrl = (path, extra = '') =>
    `${base}/wiki/wikis/${encodeURIComponent(wiki)}/pages?path=${encodeURIComponent(path)}${extra}&api-version=7.1`;
  const webItem = id => `${org}/${project}/_workitems/edit/${Number(id)}`;
  const fieldFor = type => (String(type).toLowerCase() === 'bug' ? 'Microsoft.VSTS.TCM.ReproSteps' : 'System.Description');
  const fieldOps = (field, body) => [
    { op: 'add', path: `/fields/${field}`, value: encodeField(body) },
    { op: 'add', path: `/multilineFieldsFormat/${field}`, value: 'Markdown' },
  ];

  async function item(id, expand = '') {
    const { data } = await get(`${base}/wit/workitems/${Number(id)}?${expand}api-version=${ITEM_API}`);
    const type = data.fields['System.WorkItemType'];
    const field = fieldFor(type);
    const markdown = data.multilineFieldsFormat?.[field]?.toLowerCase() === 'markdown';
    return {
      raw: data, id: data.id, type, field, markdown, rev: data.rev,
      title: data.fields['System.Title'], state: data.fields['System.State'],
      description: plain(data.fields[field], markdown),
    };
  }

  return {
    describe: section => `Azure DevOps ${settings.organization}/${settings.project}${section === 'wiki' ? `, wiki "${wiki}"` : ''}`,

    validate(action, target) {
      if (action === 'create-item' && !target.type) throw new Error('create-item needs target.type in Azure DevOps');
    },

    // What a write is about to touch, to show it before confirmation.
    async inspect(id) {
      const found = await item(id);
      const notes = found.markdown || !found.description ? [] : ['The field is not Markdown yet; switching it cannot be undone in Azure DevOps.'];
      return { title: found.title, type: found.type, state: found.state, description: found.description, version: found.rev, notes };
    },

    async readCard(id) {
      const found = await item(id, '$expand=relations&');
      const links = (found.raw.relations || []).filter(r => Object.hasOwn(LINKS, r.rel))
        .map(r => ({ kind: LINKS[r.rel], id: Number(r.url.split('/').pop()) }));
      if (links.length) {
        const ids = links.slice(0, 200).map(l => l.id).join(',');
        const { data } = await get(`${base}/wit/workitems?ids=${ids}&fields=System.Title,System.State,System.WorkItemType&errorPolicy=omit&api-version=7.1`);
        for (const link of links) {
          const other = data.value.find(v => v?.id === link.id);
          if (other) Object.assign(link, { type: other.fields['System.WorkItemType'], title: other.fields['System.Title'], state: other.fields['System.State'] });
        }
      }
      const { data: comments } = await get(`${base}/wit/workItems/${Number(id)}/comments?$top=200&order=desc&api-version=${COMMENTS_API}`);
      return {
        id: found.id, type: found.type, title: found.title, state: found.state, description: found.description,
        acceptanceCriteria: plain(found.raw.fields['Microsoft.VSTS.Common.AcceptanceCriteria']),
        tags: found.raw.fields['System.Tags'] || '', links,
        comments: (comments.comments || []).slice().reverse().map(c => ({
          author: c.createdBy?.displayName, date: c.createdDate, text: plain(c.text, c.format?.toLowerCase() === 'markdown'),
        })),
        truncated: Boolean(comments.continuationToken) || links.length > 200,
      };
    },

    async readWiki(path) {
      try {
        const found = await get(pageUrl(path, '&includeContent=true'));
        return { exists: true, content: found.data.content || '', etag: found.etag };
      } catch (error) {
        // A wrong wiki or project also answers 404 and must not read as "new page".
        if (error.status === 404 && /WikiPageNotFound/.test(error.body)) return { exists: false, content: '', etag: null };
        throw error;
      }
    },

    async comment({ item: id }, body) {
      await send(`${base}/wit/workItems/${Number(id)}/comments?format=0&api-version=${COMMENTS_API}`, 'POST', json, { text: encodeComment(body) });
      return webItem(id);
    },
    async updateDescription({ item: id }, body, current) {
      const found = await item(id);
      await send(itemUrl(id), 'PATCH', patch, [{ op: 'test', path: '/rev', value: current.version }, ...fieldOps(found.field, body)]);
      return webItem(id);
    },
    async setState({ item: id, state }) {
      await send(itemUrl(id), 'PATCH', patch, [{ op: 'add', path: '/fields/System.State', value: state }]);
      return webItem(id);
    },
    async createItem({ type, parent }, title, body) {
      const ops = [{ op: 'add', path: '/fields/System.Title', value: title }, ...fieldOps(fieldFor(type), body)];
      if (parent) ops.push({ op: 'add', path: '/relations/-', value: { rel: PARENT, url: `${org}/_apis/wit/workItems/${Number(parent)}` } });
      const { data } = await send(`${base}/wit/workitems/$${encodeURIComponent(type)}?api-version=7.1`, 'POST', patch, ops);
      return webItem(data.id);
    },
    async upsertWiki({ path }, body, current) {
      const headers = current.etag ? { ...json, 'If-Match': current.etag } : json;
      const { data } = await send(pageUrl(path), 'PUT', headers, { content: body });
      return data.remoteUrl || path;
    },
  };
}

module.exports = { create, plain };
