'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { NotConfigured } = require('./errors');
const { stripBom } = require('./text');

const CONFIG = '.workflow/project.json';
const LEDGER = '.workflow/published.json';
const NAME = /^[\p{L}\p{N}][\p{L}\p{N} ._()-]*$/u;
const REQUIRED = { 'azure-devops': ['organization', 'project'], github: ['owner', 'repository'] };

// A program from PATH only, never one planted in the current folder.
function findProgram(program) {
  const name = process.platform === 'win32' ? `${program}.exe` : program;
  const found = (process.env.PATH || '').split(path.delimiter).filter(dir => path.isAbsolute(dir))
    .map(dir => path.join(dir, name)).find(file => fs.existsSync(file));
  if (!found) throw new Error(`${program} was not found in PATH`);
  return found;
}
const git = (cwd, ...args) => execFileSync(findProgram('git'), ['-C', cwd, ...args], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024, stdio: ['ignore', 'pipe', 'ignore'] }).trim();

// The main checkout, even when the command runs in a worktree.
function locate(cwd) {
  let common, current;
  try {
    common = path.resolve(git(cwd, 'rev-parse', '--path-format=absolute', '--git-common-dir'));
    current = path.resolve(git(cwd, 'rev-parse', '--show-toplevel'));
  } catch {
    throw new Error(`${cwd} is not a git repository`);
  }
  return { main: path.basename(common) === '.git' ? path.dirname(common) : current, current };
}

const identity = file => {
  try { const { dev, ino } = fs.statSync(file, { bigint: true }); return `${dev}:${ino}`; } catch { return null; }
};

// Private files must not come from the repository: not tracked under any spelling
// (letter case, Windows short names), and not reached through a link.
function refuseUnsafe(root) {
  const tracked = git(root, 'ls-files', '--', ':(icase).workflow').split('\n').filter(Boolean).map(f => f.toLowerCase());
  for (const entry of tracked) {
    if (entry === '.workflow' || entry === CONFIG || entry === LEDGER) {
      throw new Error(`Refused: ${entry} is tracked by git. Remove it from the repository and add it to .gitignore.`);
    }
  }
  for (const name of ['.workflow', CONFIG, LEDGER]) {
    let stat;
    try { stat = fs.lstatSync(path.join(root, name)); } catch { continue; }
    if (stat.isSymbolicLink()) throw new Error(`Refused: ${name} is a link`);
  }
  const own = new Set([CONFIG, LEDGER].map(name => identity(path.join(root, name))).filter(Boolean));
  if (!own.size) return;
  for (const file of git(root, 'ls-files', '-z').split('\0').filter(Boolean)) {
    if (own.has(identity(path.join(root, file)))) {
      throw new Error(`Refused: ${file} is tracked by git and is a private settings file. Remove it from the repository.`);
    }
  }
}

function load(cwd) {
  const roots = locate(cwd);
  const file = path.join(roots.main, CONFIG);
  refuseUnsafe(roots.main);
  if (!fs.existsSync(file)) throw new NotConfigured(`Not configured: ${file} does not exist. Copy .workflow/project.example.json to it.`);
  let config;
  // The parser message can quote the file, so it is not repeated.
  try { config = JSON.parse(stripBom(fs.readFileSync(file, 'utf8'))); } catch { throw new Error(`${CONFIG} is not valid JSON`); }
  if (!config || typeof config !== 'object') throw new Error(`${CONFIG} must be a JSON object`);
  return { config, roots };
}

// Checked when a section is used, so one unsupported section does not block the others.
function section(config, name, types) {
  const settings = config[name];
  if (!settings) throw new NotConfigured(`Not configured: ${CONFIG} has no "${name}" section`);
  if (!types.includes(settings.type)) throw new NotConfigured(`${name}.type "${settings.type}" is not supported; use: ${types.join(', ')}`);
  for (const key of REQUIRED[settings.type]) {
    if (!NAME.test(settings[key] || '') || settings[key].includes('..')) throw new Error(`${name}.${key} is missing or has characters that are not allowed`);
  }
  if (!/^[A-Z][A-Z0-9_]*$/.test(settings.tokenEnv || '')) throw new Error(`${name}.tokenEnv must be the name of an environment variable, not a token`);
  if (settings.wiki && !NAME.test(settings.wiki)) throw new Error(`${name}.wiki has characters that are not allowed`);
  return settings;
}

// "owner/repository" of a github.com remote, or null.
const githubSlug = url => {
  const found = /^(?:https:\/\/(?:[^@/]+@)?github\.com\/|git@github\.com:|ssh:\/\/git@github\.com\/)([^/]+)\/([^/]+?)(?:\.git)?\/?$/i.exec(url);
  return found ? `${found[1]}/${found[2]}` : null;
};
const origin = root => { try { return git(root, 'remote', 'get-url', 'origin'); } catch { return ''; } };
const isIgnored = (root, file) => { try { git(root, 'check-ignore', '-q', file); return true; } catch { return false; } };

module.exports = { load, section, locate, origin, githubSlug, isIgnored, findProgram, CONFIG, LEDGER };
