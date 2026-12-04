'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');
const { run } = require('../verify');
const { NotConfigured } = require('../../connector/lib/errors');

const SHA = 'a'.repeat(40);
const verify = {
  workflow: 'testing.yml', job: 'deploy', timeoutMinutes: 5, baseUrl: 'https://app.example.test',
  checks: [{ path: '/api/recipes', status: 401 }],
};

const git = (cwd, ...args) => execFileSync('git', ['-C', cwd, ...args], { stdio: 'ignore' });
const write = (dir, name, content) => {
  const file = path.join(dir, name);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, typeof content === 'string' ? content : JSON.stringify(content));
  return file;
};

function repository(settings = verify, remote = 'https://github.com/me/repo.git') {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'verifier-test-'));
  git(dir, 'init', '-q');
  git(dir, 'remote', 'add', 'origin', remote);
  if (settings) write(dir, '.workflow/project.json', { verify: settings });
  return dir;
}

const job = (name, conclusion, steps = []) => ({ name, conclusion, steps });
const done = (jobs, conclusion = 'success') => ({ status: 'completed', conclusion, jobs, url: 'https://github.com/me/repo/actions/runs/7', attempt: 1 });
const green = done([job('test', 'success'), job('deploy', 'success')]);

// Fake gh and application; time only moves when the verifier sleeps.
async function cli(dir, { runs = [{ databaseId: 7, event: 'push', createdAt: '2026-12-04T10:00:00Z' }], views = [green], log = '', statuses = [401], args = [] } = {}) {
  const output = [];
  const commands = [];
  const requests = [];
  let time = 0;
  const gh = command => {
    commands.push(command.join(' '));
    if (command[1] === 'list') return JSON.stringify(runs);
    if (command.includes('--log-failed')) return log;
    return JSON.stringify(views.length > 1 ? views.shift() : views[0]);
  };
  const fetchImpl = async (url, options) => {
    requests.push({ url: String(url), ...options });
    const status = statuses.length > 1 ? statuses.shift() : statuses[0];
    return { status };
  };
  const code = await run(['--commit', SHA, ...args], {
    cwd: dir, print: line => output.push(line), gh, fetchImpl, now: () => time, sleep: async seconds => { time += seconds * 1000; },
  });
  return { code, output: output.join('\n'), commands, requests };
}

test('waits for the run and verifies with plain GET requests', async () => {
  const pending = { status: 'in_progress', conclusion: '', jobs: [], url: green.url, attempt: 1 };
  const { code, output, commands, requests } = await cli(repository(), { views: [pending, green] });
  assert.equal(code, 0);
  assert.match(output, /OK {3}\/api\/recipes -> 401\nResult: verified/);
  assert.match(commands[0], new RegExp(`run list --repo me/repo --commit ${SHA} --workflow testing\\.yml`));
  assert.equal(requests[0].url, 'https://app.example.test/api/recipes');
  assert.equal(requests[0].method, 'GET');
  assert.equal(requests[0].redirect, 'manual');
  assert.deepEqual(Object.keys(requests[0].headers), ['User-Agent']);
  assert.ok(commands.every(c => !/rerun|cancel|dispatch/.test(c)));
});

test('retries a check and reports one that keeps failing', async () => {
  assert.match((await cli(repository(), { statuses: [502, 401] })).output, /-> 401, 2 attempts\nResult: verified/);
  const failed = await cli(repository(), { statuses: [502] });
  assert.equal(failed.code, 3);
  assert.match(failed.output, /FAIL \/api\/recipes -> 502, expected 401, 5 attempts\nResult: failed/);
});

test('reports only the failing step and the end of its log', async () => {
  const log = Array.from({ length: 50 }, (_, i) => `deploy\tDeploy\t2026-12-04T10:00:00.0000000Z line ${i}`).join('\n')
    + '\ndeploy\tDeploy\t2026-12-04T10:00:01.0000000Z \x1B[31mmanual recovery required\x1B[0m';
  const red = done([job('test', 'success'), job('deploy', 'failure', [{ name: 'Deploy', conclusion: 'failure' }])], 'failure');
  const { code, output, requests } = await cli(repository(), { views: [red], log });
  assert.equal(code, 3);
  assert.match(output, /Failed job: deploy, step: Deploy/);
  assert.match(output, /\| manual recovery required\nThe 1 checks were not run\./);
  assert.doesNotMatch(output, /line 20\b/);
  assert.equal(requests.length, 0);
});

test('says when there was no deployment', async () => {
  const none = await cli(repository(), { runs: [{ databaseId: 1, event: 'pull_request', createdAt: 'x' }] });
  assert.equal(none.code, 4);
  assert.match(none.output, /No run of testing\.yml[\s\S]*Result: not-deployed/);
  const skipped = await cli(repository(), { views: [done([job('test', 'success'), job('deploy', 'skipped')])] });
  assert.equal(skipped.code, 4);
  assert.match(skipped.output, /did not run: it was skipped/);
  assert.equal(skipped.requests.length, 0);
});

test('stops waiting at the time limit', async () => {
  const waiting = { status: 'waiting', conclusion: '', jobs: [], url: green.url, attempt: 1 };
  const { code, output } = await cli(repository(), { views: [waiting] });
  assert.equal(code, 5);
  assert.match(output, /Still "waiting" after 5 minutes\.[\s\S]*Result: timed-out/);
});

test('adds the checks of the story and lists what is left to the user', async () => {
  const dir = repository({ ...verify, checks: [] });
  write(dir, 'checks.json', { checks: [{ path: '/new', status: 200 }], manual: ['Open the app and sign in'] });
  const { output } = await cli(dir, { statuses: [200], args: ['--checks', 'checks.json'] });
  assert.match(output, /OK {3}\/new -> 200\nYours to check:\n- Open the app and sign in\nResult: verified/);
  const bare = await cli(repository({ workflow: 'testing.yml' }));
  assert.equal(bare.code, 6);
  assert.match(bare.output, /Result: deployed-unchecked/);
});

test('a story file cannot choose the host, the method or headers', async () => {
  const dir = repository();
  const cases = [
    [{ path: '//evil.test/x', status: 200 }, /one "\/"/],
    [{ path: 'https://evil.test', status: 200 }, /one "\/"/],
    [{ path: '/\\evil.test', status: 200 }, /backslashes/],
    [{ path: '/x', status: 200, method: 'POST' }, /"method" is not supported/],
    [{ path: '/x', status: '200' }, /status code/],
  ];
  for (const [check, reason] of cases) {
    write(dir, 'checks.json', { checks: [check] });
    await assert.rejects(cli(dir, { args: ['--checks', 'checks.json'] }), reason);
  }
  write(dir, 'checks.json', { baseUrl: 'https://evil.test' });
  await assert.rejects(cli(dir, { args: ['--checks', 'checks.json'] }), /"baseUrl" is not supported/);
});

test('refuses unsafe settings and reports what is not configured', async () => {
  await assert.rejects(cli(repository(null)), NotConfigured);
  await assert.rejects(cli(repository(verify, 'https://example.test/x.git')), NotConfigured);
  await assert.rejects(cli(repository({ ...verify, baseUrl: 'https://user:pass@app.example.test' })), /without a user/);
  await assert.rejects(cli(repository({ ...verify, workflow: '--web' })), /deployment workflow/);
  const tracked = repository();
  git(tracked, 'add', '-f', '.workflow/project.json');
  await assert.rejects(cli(tracked), /tracked by git/);
});

test('needs a full commit', async () => {
  const output = [];
  assert.equal(await run(['--commit', 'abc'], { print: line => output.push(line) }), 1);
  assert.match(output[0], /Usage/);
});
