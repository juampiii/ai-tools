'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');
const { run } = require('../connector');
const { request } = require('../lib/http');
const { NotConfigured } = require('../lib/config');

const env = { ADO: 'ado-secret-value', GH: 'gh-secret-value' };
const config = {
  tracker: { type: 'azure-devops', organization: 'org', project: 'Proj', tokenEnv: 'ADO' },
  wiki: { type: 'azure-devops', organization: 'org', project: 'Proj', tokenEnv: 'ADO' },
  code: { type: 'github', owner: 'me', repository: 'repo', tokenEnv: 'GH' },
};

const git = (cwd, ...args) => execFileSync('git', ['-C', cwd, ...args], { stdio: 'ignore' });
const write = (dir, name, content) => {
  const file = path.join(dir, name);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, typeof content === 'string' ? content : JSON.stringify(content));
  return file;
};

function repository(settings = config) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'connector-test-'));
  git(dir, 'init', '-q');
  write(dir, '.gitignore', '.workflow/project.json\n.workflow/published.json\n');
  git(dir, 'add', '.');
  git(dir, '-c', 'user.name=t', '-c', 'user.email=t@localhost', 'commit', '-qm', 'init');
  if (settings) write(dir, '.workflow/project.json', settings);
  return dir;
}

// Answers by "METHOD path-fragment"; records every call.
function server(routes) {
  const calls = [];
  const fetchImpl = async (url, options) => {
    calls.push({ url, ...options });
    const key = Object.keys(routes).find(k => { const [method, part] = k.split(' '); return method === options.method && url.includes(part); });
    const { status = 200, body = {}, etag = null } = key ? routes[key] : { status: 404 };
    return { status, ok: status < 300, text: async () => JSON.stringify(body), headers: { get: () => etag } };
  };
  return { calls, fetchImpl, writes: () => calls.filter(c => c.method !== 'GET') };
}

async function cli(dir, args, api = server({}), environment = env) {
  const output = [];
  const status = await run(args, { cwd: dir, env: environment, fetchImpl: api.fetchImpl, print: l => output.push(l) });
  return { status, output: output.join('\n') };
}
const codeIn = text => text.match(/Code: ([0-9a-f]{12})/)[1];
const comment = (body = 'Deployed.') => ({ operations: [{ id: 'c-1', action: 'comment', target: { item: 49 }, body }] });

test('a missing file or token is "not configured"', async () => {
  await assert.rejects(cli(repository(null), ['config']), NotConfigured);
  await assert.rejects(cli(repository(), ['read', 'card', '1'], server({}), {}), /ADO is empty/);
});

test('refuses a tracked settings file, a pasted token and unsafe names', async () => {
  const tracked = repository();
  git(tracked, 'add', '-f', '.workflow/project.json');
  await assert.rejects(cli(tracked, ['config']), /tracked by git/);
  await assert.rejects(cli(repository({ code: { ...config.code, tokenEnv: 'ghp_abc123' } }), ['config']), /name of an environment variable/);
  await assert.rejects(cli(repository({ code: { ...config.code, owner: 'evil.com/x' } }), ['config']), /not allowed/);
});

test('only official hosts are contacted', async () => {
  await assert.rejects(request('https://example.com/x'), /not an official host/);
});

test('config shows destinations and never a token', async () => {
  const { output } = await cli(repository(), ['config']);
  assert.match(output, /Azure DevOps org\/Proj/);
  assert.match(output, /GitHub me\/repo/);
  assert.ok(!output.includes('secret'));
});

test('prepare writes nothing; publish writes once and does not repeat', async () => {
  const dir = repository();
  write(dir, 'ops.json', comment());
  const api = server({ 'POST /comments': {} });
  const first = await cli(dir, ['prepare', 'ops.json'], api);
  assert.match(first.output, /Azure DevOps org\/Proj[\s\S]*Deployed\./);
  assert.equal(api.writes().length, 0);
  await cli(dir, ['publish', codeIn(first.output)], api);
  assert.equal(api.writes().length, 1);
  assert.equal(api.writes()[0].redirect, 'error');
  await assert.rejects(cli(dir, ['publish', codeIn(first.output)], api), /Unknown code/);
  const second = await cli(dir, ['prepare', 'ops.json'], api);
  assert.match(second.output, /ALREADY PUBLISHED/);
  await cli(dir, ['publish', codeIn(second.output)], api);
  assert.equal(api.writes().length, 1);
});

test('a change after prepare invalidates the code', async () => {
  const dir = repository();
  write(dir, 'ops.json', comment());
  const api = server({ 'POST /comments': {} });
  const { output } = await cli(dir, ['prepare', 'ops.json'], api);
  write(dir, 'ops.json', comment('Something else.'));
  await assert.rejects(cli(dir, ['publish', codeIn(output)], api), /changed/);
  write(dir, 'ops.json', comment());
  write(dir, '.workflow/project.json', { ...config, tracker: { ...config.tracker, project: 'Other' } });
  await assert.rejects(cli(dir, ['publish', codeIn(output)], api), /changed/);
  assert.equal(api.writes().length, 0);
});

test('a wiki update shows what it removes and sends the page version', async () => {
  const dir = repository();
  write(dir, 'page.md', '# Backups\nKept line\n');
  write(dir, 'ops.json', { operations: [{ id: 'w-1', action: 'upsert-wiki-page', target: { path: '/Backups' }, bodyFile: 'page.md' }] });
  const api = server({ 'GET /pages': { body: { content: '# Backups\nKept line\nOld line' }, etag: '"7"' }, 'PUT /pages': { body: {} } });
  const { output } = await cli(dir, ['prepare', 'ops.json'], api);
  assert.match(output, /Lines removed or changed: 1\n {2}- Old line/);
  await cli(dir, ['publish', codeIn(output)], api);
  assert.equal(api.writes()[0].headers['If-Match'], '"7"');
});

test('refuses files outside the repository, private files and token text', async () => {
  const dir = repository();
  const post = body => write(dir, 'ops.json', { operations: [{ id: 'c', action: 'comment', target: { item: 1 }, ...body }] });
  post({ bodyFile: process.execPath });
  await assert.rejects(cli(dir, ['prepare', 'ops.json']), /outside the repository/);
  post({ bodyFile: '.workflow/project.json' });
  await assert.rejects(cli(dir, ['prepare', 'ops.json']), /private settings/);
  post({ body: `token is ${env.GH}` });
  await assert.rejects(cli(dir, ['prepare', 'ops.json']), /contains a token/);
  post({ body: 'a', bodyFile: 'b' });
  await assert.rejects(cli(dir, ['prepare', 'ops.json']), /exactly one/);
});

test('a worktree uses the settings of the main checkout', async () => {
  const dir = repository();
  const worktree = `${dir}-wt`;
  git(dir, 'worktree', 'add', '-q', worktree, '-b', 'story');
  assert.match((await cli(worktree, ['config'])).output, /GitHub me\/repo/);
});

test('opens a pull request in the code platform', async () => {
  const dir = repository();
  write(dir, 'ops.json', { operations: [{ id: 'pr-1', action: 'create-pull-request', target: { head: 'feature/x', base: 'develop' }, title: 'T', body: 'B' }] });
  const api = server({ 'POST /repos/me/repo/pulls': { body: { html_url: 'https://github.com/me/repo/pull/1' } } });
  const { output } = await cli(dir, ['prepare', 'ops.json'], api);
  assert.match((await cli(dir, ['publish', codeIn(output)], api)).output, /pull\/1/);
  assert.deepEqual(JSON.parse(api.writes()[0].body), { head: 'feature/x', base: 'develop', title: 'T', body: 'B' });
});

test('reads a card with its links and comments as short text', async () => {
  const api = server({
    'GET /wit/workitems/49?': { body: { id: 49, fields: { 'System.Title': 'Backups', 'System.State': 'Closed', 'System.WorkItemType': 'User Story', 'System.Description': '<div>Daily <b>copy</b></div>' }, relations: [{ rel: 'System.LinkTypes.Hierarchy-Forward', url: 'https://dev.azure.com/org/_apis/wit/workItems/50' }] } },
    'GET ids=50': { body: { value: [{ id: 50, fields: { 'System.Title': 'Checks', 'System.State': 'New', 'System.WorkItemType': 'Task' } }] } },
    'GET /comments': { body: { comments: [{ createdBy: { displayName: 'Ana' }, createdDate: '2026-12-03T10:00:00Z', text: 'Done' }] } },
  });
  const { output } = await cli(repository(), ['read', 'card', '49'], api);
  assert.match(output, /# 49 Backups\nUser Story, state: Closed/);
  assert.match(output, /Daily copy/);
  assert.match(output, /child 50 Task \[New\] Checks/);
  assert.match(output, /Ana 2026-12-03: Done/);
});
