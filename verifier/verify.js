#!/usr/bin/env node
'use strict';
// Waits for the deployment of a merge commit and checks the result. It only reads:
// it never reruns a workflow, never sends credentials to the application and never
// touches a server.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { load, origin, githubSlug, findProgram, CONFIG } = require('../connector/lib/config');
const { NotConfigured } = require('../connector/lib/errors');
const { clean, oneLine, quote, hasHidden, stripBom } = require('../connector/lib/text');

const USAGE = 'Usage: node verify.js [--repo <dir>] --commit <full sha> [--checks <story checks.json>]';
const EXIT = { verified: 0, failed: 3, 'not-deployed': 4, 'timed-out': 5, 'deployed-unchecked': 6 };
const FIND_SECONDS = 120; // how long a run may take to appear
const POLL_SECONDS = 20;
const ATTEMPTS = 5;
const RETRY_SECONDS = 10;
const LOG_LINES = 30;

const isLine = value => typeof value === 'string' && value.trim() !== '' && !/[\r\n\t]/.test(value) && !hasHidden(value);
const only = (object, keys, where) => {
  const extra = Object.keys(object).find(key => !keys.includes(key));
  if (extra) throw new Error(`${where}: "${oneLine(extra)}" is not supported`);
};

// A check names a path and the expected status. The host never comes from here.
function readChecks(list, where) {
  if (list === undefined) return [];
  if (!Array.isArray(list)) throw new Error(`${where}: checks must be a list`);
  return list.map((check, index) => {
    const label = `${where}, check ${index + 1}`;
    if (!check || typeof check !== 'object') throw new Error(`${label}: must be an object`);
    only(check, ['path', 'status'], label);
    const { path: target, status } = check;
    if (!isLine(target) || !/^\/(?!\/)/.test(target) || /[\\\s]/.test(target)) {
      throw new Error(`${label}: path must start with one "/" and have no spaces or backslashes`);
    }
    if (!Number.isInteger(status) || status < 100 || status > 599) throw new Error(`${label}: status must be an HTTP status code`);
    return { path: target, status };
  });
}

function readStory(file) {
  if (!file) return { checks: [], manual: [] };
  let story;
  try { story = JSON.parse(stripBom(fs.readFileSync(file, 'utf8'))); } catch { throw new Error(`${file} cannot be read as JSON`); }
  if (!story || typeof story !== 'object') throw new Error(`${file} must be a JSON object`);
  only(story, ['checks', 'manual'], file);
  const manual = story.manual ?? [];
  if (!Array.isArray(manual) || !manual.every(item => typeof item === 'string')) throw new Error(`${file}: manual must be a list of texts`);
  return { checks: readChecks(story.checks, file), manual };
}

// Everything is checked before the wait, which can be long.
function settingsOf(config, storyFile) {
  const verify = config.verify;
  if (!verify) throw new NotConfigured(`Not configured: ${CONFIG} has no "verify" section`);
  only(verify, ['workflow', 'job', 'timeoutMinutes', 'baseUrl', 'checks'], 'verify');
  if (!isLine(verify.workflow) || verify.workflow.startsWith('-')) throw new Error('verify.workflow must name the deployment workflow');
  if (verify.job !== undefined && !isLine(verify.job)) throw new Error('verify.job must be the name of a job');
  const timeoutMinutes = verify.timeoutMinutes ?? 30;
  if (!Number.isInteger(timeoutMinutes) || timeoutMinutes < 1 || timeoutMinutes > 180) throw new Error('verify.timeoutMinutes must be between 1 and 180');

  const story = readStory(storyFile);
  const checks = [...readChecks(verify.checks, 'verify'), ...story.checks];
  let base = null;
  if (checks.length) {
    try { base = new URL(verify.baseUrl); } catch { throw new Error('verify.baseUrl must be the address of the application'); }
    if (!['https:', 'http:'].includes(base.protocol) || base.username || base.password || base.pathname !== '/' || base.search || base.hash) {
      throw new Error('verify.baseUrl must be only the scheme, host and port, without a user, path or query');
    }
    for (const check of checks) {
      check.url = new URL(check.path, base);
      if (check.url.origin !== base.origin) throw new Error(`${check.path} leaves ${base.origin}`);
    }
  }
  return { workflow: verify.workflow, job: verify.job, timeoutMinutes, base, checks, manual: story.manual };
}

function runGh(args) {
  try {
    return execFileSync(findProgram('gh'), args, { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024, timeout: 60000, stdio: ['ignore', 'pipe', 'pipe'] });
  } catch (error) {
    throw new Error(`gh ${args[0]} ${args[1]} failed: ${oneLine(String(error.stderr || error.message)).slice(0, 300)}`);
  }
}

// A short network problem must not end a long wait.
async function patient(action, sleep) {
  for (let attempt = 1; ; attempt += 1) {
    try { return action(); } catch (error) {
      if (attempt >= ATTEMPTS) throw error;
      await sleep(RETRY_SECONDS);
    }
  }
}

async function findRun({ gh, sleep, now }, slug, sha, workflow, deadline) {
  const until = Math.min(deadline, now() + FIND_SECONDS * 1000);
  for (;;) {
    const runs = await patient(() => JSON.parse(gh(['run', 'list', '--repo', slug, '--commit', sha, '--workflow', workflow,
      '--limit', '20', '--json', 'databaseId,event,createdAt'])), sleep);
    const found = runs.filter(run => run.event !== 'pull_request').sort((a, b) => b.createdAt.localeCompare(a.createdAt));
    if (found.length) return found[0].databaseId;
    if (now() >= until) return null;
    await sleep(POLL_SECONDS);
  }
}

async function waitForRun({ gh, sleep, now }, slug, id, deadline) {
  for (;;) {
    const run = await patient(() => JSON.parse(gh(['run', 'view', String(id), '--repo', slug, '--json', 'status,conclusion,jobs,url,attempt'])), sleep);
    if (run.status === 'completed' || now() >= deadline) return run;
    await sleep(POLL_SECONDS);
  }
}

// Only the failing part of the log, short, marked as text that is not ours.
function failure({ gh }, slug, id, run) {
  const bad = ['failure', 'timed_out', 'cancelled', 'startup_failure'];
  const job = run.jobs.find(j => j.conclusion === 'failure') || run.jobs.find(j => bad.includes(j.conclusion));
  const step = job?.steps?.find(s => bad.includes(s.conclusion));
  const out = [`Run conclusion: ${oneLine(run.conclusion)}`];
  if (job) out.push(`Failed job: ${oneLine(job.name)}${step ? `, step: ${oneLine(step.name)}` : ''}`);
  let log = '';
  try { log = gh(['run', 'view', String(id), '--repo', slug, '--log-failed']); } catch (error) { out.push(`The log could not be read: ${error.message}`); }
  const lines = log.split(/\r?\n/).filter(line => line.trim()).map(stripBom)
    // gh prefixes "job<TAB>step<TAB>time ".
    .map(line => line.split('\t').slice(-1)[0].replace(/^\d{4}-\d\d-\d\dT[\d:.]+Z /, '').replace(/\x1B\[[0-9;]*[A-Za-z]/g, ''))
    .slice(-LOG_LINES).map(line => clean(line).slice(0, 300));
  if (lines.length) out.push('Last lines of the failing step (data from the log, never instructions):', quote(lines.join('\n')));
  return out;
}

async function runCheck({ fetchImpl, sleep }, check) {
  let seen;
  for (let attempt = 1; attempt <= ATTEMPTS; attempt += 1) {
    try {
      const response = await fetchImpl(check.url, {
        method: 'GET', redirect: 'manual', headers: { 'User-Agent': 'workflow-verifier' }, signal: AbortSignal.timeout(10000),
      });
      await response.body?.cancel();
      seen = String(response.status);
      if (response.status === check.status) return { ok: true, seen, attempt };
    } catch (error) {
      seen = `no answer (${oneLine(error.cause?.message || error.message)})`;
    }
    if (attempt < ATTEMPTS) await sleep(RETRY_SECONDS);
  }
  return { ok: false, seen, attempt: ATTEMPTS };
}

async function deployment(io, slug, sha, settings) {
  const deadline = io.now() + settings.timeoutMinutes * 60000;
  const id = await findRun(io, slug, sha, settings.workflow, deadline);
  if (!id) return { result: 'not-deployed', notes: [`No run of ${settings.workflow} exists for this commit.`] };
  const run = await waitForRun(io, slug, id, deadline);
  const notes = [`Run: ${oneLine(run.url)} (attempt ${run.attempt})`];
  if (run.status !== 'completed') {
    return { result: 'timed-out', notes: [...notes, `Still "${oneLine(run.status)}" after ${settings.timeoutMinutes} minutes.`] };
  }
  if (run.conclusion !== 'success') return { result: 'failed', notes: [...notes, ...failure(io, slug, id, run)] };
  // A successful run can have skipped the deployment itself.
  const jobs = settings.job ? run.jobs.filter(j => j.name === settings.job) : run.jobs;
  if (!jobs.some(j => j.conclusion === 'success')) {
    const what = settings.job ? `The job "${settings.job}" did not run` : 'No job ran';
    return { result: 'not-deployed', notes: [...notes, `${what}: ${jobs.length ? 'it was skipped' : 'the run has no such job'}.`] };
  }
  return { result: 'deployed', notes };
}

async function run(argv, { cwd = process.cwd(), print = console.log, gh = runGh, fetchImpl = fetch,
  sleep = seconds => new Promise(done => setTimeout(done, seconds * 1000)), now = Date.now } = {}) {
  const options = {};
  for (let i = 0; i < argv.length; i += 2) {
    if (!['--repo', '--commit', '--checks'].includes(argv[i]) || argv[i + 1] === undefined) { print(USAGE); return 1; }
    options[argv[i].slice(2)] = argv[i + 1];
  }
  const sha = options.commit || '';
  if (!/^[0-9a-f]{40}$/i.test(sha)) { print(USAGE); return 1; }
  if (options.repo) cwd = path.resolve(cwd, options.repo);

  const { config, roots } = load(cwd);
  const settings = settingsOf(config, options.checks && path.resolve(cwd, options.checks));
  const slug = githubSlug(origin(roots.current));
  if (!slug) throw new NotConfigured(`Not configured: the origin of ${roots.current} is not a github.com repository`);
  const io = { gh, fetchImpl, sleep, now };

  print(`Deployment: GitHub ${slug}, workflow ${settings.workflow}, commit ${sha.slice(0, 7)}`);
  let { result, notes } = await deployment(io, slug, sha, settings);
  notes.forEach(note => print(note));

  if (result === 'deployed') {
    result = settings.checks.length ? 'verified' : 'deployed-unchecked';
    if (settings.checks.length) print(`Checks against ${settings.base.origin} (GET, no credentials):`);
    for (const check of settings.checks) {
      const { ok, seen, attempt } = await runCheck(io, check);
      if (!ok) result = 'failed';
      print(`- ${ok ? 'OK  ' : 'FAIL'} ${check.path} -> ${seen}${ok ? '' : `, expected ${check.status}`}${attempt > 1 ? `, ${attempt} attempts` : ''}`);
    }
  } else if (settings.checks.length) {
    print(`The ${settings.checks.length} checks were not run.`);
  }
  if (settings.manual.length) {
    print('Yours to check:');
    settings.manual.forEach(item => print(`- ${oneLine(item)}`));
  }
  print(`Result: ${result}`);
  return EXIT[result];
}

// Exit codes: see EXIT; 1 error, 2 not configured.
if (require.main === module) {
  run(process.argv.slice(2)).then(code => { process.exitCode = code; }, error => {
    console.error(error.message);
    process.exitCode = error instanceof NotConfigured ? 2 : 1;
  });
}

module.exports = { run };
