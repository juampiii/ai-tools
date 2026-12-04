'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const CONFIG = '.workflow/project.json';
const NAME = /^[A-Za-z0-9][A-Za-z0-9 ._-]*$/;
const REQUIRED = { 'azure-devops': ['organization', 'project'], github: ['owner', 'repository'] };
const SECTIONS = { tracker: ['azure-devops', 'github'], wiki: ['azure-devops'], code: ['github'] };

class NotConfigured extends Error {}

const git = (cwd, ...args) => execFileSync('git', ['-C', cwd, ...args], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();

// The main checkout, even when the command runs in a worktree.
function locate(cwd) {
  let common, current;
  try {
    common = git(cwd, 'rev-parse', '--path-format=absolute', '--git-common-dir');
    current = git(cwd, 'rev-parse', '--show-toplevel');
  } catch {
    throw new Error(`${cwd} is not a git repository`);
  }
  return { main: path.dirname(path.resolve(common)), current: path.resolve(current) };
}

function isTracked(root, file) {
  try { git(root, 'ls-files', '--error-unmatch', file); return true; } catch { return false; }
}

function load(cwd) {
  const roots = locate(cwd);
  const file = path.join(roots.main, CONFIG);
  if (isTracked(roots.main, CONFIG)) throw new Error(`Refused: ${CONFIG} is tracked by git. Remove it from the repository and add it to .gitignore.`);
  if (!fs.existsSync(file)) throw new NotConfigured(`Not configured: ${file} does not exist. Copy .workflow/project.example.json to it.`);
  let config;
  try { config = JSON.parse(fs.readFileSync(file, 'utf8').replace(/^﻿/, '')); } catch (error) { throw new Error(`${CONFIG} is not valid JSON: ${error.message}`); }
  for (const [section, types] of Object.entries(SECTIONS)) {
    const settings = config[section];
    if (!settings) continue;
    if (!types.includes(settings.type)) throw new Error(`${section}.type must be one of: ${types.join(', ')}`);
    for (const key of REQUIRED[settings.type]) {
      if (!NAME.test(settings[key] || '') || settings[key].includes('..')) throw new Error(`${section}.${key} is missing or has characters that are not allowed`);
    }
    if (!/^[A-Z][A-Z0-9_]*$/.test(settings.tokenEnv || '')) throw new Error(`${section}.tokenEnv must be the name of an environment variable, not a token`);
    if (settings.wiki && !NAME.test(settings.wiki)) throw new Error(`${section}.wiki has characters that are not allowed`);
  }
  return { config, roots };
}

module.exports = { load, locate, NotConfigured, CONFIG };
