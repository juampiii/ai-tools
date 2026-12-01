---
name: verify-release
description: Verify that a merged story actually works where it is deployed. Before the merge it walks the operational requirements of the story (settings, installed files, migrations) and tells the user what to do first; after the merge it follows the deployment that the merge triggers, checks the application with read-only requests, and, if the deployment fails, explains the blocked state and the exact recovery steps for the administrator. Use when the user says the pull requests of a story are about to be merged or were merged, asks whether the deployment worked, or when implement-feature reaches its wrap-up phase. The user may write in Spanish.
---

# Verify a release

Close the gap between "the pull request is merged" and "the application works where it
runs". The deployment is often the part of a story that fails, and it fails for reasons
that are in neither the code nor the tests: a setting missing on the server, a copy of a
deployment file that was installed by hand, a lock left by a failed run.

You read, check and explain. You never change the server yourself and you never merge.

## Language

Talk to the user in the language they write in. Write reports and documents in the
language of the story document. Commands are shown as they must be typed.

## Inputs

- The story folder (default `docs/stories/<identifier>/`): `implementation/state.json`
  and `implementation/operations.md`. If `operations.md` does not exist, build the list
  from the diff of the merged pull requests and the repository's deployment guide, and
  tell the user that it was reconstructed.
- The deployment guide of the repository, linked from `operations.md`.

## Mode 1. Before the merge

Use it when the final pull request (story branch into the base branch) is open. Goal: the user merges with the target ready.

1. Read the requirements of `operations.md` marked "Before merge". For each one, say
   what it is, where it applies, who does it and how it is checked.
2. Check what you can without touching the target: that the repository files match
   what the requirement says (for example that the Compose file passes the new
   variables), and that the pull request description lists the same items. Ask the user
   to confirm what only they can see (a file on a server, a secret in a store).
3. Pay special attention to files that an administrator installs by hand on the target:
   a merge deploys the images, not those files. List each one with the command or
   procedure from the guide, and ask the user to confirm it was reinstalled from the
   version of the branch that will be merged.
4. Give a short list: done, to do before merging, unknown. Do not say it is safe to
   merge while an item is unknown.

## Mode 2. After the merge

1. **Find the deployment.** List the CI runs of the base branch for the merge commit
   (`gh run list --branch <base> --commit <sha>` for GitHub; the pipeline run for Azure
   DevOps). If there is none, say so: the repository may not deploy on merge.
2. **Wait without polling.** Watch the run in the background and continue when it ends.
   Do not sleep in a loop.
3. **If it succeeded**, run the checks of `operations.md` ("How to check") that need no
   credentials: health endpoints, and the expected status of a protected endpoint
   without a token. Use plain read-only `GET` requests. Report the exact status codes
   you saw. Never send credentials, tokens or user data.
4. **If it failed**, read only the failing step of the log and classify it:
   - *Blocked by a previous failure* (a message such as "manual recovery required"):
     find the guide's recovery section and the marker that blocks new deployments.
   - *The application did not start or pass verification*: usual causes are missing
     settings, an outdated installed file, a migration error. Compare the log with the
     requirements list.
   - *Build or test failure*: this is not a deployment problem; report it.
5. **Explain the state first.** Say what was applied (for example "the migration ran"),
   what was not, what blocks the next run, and what would be lost by each option. Quote
   the log lines that prove it.
6. **Give the administrator steps** as copy-ready commands in their own code blocks,
   one per block, with the place where each must run (laptop or server) and an
   expected result. Read the guide before you write them; do not invent paths.
   Prefer a single command over a list of steps.
7. **Retry only when asked and only after the blocker is gone.** Ask the user to show
   the listing or the check that proves it. Then re-run the failed run
   (`gh run rerun <id> --failed`) and go back to step 2. If the same failure appears
   twice, stop and ask what changed; do not loop.

## Record the result

Write the outcome in `implementation/state.json` under `wrap_up.verify_release`: status
(`verified`, `failed`, `not-deployed`), deployed commit, the checks with the observed
status codes, the number of attempts, and anything that needed manual recovery with the
cause. `document-feature` uses it as evidence.

## Rules

- Never merge, never push, never edit the server, never use the user's personal keys or
  credentials to reach it. Privileged commands are given to the user to run.
- Only read-only requests against deployed environments.
- Never print secret values. Name the secret and its purpose.
- Never claim success without having seen the response codes yourself.
- Remove a failure marker yourself only if the user explicitly asks and you can prove
  it is safe; by default the administrator removes it.
- If the repository has no deployment or no checks, say so instead of inventing them.
