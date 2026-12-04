'use strict';
const crypto = require('crypto');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { isIgnored } = require('./config');
const { hasHidden, normalise, stripBom } = require('./text');

// section: which configured platform receives it. repeats: publishing twice duplicates it.
const ACTIONS = {
  comment: { section: 'tracker', method: 'comment', target: ['item'], body: true, repeats: true },
  'update-description': { section: 'tracker', method: 'updateDescription', target: ['item'], body: true },
  'set-state': { section: 'tracker', method: 'setState', target: ['item', 'state'] },
  'create-item': { section: 'tracker', method: 'createItem', target: [], optional: ['type', 'parent'], title: true, body: true, repeats: true },
  'upsert-wiki-page': { section: 'wiki', method: 'upsertWiki', target: ['path'], body: true },
  'create-pull-request': { section: 'code', method: 'createPullRequest', target: ['head', 'base'], title: true, body: true, repeats: true },
};

const SECRET = /(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|gh[ousr]_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)/;
const real = p => fs.realpathSync.native(path.resolve(p));
const inside = (file, dir) => { const r = path.relative(dir, file); return r !== '' && !r.startsWith('..') && !path.isAbsolute(r); };

function readBodyFile(file, roots) {
  const refuse = why => new Error(`Refused: ${file} ${why}`);
  if (file.replace(/^[A-Za-z]:/, '').includes(':')) throw refuse('is not a plain file name');
  const full = real(path.resolve(roots.current, file));
  if (!['.md', '.txt'].includes(path.extname(full).toLowerCase())) throw refuse('is not a .md or .txt file');
  if (full.split(path.sep).some(part => ['.git', '.workflow'].includes(part.toLowerCase()))) throw refuse('can hold private settings');
  const repository = [roots.current, roots.main].map(real).find(dir => inside(full, dir));
  if (repository) {
    if (isIgnored(repository, full)) throw refuse('is ignored by git, so it is treated as private');
  } else if (!inside(full, real(os.tmpdir()))) {
    throw refuse('is outside the repository and the temporary folder');
  }
  return fs.readFileSync(full, 'utf8');
}

function targetOf(label, spec, given) {
  const allowed = [...spec.target, ...(spec.optional || [])];
  const target = {};
  for (const [key, value] of Object.entries(given || {})) {
    if (!allowed.includes(key)) throw new Error(`${label}: target.${key} is not used by this action`);
    if (value === undefined || value === null || value === '') continue;
    if (key === 'item' || key === 'parent') {
      if (!/^[1-9]\d*$/.test(String(value))) throw new Error(`${label}: target.${key} must be a number`);
      target[key] = Number(value);
    } else {
      if (typeof value !== 'string' || hasHidden(value) || /[\r\n\t]/.test(value)) throw new Error(`${label}: target.${key} must be one line of text`);
      target[key] = value;
    }
  }
  for (const key of spec.target) if (!target[key]) throw new Error(`${label}: target.${key} is required`);
  if (target.path) {
    // Git Bash turns "/Page" into a Windows path.
    if (/^[A-Za-z]:/.test(target.path)) throw new Error(`${label}: write the wiki path without the leading slash`);
    target.path = `/${target.path.replace(/^\/+/, '')}`;
  }
  return target;
}

// Validates the operations file and returns each operation with its final text.
function resolve(file, roots) {
  let document;
  try { document = JSON.parse(stripBom(fs.readFileSync(file, 'utf8'))); } catch { throw new Error(`${file} cannot be read as JSON`); }
  if (!Array.isArray(document.operations) || document.operations.length === 0) throw new Error('The file needs a non-empty "operations" list');
  const seen = new Set();
  const operations = document.operations.map((op, index) => {
    const label = op.id || `operation ${index + 1}`;
    if (!/^[A-Za-z0-9][\w.-]*$/.test(op.id || '')) throw new Error(`${label}: id is required, with letters, numbers, ".", "_" or "-"`);
    if (seen.has(op.id)) throw new Error(`${label}: id is repeated`);
    seen.add(op.id);
    const spec = Object.hasOwn(ACTIONS, op.action) ? ACTIONS[op.action] : null;
    if (!spec) throw new Error(`${label}: action must be one of ${Object.keys(ACTIONS).join(', ')}`);
    const target = targetOf(label, spec, op.target);
    let title = '';
    if (spec.title) {
      title = typeof op.title === 'string' ? op.title.trim() : '';
      if (!title || /[\r\n\t]/.test(title)) throw new Error(`${label}: title is required, in one line`);
    }
    let body = '';
    if (spec.body) {
      if ((op.body === undefined) === (op.bodyFile === undefined)) throw new Error(`${label}: give exactly one of body and bodyFile`);
      body = normalise(op.body !== undefined ? op.body : readBodyFile(String(op.bodyFile), roots));
      if (!body.trim()) throw new Error(`${label}: the body is empty`);
    }
    const everything = [title, body, ...Object.values(target)].join('\n');
    if (hasHidden(everything)) throw new Error(`${label}: the text has hidden control or direction characters`);
    if (SECRET.test(everything)) throw new Error(`${label}: the text looks like it contains a secret`);
    return { id: op.id, action: op.action, target, title, body };
  });
  const pulls = operations.filter(o => o.action === 'create-pull-request').length;
  // Pull requests may be published without asking, so they never travel with other writes.
  if (pulls && pulls !== operations.length) throw new Error('Pull requests go in their own operations file');
  return operations;
}

const hashOf = value => crypto.createHash('sha256').update(JSON.stringify(value)).digest('hex').slice(0, 12);

module.exports = { ACTIONS, resolve, hashOf };
