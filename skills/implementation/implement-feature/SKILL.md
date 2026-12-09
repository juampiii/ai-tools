---
name: implement-feature
description: Implement an agreed user story across one or more repositories (backend, frontend, IaC) with subagents. Splits the plan into substeps, runs each substep through an implementer and an independent reviewer, escalates only the decisions that cannot be made safely, delivers pull requests from the role branches into the story branch and then one final pull request per repository for the user to review, and then wraps up the story after the merge (verify the release, document, clean up). Needs an agreed plan (see plan-feature). Use when the user asks to implement, build or deliver a story or feature from its plan, or says the pull requests of a story were merged. The user may write in Spanish.
---

# Implement a feature from an agreed plan

Turn an agreed plan into reviewed pull requests with as little interruption as
possible. The user takes part at the start (intake) and when a decision cannot be
made safely. At the end, the user reviews and merges the pull requests, and the
wrap-up phase closes the story.

You are the orchestrator. You coordinate, decide, and talk to the user. You do not
write production code yourself. Subagents write code and review it.

## Language

Talk to the user in the language they write in. Write code, commits and PR text in
English. Write story files (`decisions.md`, reports) in the language of the story
document.

## Scope

- Input is a user story with an agreed plan. Bugs are out of scope unless the user
  says the bug is complex and asks for this flow.
- Supported repository roles: `backend`, `frontend`, `iac`. Shared libraries and test
  repositories are out of scope for now.
- IaC may live inside the backend repository. Model it as a separate role with its
  own path scope (see [the manifest](references/story-manifest.md)).
- Do not merge pull requests. Never.

## Phase 0. Preconditions

1. Find the story folder. Follow repository conventions; the default is
   `docs/stories/<identifier>/README.md`. If the user gave a path, use it. If the
   repository instructions, the existing folders and this default disagree (for
   example `docs/issues` and `docs/stories`), say so and agree on one path before you
   continue. Do not pick silently.
2. Read the plan. It is ready only if its status says agreed (`Acordado` or `Agreed`)
   and its steps have observable acceptance criteria.
   The plan must be in the story branch created by
   [start-feature](../../planning/start-feature/SKILL.md). Run `git fetch` and read it
   from `origin/<story-branch>`: the user merges on the remote, so the local branch can
   be behind. If the plan is only in an open pull request, stop and ask the user to
   merge it: that pull request is the review of the plan. Once it is merged, bring the
   local story branch up to date so that the role branches are cut from the agreed plan
   and nothing has to go to the remote. Without switching branches in the user's
   checkout: `git fetch origin <story-branch>:<story-branch>` (fast-forward only). If the
   branch is checked out in a worktree, run `git merge --ff-only origin/<story-branch>`
   there. If it cannot fast-forward, say so and do not force it.
3. If there is no plan, or it is only proposed, stop. Tell the user that an agreed
   plan is required before implementation and that `plan-feature` creates it. Do not
   write the plan yourself and do not start any work.
4. If `implementation/state.json` exists in the story folder, this is a resume. Read
   it and continue from the recorded state instead of starting again. If the phase is
   `deliver`, go to step 5 of Phase 4. If it is `wrap-up`, go to Phase 5.

## Phase 1. Intake (the user is in the loop)

Goal: take every decision that is cheap to take now and expensive later. Work through
this phase in one conversation, then do not interrupt again unless the
[escalation policy](references/escalation-policy.md) says so.

1. **Topology.** From the plan, propose the repositories involved, their roles, local
   paths, base branches, hosting (GitHub or Azure DevOps) and build/test/style
   commands. Look for the commands in each repository's `README`, `CLAUDE.md` and
   `AGENTS.md`. Ask about anything you cannot find. The user confirms the manifest.
   Confirm the story branch too. Every branch of the run is cut from it and opens its
   pull request against it. `base_branch` is the branch the story branch was cut from;
   the final pull request targets it. Roles that share one git repository (for example
   `Happymeal-BE` and `Happymeal-FE`) have the same `path` and each its own `scope`.
2. **Preflight.** Before the run starts, check that it can finish:
   - The tools the commands need are installed and runnable (for example the SDK,
     Node, Docker). If one is missing, ask now whether to install it or to leave that
     check to the pull request CI. Record the answer; do not change it later without
     telling the user.
   - Conflicts with what is already running: ports, container names and volumes that
     the local checks need (for example Docker Compose). Check them on the original
     repository. Do not create worktrees at intake.
   - Data from outside the repository that the local verification needs (for example an
     OAuth client id, a test account or an API key name). Ask for it or for where to
     get it now. Never store secret values in the story folder.
3. **Mode.** Propose `parallel` or `sequential` (backend first):
   - `parallel` when the contract between repositories can be written now.
   - `sequential` when the domain is new and the contract will probably change after
     seeing the real model.
4. **Contract.** For `parallel`, write the contract before any implementation:
   endpoints and payloads, error codes and parameters, i18n keys when they apply.
   Save it in `implementation/contract.md` (or link an OpenAPI file). It is a
   public contract, so the user approves it here.
5. **Operational requirements.** Write `implementation/operations.md` from the
   [template](assets/operations-template.md). List everything the change needs outside
   the code: new or changed settings and secrets (names and purpose only), files that
   an administrator installs by hand on a server (for example a copy of a Compose
   file), migrations and their order, readiness or health checks that the change
   affects, ports and scheduled jobs. For each item say who applies it, when (before
   merge, after merge) and how to check it. Look at how the repository deploys today:
   a change that makes an existing endpoint fail, or an application refuse to start,
   breaks the current deployment. This is a deployment decision, so ask the user in
   the grouped round at the end of this phase. Do not leave it for later.
   Write the after-merge checks that need no credentials to `implementation/checks.json`
   (paths and expected statuses, plus what only a person can check; format in
   `verifier/README.md` at the root of the repository that holds this skill). Keep it
   in step with `operations.md`.
6. **Substeps.** Split the plan steps of each repository into substeps. A substep has
   one verifiable outcome and can be reviewed in one pass. Model, mapping and
   migration stay in one substep with one writer. Show the list to the user.
7. **Design.** When the story adds or reshapes a piece of the architecture (a new
   project, library or service, a way for parts to communicate, where a responsibility
   lives), show the design before any code and let the user change it. It must be read in
   a couple of minutes: one small diagram of the pieces and the flow, a few lines on what
   each piece is responsible for, and the choices the user could want different, with
   your recommendation. No long document and no diagram too dense to read; split it or
   leave detail out. Say what you take for granted as questions. Record what is agreed in
   `decisions.md`. A story without such a change needs no design.
8. **Open decisions.** Collect all open decisions from the plan and from your reading
   of the code. Apply the escalation policy to each one. Ask the ones that need the
   user, in one grouped round with a recommendation per question. Record the rest in
   `decisions.md`.
9. **Permissions for the run.** Ask once, with defaults:
   - Commit on the feature branches: yes.
   - Push and open pull requests (role branches into the story branch, then the final
     pull request into the base branch): yes.
   - Run integration and end-to-end tests locally: ask per project. The user may
     allow it for small projects.
   - Clean up at the end: yes for local resources the run created (listed first);
     ask for remote branches and installed software.
10. Save `implementation/state.json` and `implementation/decisions.md` from the
   [templates](assets/). Add to the `created` inventory the story branch, the docs
   branches and the worktrees that already exist (cleanup `ask` for remote branches).
   Tell the user the run starts now.

## Phase 2. Execute (autonomous)

Create one branch and one git worktree per role, from the story branch, not from the
base branch. Name the branch `<story-branch>-<repo.id>`, for example
`feature/34-manage-recipes-be`. Never put a slash after the story branch name: git
cannot hold `feature/34-x` and `feature/34-x/be`. Put the worktrees outside the
repository folder, by default `../<repo>-worktrees/<id>-<repo.id>`, unless the
repository has another convention. One writer per worktree at any time. Roles that
share one git repository can run in parallel when their scopes do not overlap;
otherwise they take turns.

Keep the run records (`implementation/`) in a worktree of the story branch, by default
`../<repo>-worktrees/<id>-story`. Commit them there at the end of intake, at the end of
this phase and at delivery. These are the only direct commits to the story branch;
everything else reaches it through a pull request.

Create and prepare the worktree of a role only now, and only for the roles of the
manifest. A story without a frontend creates nothing for it. A new worktree has no
installed dependencies and none of the local configuration that git ignores. Run the
`bootstrap` of the role in its worktree before the first substep: install the
dependencies and copy the local files that the checks need (for example `.env` or user
secrets), never their values into git or into the story folder. If the bootstrap fails,
fix it or ask the user before starting the substep. Record the worktree in the
inventory.

The `story-implementer` and `story-reviewer` agents are defined in `agents/` at the
root of the repository that holds this skill. This skill folder is usually a link, so
resolve its real path first (`realpath`, or `(Get-Item <folder>).Target`); the
definitions are `<real path>/../../../agents/<name>.md`. If the client does not offer an
agent, read its definition, launch a general-purpose subagent with the body of the
definition before the task, and tell the user once that the agents are not installed and
that the reviewer is then read-only only by instruction. If you can neither launch the
agent nor read its definition, stop and tell the user. Never launch a subagent with the
task alone: it carries no rules.

For each repository, repeat for every substep:

1. **Implement.** Launch the `story-implementer` agent with the
   [implementer task](assets/implementer-prompt.md). It works only in that
   repository's worktree and ends with a commit. Record its `operations` in
   `operations.md` at once. On `needs_decision`, apply the escalation policy. On
   `blocked` or a non-empty `not_done`, solve the cause or tell the user; the substep is
   not done. When you launch it again, pass the uncommitted changes of the substep as
   pending.
2. **Gate.** Run build, unit tests and the style check of the repository. If the gate
   fails because of the substep, send the failure back to the implementer. Do not
   start the review on a red gate.
3. **Review.** The reviewer cannot run commands. Write
   `git log --oneline <base>..<head>` and `git diff <base>..<head>` of the worktree to a
   file in a temporary folder outside it, and add that folder to the inventory. `<base>`
   is the commit before the first implementer run of the substep, so fix commits are
   included; record it as `base_sha` of the substep in `state.json`. Launch the `story-reviewer` agent with the
   [reviewer task](assets/reviewer-prompt.md). It receives the specification, that file
   and the gate results. It never receives the implementer's reasoning or conversation.
4. **Verdict.** On `pass`, record it and go to the next substep. On `fail`, send the
   blocker and major findings to the implementer. Allow at most two fix rounds. If
   the substep is still failing, escalate to the user with the last report.
   Minor findings are logged and do not block.
5. **Decisions.** On a reviewer `needs_decision`, apply the escalation policy: decide
   and log, or queue the question. Record the implementer's `decisions` in
   `decisions.md` only after the substep passes, so its reasoning does not reach the
   reviewer and does not count as already decided.

Subagents cannot launch other subagents, so you run the loop. In `parallel` mode,
launch the implementers of different repositories in the same message and in the
background. When one finishes, run its gate and launch its reviewer without waiting
for the other. In `sequential` mode, finish the backend repository before opening the
frontend repository, and use the real backend contract.

When a repository has no substeps left, run one full-branch review against the whole
specification of that repository. Run the gate on the head of the branch first, and
build the diff file with `git diff <story-branch>...<head>` (three dots). The review also checks `operations.md` against the
diff: every setting, file or check that the code needs must be listed. Fix blockers
and majors the same way.

If the user allowed integration tests, run the ones that the substeps touched as soon
as a substep changes the request pipeline, authentication, persistence or migrations.
Do not wait for Phase 3 to learn that they fail.

**Questions.** Do not block the whole run on a queued question. Continue with work
that does not depend on it. When nothing else can move, or at the end of Phase 2, ask
the queued questions in one grouped round using `AskUserQuestion`. A question that
you could have predicted at intake belongs to intake.

**Contract changes.** If a substep needs a contract change, stop the dependent work.
This is an irreversible decision. Queue it with a recommendation and update
`implementation/contract.md` only after the user answers.

**Resource inventory.** Everything you or a subagent create outside the git history
goes into the `created` list of `state.json` at the moment it is created: containers,
volumes, images, networks, worktrees, branches (local and remote), background
processes, generated environment files, installed software, temporary folders. Record
its kind, name, location, how to remove it, and whether cleanup is `auto` or `ask`.
Subagents report what they created in their final report; you record it.

## Phase 3. Integrate

1. Check what is already running before starting anything: containers, databases,
   ports and dev servers. Reuse what matches. Never stop or remove what you did not
   start. Record what you start in the inventory. Stop what you started when you
   finish, unless the user asked to keep it to try the result. Mark what you keep as
   `kept`; Phase 5 removes it.
2. If the user allowed it, run integration tests of each repository. Then run the
   end-to-end tests of the frontend against the real backend branch. If it is not
   allowed, list them as not run and say they are left to the pull request CI.
3. Fix failures caused by the change. Do not fix failures that already existed;
   report them.

## Phase 4. Deliver

1. Push each role branch and open one pull request per role against the story branch,
   if the user allowed it. Open it with the project connector, as `connector/README.md` at the root of the repository that holds this skill
   describes. When it is not configured for this, or that file cannot be read, use `gh` for GitHub, or
   `az repos pr create` for Azure DevOps if available.
   If you cannot open it, write the description to `implementation/pr-<repo>.md` and
   tell the user.
2. The `story-writer` agent writes the description in English with the `pull-request`
   format, as `formats/README.md`
   describes, at the root of the repository that holds this skill (resolve the real path
   of the skill folder first). Give it the agreed plan (`README.md` of the story folder), the story
   document, the log and diff of the role branch, the
   verification evidence with what was not verified, `decisions.md`, `operations.md` and
   the links to the pull requests of the other repositories. The description must keep
   the plan steps it covers, the decisions taken without the user that a reviewer could
   want to change (and where the rest are recorded), what was not verified
   and the items to do before merging. If `<real path of the skill folder>/../../../formats/README.md` cannot be read, tell the user and write the text yourself.
3. Do not edit the agreed plan. Record deviations in the table of `decisions.md`; it is
   the single place for them, and Phase 5 copies it into the closing of the plan.
4. Report to the user in a few lines: pull request links, decisions taken for them,
   open risks, and what was not run. Tell the user to say when they are merged into
   the story branch. Set the phase to `deliver` in `state.json`. Leave the review to
   the user.
5. **Final pull request.** When the user says the role pull requests are merged,
   check that the story branch on the remote has the work. Do not run the tests again
   unless the merges brought conflicts or changes. Open one pull request per
   repository from the story branch into the base branch, with a description written the
   same way. Its context, after `git fetch origin`: the log and diff of the story branch
   against the base branch (`git log origin/<base>..origin/<story-branch>`,
   `git diff origin/<base>...origin/<story-branch>`), the plan, `decisions.md`, the items
   of `operations.md` that must be done before merging, the recorded verification with
   what was not run again after the merges, and the links to the role pull requests and
   to the pull requests of the other repositories. Run `verify-release` in its before-merge mode and
   report what the user must do first. Tell the user to say when the final pull
   request is merged, so the wrap-up starts. Set the phase to `wrap-up`.

## Phase 5. Wrap up (after the user says the final pull requests are merged)

Run this in a new session when the previous one is long: `state.json` has everything
needed. Never merge anything yourself.

1. **Verify the release.** Invoke the `verify-release` skill. It checks the items of
   `operations.md`, waits for the deployment that the merge triggers, checks that the
   application answers as expected and, if the deployment failed, guides the recovery.
2. **Document.** Invoke the `document-feature` skill. It fills the closing of the plan
   with the evidence of the run and the deployment, updates the stale guides, drafts the
   durable documentation and updates the tracker after confirmation. Hold its last
   delivery step, the pull request of the documents, until the cleanup is recorded.
3. **Clean.** Invoke the `clean-feature` skill. It removes what the inventory lists,
   asking only for what is marked `ask`. It keeps the worktree and branch of the
   documents.
4. Set the phase to `closed`, then let `document-feature` deliver: one pull request with
   the closing and the record of the cleanup. Remove the worktree of the documents after
   the push. Then report in a few lines what was verified,
   documented and removed, and what remains open. If a skill is not installed, say so and do
   that step by hand following the story's plan; do not skip it silently.

The user may ask for one of these steps alone, or skip one. Record it in `state.json`
under `wrap_up`.

## Rules for you

- A decision you take alone goes into `decisions.md` before you act on it.
- Never claim a check passed unless you saw the output.
- Do not add production dependencies, change deployment or infrastructure, change the
  data model or the public contract without the user. See the escalation policy.
- Keep the story folder as the source of truth. After every substep update
  `state.json`. A new session must be able to resume from it.
- Register every resource you create in the inventory when you create it. Remove only
  what the inventory lists.
- Do not run the style or test commands of one repository in another.
- If a subagent report is vague, ask it for evidence. Do not infer it.
