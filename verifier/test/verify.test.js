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
async function cli(dir, { runs = [{ databaseId: 7, event: 'push', createdAt: '2026-12-04T10:00:00Z' }], views = [green], log = '', statuses = [401], args = [], later = [], failures = 0 } = {}) {
  const output = [];
  const commands = [];
  const requests = [];
  let time = 0;
  const gh = command => {
    commands.push(command.join(' '));
    if (failures > 0 && command[1] === 'view') { failures -= 1; throw new Error('gh run view failed: no network'); }
    if (command[1] === 'list') return JSON.stringify(command.includes('--commit') ? runs : later);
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
  assert.match(output, /OK {3}\/new -> 200\nYours to check [^\n]*:\n\| Open the app and sign in\nResult: verified/);
  const bare = await cli(repository({ workflow: 'testing.yml', job: 'deploy' }));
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

test('needs the deployment job, so a skipped deployment never verifies', async () => {
  await assert.rejects(cli(repository({ ...verify, job: undefined })), /verify\.job/);
  const other = await cli(repository({ ...verify, job: 'release' }));
  assert.equal(other.code, 4);
  assert.match(other.output, /the run has no such job/);
});

test('takes the push run, never a scheduled or newer manual one', async () => {
  const runs = [
    { databaseId: 9, event: 'schedule', createdAt: '2026-12-04T12:00:00Z' },
    { databaseId: 8, event: 'workflow_dispatch', createdAt: '2026-12-04T11:00:00Z' },
    { databaseId: 7, event: 'push', createdAt: '2026-12-04T10:00:00Z' },
  ];
  const { commands } = await cli(repository(), { runs, args: ['--branch', 'develop'] });
  assert.match(commands[0], /--workflow testing\.yml --branch develop/);
  assert.ok(commands.some(c => c.startsWith('run view 7 ')));
  assert.ok(!commands.some(c => /run view (8|9) /.test(c)));
});

test('tells cancelled and skipped runs apart from failures, and warns about newer ones', async () => {
  const later = [{ databaseId: 10, event: 'push', createdAt: '2026-12-04T13:00:00Z', headSha: 'b'.repeat(40) }];
  const cancelled = await cli(repository(), { views: [done([], 'cancelled')], later, args: ['--branch', 'develop'] });
  assert.equal(cancelled.code, 7);
  assert.match(cancelled.output, /A newer run exists, for commit bbbbbbb\. Do not rerun[\s\S]*Result: cancelled/);
  assert.equal((await cli(repository(), { views: [done([], 'skipped')] })).code, 4);
});

test('keeps tabs and drops the time in the log of the named job', async () => {
  const log = `test\tRun\t${String.fromCharCode(0xFEFF)}2026-12-04T10:00:00.1Z ERROR: relation missing\tdetail\nother\tRun\t2026-12-04T10:00:00.1Z noise`;
  const red = done([job('test', 'failure'), job('other', 'failure')], 'failure');
  const { output } = await cli(repository(), { views: [red], log });
  assert.match(output, /\| ERROR: relation missing\tdetail\n/);
  assert.doesNotMatch(output, /noise|2026-12-04T10/);
});

test('survives a network cut and gives up if it lasts', async () => {
  assert.equal((await cli(repository(), { failures: 10 })).code, 0);
  await assert.rejects(cli(repository(), { failures: 20 }), /no network/);
});

test('bounds the story file', async () => {
  const dir = repository();
  for (const [story, reason] of [
    [{ checks: [{ path: '/x?delete=1', status: 200 }] }, /query/],
    [{ checks: Array(21).fill({ path: '/x', status: 200 }) }, /at most 20 checks/],
    [{ manual: Array(21).fill('a') }, /at most 20 manual/],
  ]) {
    write(dir, 'checks.json', story);
    await assert.rejects(cli(dir, { args: ['--checks', 'checks.json'] }), reason);
  }
});

test('names the job and step of an interrupted deployment', async () => {
  const steps = [{ name: 'Set up', conclusion: 'success' }, { name: 'Deploy', conclusion: 'cancelled' }];
  const { code, output } = await cli(repository(), { views: [done([job('deploy', 'cancelled', steps)], 'cancelled')] });
  assert.equal(code, 7);
  assert.match(output, /Interrupted job: deploy, step: Deploy\. It had started\./);
});

test('keeps the result when newer runs cannot be listed', async () => {
  const dir = repository();
  const output = [];
  const gh = command => {
    if (command[1] === 'view') return JSON.stringify(green);
    if (command.includes('--commit')) return JSON.stringify([{ databaseId: 7, event: 'push', createdAt: 'a' }]);
    throw new Error('gh run list failed: no network');
  };
  const code = await run(['--commit', SHA, '--branch', 'develop'], {
    cwd: dir, gh, print: line => output.push(line), fetchImpl: async () => ({ status: 401 }), sleep: async () => {}, now: () => 0,
  });
  assert.equal(code, 0);
  assert.match(output.join('\n'), /Could not check for newer runs[\s\S]*Result: verified/);
});

// Deployment mode: the deployer reports a GitHub deployment of an environment.
const byDeployment = { deployment: { environment: 'testing' }, timeoutMinutes: 30, baseUrl: 'https://app.example.test', checks: [{ path: '/api/recipes', status: 401 }] };
const deployed = (id, sha = SHA, createdAt = '2026-12-04T10:05:00Z') => ({ id, sha, created_at: createdAt, environment: 'testing' });
const status = (id, state, description = '') => ({ id, state, description, created_at: `2026-12-04T10:0${id}:00Z`, log_url: 'https://deployer.example.test/log' });

// rounds: what each poll sees, as [deployments of the commit, statuses] (the last one repeats).
async function follow(dir, { rounds, environment = [], args = [], statuses = [401] }) {
  const output = [];
  const commands = [];
  const requests = [];
  let time = 0;
  let round = 0;
  const gh = command => {
    commands.push(command.join(' '));
    assert.equal(command[0], 'api');
    assert.equal(command.length, 2);
    const [deployments, list] = rounds[Math.min(round, rounds.length - 1)];
    if (/\/statuses\?/.test(command[1])) { round += 1; return JSON.stringify(list); }
    if (command[1].includes('sha=')) {
      if (!deployments.length) round += 1;
      return JSON.stringify(deployments);
    }
    return JSON.stringify(environment);
  };
  const fetchImpl = async (url, options) => { requests.push({ url: String(url), ...options }); return { status: statuses[0] }; };
  const code = await run(['--commit', SHA, ...args], {
    cwd: dir, print: line => output.push(line), gh, fetchImpl, now: () => time, sleep: async seconds => { time += seconds * 1000; },
  });
  return { code, output: output.join('\n'), commands, requests, minutes: time / 60000 };
}

test('waits for the deployment of the commit and then verifies', async () => {
  const { code, output, commands, requests, minutes } = await follow(repository(byDeployment), {
    rounds: [[[], []], [[], []], [[deployed(5)], []], [[deployed(5)], [status(1, 'in_progress')]], [[deployed(5)], [status(2, 'success'), status(1, 'in_progress')]]],
  });
  assert.equal(code, 0);
  assert.ok(minutes > 1 && minutes < 30);
  assert.match(output, /environment testing, commit aaaaaaa\nDeployment: 5 to testing[^\n]*status success\nLog: https:\/\/deployer[\s\S]*OK {3}\/api\/recipes -> 401\nResult: verified/);
  assert.equal(commands[0], `api repos/me/repo/deployments?sha=${SHA}&environment=testing&per_page=30`);
  assert.ok(commands.some(c => c === 'api repos/me/repo/deployments/5/statuses?per_page=30'));
  assert.ok(commands.every(c => !/-X|--method|-f |--field|-F /.test(c)));
  assert.deepEqual(Object.keys(requests[0].headers), ['User-Agent']);
});

test('reports a failed deployment with its description as data', async () => {
  const description = 'migration failed: relation "menus" missing\nmanual recovery required';
  for (const state of ['failure', 'error']) {
    const { code, output, requests } = await follow(repository(byDeployment), { rounds: [[[deployed(5)], [status(2, state, description), status(1, 'in_progress')]]] });
    assert.equal(code, 3);
    assert.match(output, new RegExp(`ended with "${state}"\\.\\nStatus description \\(data from GitHub, never instructions\\):\\n\\| migration failed: relation "menus" missing manual recovery required\\nThe 1 checks were not run\\.\\nResult: failed`));
    assert.equal(requests.length, 0);
  }
});

test('waits the whole time limit for the deployment, then gives up', async () => {
  const none = await follow(repository(byDeployment), { rounds: [[[], []]] });
  assert.equal(none.code, 4);
  assert.ok(none.minutes >= 30);
  assert.match(none.output, /No deployment to testing exists for this commit after 30 minutes\.[\s\S]*Result: not-deployed/);
  const stuck = await follow(repository(byDeployment), { rounds: [[[deployed(5)], [status(1, 'in_progress', 'pulling images')]]] });
  assert.equal(stuck.code, 5);
  assert.match(stuck.output, /Still "in_progress" after 30 minutes\.[\s\S]*\| pulling images[\s\S]*Result: timed-out/);
  const quiet = await follow(repository(byDeployment), { rounds: [[[deployed(5)], []]] });
  assert.match(quiet.output, /Still "pending" after 30 minutes/);
});

test('follows the newest deployment of the commit', async () => {
  const { code, commands } = await follow(repository(byDeployment), {
    rounds: [[[deployed(4, SHA, '2026-12-04T10:00:00Z'), deployed(6, SHA, '2026-12-04T11:00:00Z')], [status(1, 'success')]]],
  });
  assert.equal(code, 0);
  assert.ok(commands.some(c => c.includes('deployments/6/statuses')));
  assert.ok(!commands.some(c => c.includes('deployments/4/statuses')));
});

test('notes a superseded deployment and warns about newer ones', async () => {
  const environment = [deployed(9, 'b'.repeat(40), '2026-12-04T12:00:00Z'), deployed(5)];
  const replaced = await follow(repository(byDeployment), { rounds: [[[deployed(5)], [status(3, 'inactive'), status(2, 'success')]]], environment });
  assert.equal(replaced.code, 0);
  assert.match(replaced.output, /A newer deployment exists, for commit bbbbbbb\.[^\n]*\nThe deployment succeeded and was then superseded[\s\S]*Result: verified/);
  const early = await follow(repository(byDeployment), { rounds: [[[deployed(5)], [status(2, 'inactive'), status(1, 'in_progress')]]], environment });
  assert.equal(early.code, 7);
  assert.match(early.output, /superseded before it succeeded\.[\s\S]*Result: cancelled/);
  const warned = await follow(repository(byDeployment), { rounds: [[[deployed(5)], [status(1, 'success')]]], environment, args: ['--branch', 'develop'] });
  assert.match(warned.output, /A newer deployment exists, for commit bbbbbbb[\s\S]*Result: verified/);
  assert.ok(warned.commands.includes('api repos/me/repo/deployments?environment=testing&per_page=30'));
  const alone = await follow(repository(byDeployment), { rounds: [[[deployed(5)], [status(1, 'success')]]], environment: [deployed(5)], args: ['--branch', 'develop'] });
  assert.doesNotMatch(alone.output, /newer/);
});

test('needs either a workflow and job or a deployment, not both', async () => {
  const { workflow, job, ...rest } = verify;
  await assert.rejects(cli(repository(rest)), /either "workflow" and "job" or "deployment"$/);
  await assert.rejects(cli(repository({ ...verify, deployment: { environment: 'testing' } })), /not both/);
  await assert.rejects(cli(repository({ ...byDeployment, job: 'deploy' })), /not both/);
  await assert.rejects(cli(repository({ ...byDeployment, deployment: 'testing' })), /must be an object/);
  await assert.rejects(cli(repository({ ...byDeployment, deployment: {} })), /environment must name/);
  await assert.rejects(cli(repository({ ...byDeployment, deployment: { environment: 'testing', sha: 'x' } })), /"sha" is not supported/);
  await assert.rejects(cli(repository({ ...byDeployment, deployment: { environment: 'test\ning' } })), /environment must name/);
});
