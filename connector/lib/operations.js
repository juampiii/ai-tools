'use strict';
const crypto = require('crypto');
const fs = require('fs');
const os = require('os');
const path = require('path');

// section: which configured platform receives it. repeats: publishing twice duplicates it.
const ACTIONS = {
  comment: { section: 'tracker', method: 'comment', target: ['item'], body: true, repeats: true },
  'update-description': { section: 'tracker', method: 'updateDescription', target: ['item'], body: true },
  'set-state': { section: 'tracker', method: 'setState', target: ['item', 'state'] },
  'create-item': { section: 'tracker', method: 'createItem', target: [], title: true, body: true, repeats: true },
  'upsert-wiki-page': { section: 'wiki', method: 'upsertWiki', target: ['path'], body: true },
  'create-pull-request': { section: 'code', method: 'createPullRequest', target: ['head', 'base'], title: true, body: true, repeats: true },
};

const real = p => fs.realpathSync(path.resolve(p));
const inside = (file, dir) => { const r = path.relative(dir, file); return r !== '' && !r.startsWith('..') && !path.isAbsolute(r); };

function readBodyFile(file, roots) {
  const full = real(path.resolve(roots.current, file));
  const allowed = [roots.current, roots.main, os.tmpdir()].map(real);
  if (!allowed.some(dir => inside(full, dir))) throw new Error(`Refused: ${file} is outside the repository and the temporary folder`);
  const name = path.basename(full).toLowerCase();
  if (name.startsWith('.env') || (name === 'project.json' && path.basename(path.dirname(full)) === '.workflow')) {
    throw new Error(`Refused: ${file} can hold private settings`);
  }
  return fs.readFileSync(full, 'utf8').replace(/^﻿/, '').replace(/\r\n/g, '\n');
}

// Validates the operations file and returns each operation with its final text.
function resolve(file, roots) {
  const document = JSON.parse(fs.readFileSync(file, 'utf8').replace(/^﻿/, ''));
  if (!Array.isArray(document.operations) || document.operations.length === 0) throw new Error('The file needs a non-empty "operations" list');
  const seen = new Set();
  return document.operations.map((op, index) => {
    const label = op.id || `operation ${index + 1}`;
    const spec = Object.hasOwn(ACTIONS, op.action) ? ACTIONS[op.action] : null;
    if (!op.id) throw new Error(`${label}: id is required`);
    if (seen.has(op.id)) throw new Error(`${label}: id is repeated`);
    seen.add(op.id);
    if (!spec) throw new Error(`${label}: action must be one of ${Object.keys(ACTIONS).join(', ')}`);
    const target = op.target || {};
    for (const key of spec.target) if (!target[key]) throw new Error(`${label}: target.${key} is required`);
    if (spec.title && !op.title?.trim()) throw new Error(`${label}: title is required`);
    let body = '';
    if (spec.body) {
      if ((op.body === undefined) === (op.bodyFile === undefined)) throw new Error(`${label}: give exactly one of body and bodyFile`);
      body = op.body !== undefined ? String(op.body) : readBodyFile(op.bodyFile, roots);
      if (!body.trim()) throw new Error(`${label}: the body is empty`);
    }
    return { id: op.id, action: op.action, target, title: spec.title ? op.title.trim() : '', body };
  });
}

const codeOf = value => crypto.createHash('sha256').update(JSON.stringify(value)).digest('hex').slice(0, 12);

module.exports = { ACTIONS, resolve, codeOf };
