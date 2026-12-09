---
name: clean-feature
description: Remove the temporary resources that the run of a story created and nothing else. Reads the inventory in state.json (containers, volumes, images, worktrees, branches, processes, generated env files, installed software), checks that each one still exists and is safe to remove, asks only about what is marked as needing consent, removes the rest, and reports what was removed and what was kept. Use after a story is merged, when implement-feature reaches its wrap-up phase, or when the user asks to clean up what a story left behind. The user may write in Spanish.
---

# Clean up after a story

A run leaves things behind: containers and databases for local testing, dev servers,
worktrees, branches, generated environment files, tools installed to run the checks. This
skill removes exactly what the run created, in a safe order, and tells the user what it
did.

The rule that matters: **remove only what the inventory lists.** Never guess, never
sweep.

## Language

Talk to the user in the language they write in.

## Inputs

- `implementation/state.json` of the story: the `created` inventory, `permissions.cleanup`
  and the repositories, branches and pull requests.

If there is no inventory, tell the user. You may list candidates you can see (containers
or folders with the story's names), but do not remove any of them without the user naming
them one by one.

## 1. Check reality

For each item of the inventory, find out what is true now:

- Does it still exist? If not, mark it `removed`.
- Is it the thing the run created? Match by the recorded name, id or location, not by a
  pattern.
- Is anything depending on it? A worktree with uncommitted changes, a branch whose
  pull request is not merged, a volume with data, a process the user is using.
- Is it the worktree or branch where the closing documents wait for their pull request?
  Keep it: it is removed after the push.
- Is it marked `kept` because the user wanted to try the result? Ask before removing it,
  unless they already said it can go.

## 2. Show the plan and ask once

Show a table: item, what it is, what removing it loses, and the action. Group the items:

- **Remove now** (`auto`): local resources created by the run that nothing depends on,
  and every branch (local and remote) whose pull request is merged into its target, the
  story branch included once the final pull request is merged into `develop`.
- **Ask first** (`ask`): remote branches whose pull request is not merged, installed
  software, anything `kept`, volumes with data, worktrees with uncommitted changes.

Ask for one confirmation per group, with a recommendation. If `permissions.cleanup` is
`ask`, put everything in the second group. Let the user exclude any row. Installed
software that the user may want for the next story (a Node or SDK install) defaults to
keep.

## 3. Remove in a safe order

1. Stop background processes the run started.
2. Containers, then networks, then volumes, then images.
3. Worktrees, then local branches.
4. Remote branches, when their pull request is merged (check its state, do not assume
   it), or when the user confirmed. This includes the story branch and the refine, plan
   and role branches. If the repository already deleted a branch on merge, mark it
   `removed`. Delete the local copy as well, and prune the stale remote reference.
5. Generated environment files and temporary folders.
6. Installed software, only with confirmation.

Use the exact names from the inventory. Never use wildcards or prune commands. Never use
force flags unless the user confirmed that item after seeing what it loses. Never touch
the user's own containers, volumes, branches or settings, even when they look similar.

If a step fails, record the error, keep going with the independent items, and report it.

## 4. Record and report

Update each item in `state.json`: `removed`, `kept` (with the reason) or `failed` (with
the error), and write `wrap_up.clean` with the date. Report in a few lines: what was
removed, what was kept and why, anything that failed and how to finish it by hand, and
the state of the repository (current branch, uncommitted changes you did not touch).

## Rules

- Only items of the inventory. Items you notice but are not listed are reported, never
  removed.
- Never delete data, volumes, branches or installed software without showing what is
  lost and getting the confirmation of the group.
- Never merge, never push to the base branch.
- Never remove a worktree or branch with work that is not in a pushed branch or a merged
  pull request unless the user confirms it by name.
- Do not edit the plan or the documents of the story.
