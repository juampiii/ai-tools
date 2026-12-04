#!/usr/bin/env node
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { load, NotConfigured } = require('./lib/config');
const { ACTIONS, resolve, codeOf } = require('./lib/operations');
const ADAPTERS = { 'azure-devops': require('./lib/azure-devops'), github: require('./lib/github') };

const USAGE = `Usage: node connector.js [--repo <dir>] <command>
  config                    show where this project reads and publishes
  read card <id>            title, description, state, links and comments
  read pr <number>          description, state, reviews and checks
  read wiki <path>          content of a wiki page
  prepare <operations.json> show what would be published and print its code
  publish <code>            publish exactly what was prepared`;

const PLANS = path.join(os.tmpdir(), 'workflow-connector');

function context(cwd, env, fetchImpl) {
  const { config, roots } = load(cwd);
  const adapter = section => {
    const settings = config[section];
    if (!settings) throw new NotConfigured(`Not configured: .workflow/project.json has no "${section}" section`);
    const token = env[settings.tokenEnv];
    if (!token) throw new NotConfigured(`Not configured: the environment variable ${settings.tokenEnv} is empty`);
    return ADAPTERS[settings.type].create(settings, token, fetchImpl);
  };
  const tokens = () => Object.keys(config).map(s => env[config[s]?.tokenEnv]).filter(Boolean);
  return { config, roots, adapter, tokens };
}

const ledgerFile = roots => path.join(roots.main, '.workflow', 'published.json');
const readLedger = roots => (fs.existsSync(ledgerFile(roots)) ? JSON.parse(fs.readFileSync(ledgerFile(roots), 'utf8')) : {});

// Everything that publish will use. Its hash is the confirmation code.
async function plan(ctx, file) {
  const ledger = readLedger(ctx.roots);
  const steps = [];
  for (const op of resolve(file, ctx.roots)) {
    const spec = ACTIONS[op.action];
    const adapter = ctx.adapter(spec.section);
    if (typeof adapter[spec.method] !== 'function') throw new Error(`${op.id}: ${adapter.describe()} does not support ${op.action}`);
    const destination = adapter.describe();
    const done = spec.repeats ? ledger[`${destination}|${op.id}`] || null : null;
    const current = op.action === 'upsert-wiki-page' ? await adapter.readWiki(op.target.path) : null;
    if (ctx.tokens().some(t => `${op.title}\n${op.body}`.includes(t))) throw new Error(`${op.id}: the text contains a token`);
    steps.push({ ...op, destination, done, current });
  }
  const code = codeOf(steps.map(s => [s.id, s.action, s.target, s.title, s.body, s.destination, s.done, s.current?.etag ?? null]));
  return { code, steps };
}

function preview({ code, steps }) {
  const out = [];
  for (const s of steps) {
    out.push(`=== ${s.id}: ${s.action} -> ${s.destination}`, `target: ${JSON.stringify(s.target)}`);
    if (s.done) { out.push(`ALREADY PUBLISHED (${s.done}); it will be skipped`, ''); continue; }
    if (s.current) {
      if (!s.current.exists) out.push('The page does not exist; it will be created.');
      else {
        const kept = new Set(s.body.split('\n'));
        const removed = s.current.content.replace(/\r\n/g, '\n').split('\n').filter(l => l.trim() && !kept.has(l));
        out.push(`The page exists and will be replaced. Lines removed or changed: ${removed.length}`, ...removed.map(l => `  - ${l}`));
      }
    }
    if (s.title) out.push(`title: ${s.title}`);
    if (s.body) out.push('--- text ---', s.body, '--- end ---');
    out.push('');
  }
  out.push(`Code: ${code}`, 'Nothing was published. Publish with: publish ' + code);
  return out.join('\n');
}

function show(kind, data) {
  const list = (title, items, line) => (items?.length ? [`\n## ${title}`, ...items.map(line)] : []);
  if (kind === 'wiki') return data.exists ? data.content : 'The page does not exist.';
  const out = [`# ${data.id ?? data.number} ${data.title}`, `${data.type ? `${data.type}, ` : ''}state: ${data.state}`];
  if (data.head) out.push(`${data.head} -> ${data.base}`);
  if (data.tags) out.push(`tags: ${data.tags}`);
  if (data.description) out.push('\n## Description', data.description);
  if (data.acceptanceCriteria) out.push('\n## Acceptance criteria', data.acceptanceCriteria);
  out.push(...list('Links', data.links, l => `- ${l.kind} ${l.id} ${l.type || ''} [${l.state || '?'}] ${l.title || ''}`));
  out.push(...list('Checks', data.checks, c => `- ${c.name}: ${c.result}`));
  out.push(...list('Reviews', data.reviews, r => `- ${r.author}: ${r.state} ${r.text}`));
  out.push(...list('Comments', data.comments, c => `- ${c.author}${c.file ? ` (${c.file}:${c.line})` : ''}${c.date ? ` ${c.date.slice(0, 10)}` : ''}: ${c.text}`));
  if (data.truncated) out.push('\n(Some entries were not read: the list is longer.)');
  return out.join('\n');
}

async function run(argv, { env = process.env, fetchImpl, cwd = process.cwd(), print = console.log } = {}) {
  const args = [...argv];
  if (args[0] === '--repo') cwd = path.resolve(cwd, args.splice(0, 2)[1] || '.');
  const [command, ...rest] = args;
  if (!['config', 'read', 'prepare', 'publish'].includes(command)) { print(USAGE); return 1; }
  const ctx = context(cwd, env, fetchImpl);

  if (command === 'config') {
    for (const section of ['tracker', 'wiki', 'code']) {
      const s = ctx.config[section];
      print(s ? `${section}: ${ADAPTERS[s.type].create(s, '', fetchImpl).describe()} (token ${s.tokenEnv}: ${env[s.tokenEnv] ? 'set' : 'EMPTY'})` : `${section}: not configured`);
    }
    return 0;
  }
  if (command === 'read') {
    const [kind, id] = rest;
    const readers = { card: ['tracker', 'readCard'], pr: ['code', 'readPullRequest'], wiki: ['wiki', 'readWiki'] };
    if (!Object.hasOwn(readers, kind) || !id) { print(USAGE); return 1; }
    const [section, method] = readers[kind];
    print(show(kind, await ctx.adapter(section)[method](id)));
    return 0;
  }
  if (command === 'prepare') {
    if (!rest[0]) { print(USAGE); return 1; }
    const file = path.resolve(cwd, rest[0]);
    const prepared = await plan(ctx, file);
    fs.mkdirSync(PLANS, { recursive: true });
    fs.writeFileSync(path.join(PLANS, `${prepared.code}.json`), JSON.stringify({ file, repository: ctx.roots.main }));
    print(preview(prepared));
    return 0;
  }

  const code = rest[0] || '';
  const stored = path.join(PLANS, `${code}.json`);
  if (!/^[0-9a-f]{12}$/.test(code) || !fs.existsSync(stored)) throw new Error('Unknown code. Run prepare again and show its result.');
  const saved = JSON.parse(fs.readFileSync(stored, 'utf8'));
  if (saved.repository !== ctx.roots.main) throw new Error('This code was prepared for another repository.');
  const prepared = await plan(ctx, saved.file);
  if (prepared.code !== code) throw new Error('The text, the destination or the target page changed. Run prepare again and show its result.');
  fs.rmSync(stored);
  for (const s of prepared.steps) {
    if (s.done) { print(`${s.id}: skipped, already published (${s.done})`); continue; }
    const spec = ACTIONS[s.action];
    const adapter = ctx.adapter(spec.section);
    let url;
    if (s.action === 'upsert-wiki-page') url = await adapter.upsertWiki(s.target, s.body, s.current);
    else if (s.action === 'set-state') url = await adapter.setState(s.target);
    else if (spec.title) url = await adapter[spec.method](s.target, s.title, s.body);
    else url = await adapter[spec.method](s.target, s.body);
    if (spec.repeats) {
      const ledger = readLedger(ctx.roots);
      ledger[`${s.destination}|${s.id}`] = url;
      fs.writeFileSync(ledgerFile(ctx.roots), `${JSON.stringify(ledger, null, 2)}\n`);
    }
    print(`${s.id}: published ${url}`);
  }
  return 0;
}

// Exit codes: 0 done, 1 error, 2 not configured (the caller falls back to its own tools).
if (require.main === module) {
  run(process.argv.slice(2)).then(code => { process.exitCode = code; }, error => {
    console.error(error.message);
    process.exitCode = error instanceof NotConfigured ? 2 : 1;
  });
}

module.exports = { run };
