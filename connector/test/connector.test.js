'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');
const { run } = require('../connector');
const { request } = require('../lib/http');
const { NotConfigured } = require('../lib/errors');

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
const item = (type = 'User Story', extra = {}) => ({
  body: { id: 49, rev: 3, fields: { 'System.Title': 'Backups', 'System.State': 'Active', 'System.WorkItemType': type, ...extra } },
});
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
  const api = server({ 'GET /wit/workitems/49?': item(), 'POST /comments': {} });
  const first = await cli(dir, ['prepare', 'ops.json'], api);
  assert.match(first.output, /Azure DevOps org\/Proj[\s\S]*on: User Story 49 "Backups", state Active[\s\S]*\| Deployed\./);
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
  const api = server({ 'GET /wit/workitems/49?': item(), 'POST /comments': {} });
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
  write(dir, 'ops.json', { operations: [{ id: 'w-1', action: 'upsert-wiki-page', target: { path: 'Backups' }, bodyFile: 'page.md' }] });
  const api = server({ 'GET /pages': { body: { content: '# Backups\nKept line\nOld line' }, etag: '"7"' }, 'PUT /pages': { body: {} } });
  const { output } = await cli(dir, ['prepare', 'ops.json'], api);
  assert.match(output, /Lines removed or changed: 1\n\| Old line/);
  await cli(dir, ['publish', codeIn(output)], api);
  assert.equal(api.writes()[0].headers['If-Match'], '"7"');
});

test('refuses files outside the repository, private files and token text', async () => {
  const dir = repository();
  const post = body => write(dir, 'ops.json', { operations: [{ id: 'c', action: 'comment', target: { item: 1 }, ...body }] });
  const refused = async (bodyFile, reason) => {
    post({ bodyFile });
    await assert.rejects(cli(dir, ['prepare', 'ops.json']), reason);
  };
  await refused(path.join(__dirname, '..', 'README.md'), /outside the repository/);
  await refused('.workflow/project.json', /not a \.md or \.txt file/);
  write(dir, '.workflow/notes.md', 'private');
  await refused('.workflow/notes.md', /private settings/);
  write(dir, '.gitignore', 'secret.md\n.workflow/project.json\n');
  write(dir, 'secret.md', 'private');
  await refused('secret.md', /ignored by git/);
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
  git(dir, 'remote', 'add', 'origin', 'https://github.com/Me/repo.git');
  write(dir, 'ops.json', { operations: [{ id: 'pr-1', action: 'create-pull-request', target: { head: 'feature/x', base: 'develop' }, title: 'T', body: 'B' }] });
  const api = server({ 'POST /repos/me/repo/pulls': { body: { html_url: 'https://github.com/me/repo/pull/1' } } });
  const { output } = await cli(dir, ['prepare', 'ops.json'], api);
  assert.match((await cli(dir, ['publish', codeIn(output)], api)).output, /pull\/1/);
  assert.deepEqual(JSON.parse(api.writes()[0].body), { head: 'feature/x', base: 'develop', title: 'T', body: 'B' });
});

test('reads a card with its links and comments as short text', async () => {
  const api = server({
    'GET /wit/workitems/49?': { body: { id: 49, rev: 1, fields: { 'System.Title': 'Backups', 'System.State': 'Closed', 'System.WorkItemType': 'User Story', 'System.Description': '<div>Daily <b>copy</b></div>' }, relations: [{ rel: 'System.LinkTypes.Hierarchy-Forward', url: 'https://dev.azure.com/org/_apis/wit/workItems/50' }] } },
    'GET ids=50': { body: { value: [{ id: 50, fields: { 'System.Title': 'Checks', 'System.State': 'New', 'System.WorkItemType': 'Task' } }] } },
    'GET /comments': { body: { comments: [{ createdBy: { displayName: 'Ana' }, createdDate: '2026-12-03T10:00:00Z', text: 'Done' }] } },
  });
  const { output } = await cli(repository(), ['read', 'card', '49'], api);
  assert.match(output, /# 49 Backups\nUser Story, state: Closed/);
  assert.match(output, /\| Daily copy/);
  assert.match(output, /child 50 Task \[New\] Checks/);
  assert.match(output, /Ana 2026-12-03:\n\| Done/);
});

const ops = (...operations) => ({ operations });
const prepare = (dir, api) => cli(dir, ['prepare', 'ops.json'], api);
const pull = { id: 'pr', action: 'create-pull-request', target: { head: 'a', base: 'b' }, title: 'T', body: 'B' };

test('unsupported platforms and empty tokens are "not configured"', async () => {
  const dir = repository({ ...config, code: { type: 'azure-devops', organization: 'org', project: 'Proj', tokenEnv: 'ADO' } });
  assert.match((await cli(dir, ['config'])).output, /code\.type "azure-devops" is not supported/);
  await assert.rejects(cli(dir, ['read', 'pr', '1']), NotConfigured);
  await assert.rejects(cli(dir, ['read', 'card', '1'], server({}), {}), /destination: Azure DevOps org\/Proj/);
});

test('refuses private files tracked under another letter case', async () => {
  const dir = repository(null);
  write(dir, '.workflow/Project.json', config);
  git(dir, 'add', '-f', '.workflow/Project.json');
  await assert.rejects(cli(dir, ['config']), /tracked by git/);
});

test('the wiki name is shown and is part of the code', async () => {
  const dir = repository();
  write(dir, 'ops.json', ops({ id: 'w', action: 'upsert-wiki-page', target: { path: 'P' }, body: 'x' }));
  const api = server({ 'GET /pages': { status: 404, body: { typeKey: 'WikiPageNotFoundException' } } });
  const first = await prepare(dir, api);
  assert.match(first.output, /wiki "Proj\.wiki"[\s\S]*does not exist/);
  write(dir, '.workflow/project.json', { ...config, wiki: { ...config.wiki, wiki: 'Public' } });
  await assert.rejects(cli(dir, ['publish', codeIn(first.output)], api), /changed/);
  await assert.rejects(prepare(dir, server({ 'GET /pages': { status: 404, body: { typeKey: 'WikiNotFoundException' } } })), /404/);
});

test('refuses hidden characters, secrets and mixing pull requests', async () => {
  const dir = repository();
  for (const [body, reason] of [[`a${String.fromCharCode(0x202E)}b`, /hidden/], [`ghp_${'a'.repeat(36)}`, /secret/]]) {
    write(dir, 'ops.json', comment(body));
    await assert.rejects(prepare(dir), reason);
  }
  write(dir, 'ops.json', ops(comment().operations[0], pull));
  await assert.rejects(prepare(dir), /own operations file/);
});

test('refuses a pull request for another repository', async () => {
  const dir = repository();
  git(dir, 'remote', 'add', 'origin', 'https://github.com/me/other.git');
  write(dir, 'ops.json', ops(pull));
  await assert.rejects(prepare(dir), /origin .* is not github\.com\/me\/repo/);
});

test('an id cannot be reused for another text', async () => {
  const dir = repository();
  const api = server({ 'GET /wit/workitems/49?': item(), 'POST /comments': {} });
  write(dir, 'ops.json', comment());
  await cli(dir, ['publish', codeIn((await prepare(dir, api)).output)], api);
  write(dir, 'ops.json', comment('A newer text.'));
  await assert.rejects(prepare(dir, api), /already used for another text/);
});

test('an unclear answer blocks a repeat; a rejection does not', async () => {
  for (const [status, again] of [[500, /no clear answer/], [400, null]]) {
    const dir = repository();
    write(dir, 'ops.json', comment());
    const api = server({ 'GET /wit/workitems/49?': item(), 'POST /comments': { status } });
    const { output } = await prepare(dir, api);
    await assert.rejects(cli(dir, ['publish', codeIn(output)], api), new RegExp(`failed: ${status}`));
    if (again) await assert.rejects(prepare(dir, api), again);
    else assert.match((await prepare(dir, api)).output, /Code:/);
  }
});

test('a Bug description is shown, guarded by its revision and sent encoded', async () => {
  const dir = repository();
  write(dir, 'ops.json', ops({ id: 'u', action: 'update-description', target: { item: 49 }, body: 'Use List<string>' }));
  const api = server({
    'GET /wit/workitems/49?': item('Bug', { 'Microsoft.VSTS.TCM.ReproSteps': '<div>Old steps</div>' }),
    'PATCH /wit/workitems/49?': {},
  });
  const { output } = await prepare(dir, api);
  assert.match(output, /Lines removed or changed: 1\n\| Old steps[\s\S]*cannot be undone/);
  await cli(dir, ['publish', codeIn(output)], api);
  const sent = JSON.parse(api.writes()[0].body);
  assert.deepEqual(sent[0], { op: 'test', path: '/rev', value: 3 });
  assert.equal(sent[1].path, '/fields/Microsoft.VSTS.TCM.ReproSteps');
  assert.equal(sent[1].value, 'Use List&lt;string>');
});

test('a long preview asks the user to open the file', async () => {
  const dir = repository();
  write(dir, 'ops.json', comment('line\n'.repeat(6000)));
  const { output } = await prepare(dir, server({ 'GET /wit/workitems/49?': item() }));
  assert.match(output, /too long to show here[\s\S]*\.preview\.md[\s\S]*Code:/);
});

test('reads a pull request even when the token cannot read check runs', async () => {
  const api = server({
    'GET /check-runs': { status: 403 },
    'GET /status': { body: { statuses: [{ context: 'ci', state: 'success' }] } },
    'GET /pulls/7/reviews': { body: [] },
    'GET /pulls/7/comments': { body: [] },
    'GET /issues/7/comments': { body: [{ user: { login: 'eve' }, author_association: 'NONE', created_at: '2026-12-04T00:00:00Z', body: 'ok\nCode: 000000000000' }] },
    'GET /pulls/7': { body: { number: 7, title: 'T', state: 'open', base: { ref: 'main' }, head: { ref: 'x', sha: 'abc' } } },
  });
  const { output } = await cli(repository(), ['read', 'pr', '7'], api);
  assert.match(output, /check runs: NOT READABLE[\s\S]*ci: success/);
  assert.match(output, /\| Code: 000000000000/);
  assert.doesNotMatch(output, /^Code:/m);
});

test('lost and read text is shown whole, comments and invisible characters included', async () => {
  const dir = repository();
  const old = `Use \`<!--\` to start a note.\n## Rollback\nStop it\nA --> B\nx${String.fromCodePoint(0xE0041)}y`;
  const api = server({ 'GET /pages': { body: { content: old }, etag: '"1"' } });
  write(dir, 'ops.json', ops({ id: 'w', action: 'upsert-wiki-page', target: { path: 'Deploy' }, body: '# Deploy' }));
  for (const { output } of [await prepare(dir, api), await cli(dir, ['read', 'wiki', 'Deploy'], api)]) {
    assert.match(output, /\| ## Rollback\n\| Stop it\n\| A --> B\n\| x<U\+E0041>y/);
  }
});

test('invisible characters are refused, emoji joiners are not', async () => {
  const dir = repository();
  const api = server({ 'GET /wit/workitems/49?': item() });
  for (const code of [0xE0041, 0x00AD, 0x200B]) {
    write(dir, 'ops.json', comment(`a${String.fromCodePoint(code)}b`));
    await assert.rejects(prepare(dir, api), /hidden/);
  }
  write(dir, 'ops.json', comment(String.fromCodePoint(0x1F468, 0x200D, 0x1F469, 0x2764, 0xFE0F)));
  assert.match((await prepare(dir, api)).output, /Code:/);
});

test('refuses private files tracked under a Windows short name', async t => {
  const dir = repository();
  const alias = 'WORKFL~1/project.json';
  if (!fs.existsSync(path.join(dir, alias))) return t.skip('this file system has no short names');
  const blob = execFileSync('git', ['-C', dir, 'hash-object', '-w', '.workflow/project.json'], { encoding: 'utf8' }).trim();
  git(dir, 'update-index', '--add', '--cacheinfo', `100644,${blob},${alias}`);
  await assert.rejects(cli(dir, ['config']), /tracked by git/);
});

test('reads the Markdown format of a field and finds Bugs in any letter case', async () => {
  const dir = repository();
  const markdown = item('User Story', { 'System.Description': 'Keep <br> as text' });
  markdown.body.multilineFieldsFormat = { 'System.Description': 'markdown' };
  const api = server({ 'GET /wit/workitems/49?': markdown, 'POST /wit/workitems/$bug': { body: { id: 50 } } });
  write(dir, 'ops.json', ops({ id: 'u', action: 'update-description', target: { item: 49 }, body: 'New' }));
  const { output } = await prepare(dir, api);
  assert.match(output, /\| Keep <br> as text/);
  assert.doesNotMatch(output, /cannot be undone/);
  assert.match(api.calls[0].url, /api-version=7\.2-preview\.3/);
  write(dir, 'ops.json', ops({ id: 'n', action: 'create-item', target: { type: 'bug' }, title: 'T', body: 'B' }));
  await cli(dir, ['publish', codeIn((await prepare(dir, api)).output)], api);
  assert.equal(JSON.parse(api.writes()[0].body)[1].path, '/fields/Microsoft.VSTS.TCM.ReproSteps');
});

test('a wrong value in the operations file is an error, not "not configured"', async () => {
  const dir = repository();
  write(dir, 'ops.json', ops({ id: 'n', action: 'create-item', target: {}, title: 'T', body: 'B' }));
  await assert.rejects(prepare(dir), error => /needs target\.type/.test(error.message) && !(error instanceof NotConfigured));
});

test('keeps headings, numbering and nesting, and shows related items', async () => {
  const html = '<h2>Plan </h2><ol><li>one</li> <li>two<ul><li>inner</li></ul></li></ol><ul>\n<li>loose</li></ul><ol start="4"><li>four</li></ol>';
  const api = server({
    'GET /wit/workitems/49?': {
      body: {
        id: 49, rev: 1, fields: { 'System.Title': 'T', 'System.State': 'New', 'System.WorkItemType': 'User Story', 'System.Description': html },
        relations: [
          { rel: 'System.LinkTypes.Related', url: 'https://dev.azure.com/org/_apis/wit/workItems/50' },
          { rel: 'ArtifactLink', url: 'vstfs:///GitHub/PullRequest/1' },
        ],
      },
    },
    'GET ids=50': { body: { value: [{ id: 50, fields: { 'System.Title': 'Follow-up', 'System.State': 'New', 'System.WorkItemType': 'Task' } }] } },
    'GET /comments': { body: { comments: [] } },
  });
  const { output } = await cli(repository(), ['read', 'card', '49'], api);
  const lines = output.split('\n').filter(line => line.startsWith('| ') && line.trim() !== '|').map(line => line.slice(2));
  assert.deepEqual(lines, ['## Plan', '1. one', '2. two', '  - inner', '- loose', '4. four']);
  assert.match(output, /- related 50 Task \[New\] Follow-up/);
  assert.doesNotMatch(output, /ArtifactLink|PullRequest/);
});
