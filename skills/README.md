# Skills

[Back to AI tools](../README.md)

Claude Code skills for taking a feature from an idea to reviewed pull requests. Each skill is a folder with a `SKILL.md` that holds the instructions the client loads, plus the templates (`assets/`) and reference material (`references/`) it uses.

| Skill | Stage | Purpose | Instructions |
| --- | --- | --- | --- |
| [start-feature](#start-feature) | Planning | Creates the story branch from the work item and defines the branch and worktree names. | [SKILL.md](planning/start-feature/SKILL.md) |
| [refine-feature](#refine-feature) | Planning | Turns a feature idea into a user story that is ready for technical planning. | [SKILL.md](planning/refine-feature/SKILL.md) |
| [plan-feature](#plan-feature) | Planning | Agrees on an implementation plan, guides the work, and documents the outcome. | [SKILL.md](planning/plan-feature/SKILL.md) |
| [implement-feature](#implement-feature) | Implementation | Implements an agreed plan across one or more repositories and ends with one pull request per repository. | [SKILL.md](implementation/implement-feature/SKILL.md) |
| [verify-release](#verify-release) | Closing | Checks that the merged story works where it is deployed, and guides the recovery when the deployment fails. | [SKILL.md](closing/verify-release/SKILL.md) |
| [document-feature](#document-feature) | Closing | Closes the plan with the evidence of the run, fixes stale guides and updates the tracker. | [SKILL.md](closing/document-feature/SKILL.md) |
| [clean-feature](#clean-feature) | Closing | Removes the temporary resources that the run created, and nothing else. | [SKILL.md](closing/clean-feature/SKILL.md) |
| [draft-docs](#draft-docs) | Utility | Finds the durable documentation a story needs (ADRs, functional pages) and drafts it for the project's wiki or docs folder. | [SKILL.md](utilities/draft-docs/SKILL.md) |

## Workflow

```mermaid
flowchart LR
    idea([Feature idea]) --> start[start-feature]
    start --> refine[refine-feature]
    refine --> prstory([You merge the story PR])
    prstory --> plan[plan-feature]
    plan --> prplan([You merge the plan PR])
    prplan --> implement[implement-feature]
    implement --> prs([You merge the role PRs])
    prs --> final([You merge the final PR])
    final --> verify[verify-release]
    verify --> document[document-feature]
    document --> clean[clean-feature]
    clean --> closed([Story closed])
```

`start-feature` creates the story branch. `plan-feature` works on a story, and `refine-feature` produces it. `implement-feature` requires a plan whose status is agreed and merged into the story branch. After the final pull request is merged, its wrap-up phase runs `verify-release`, `document-feature` and `clean-feature` in that order. Each can also be invoked alone, and `verify-release` is useful before the final merge too.

## Branches

Each story has a story branch, created by `start-feature` before `refine-feature` starts. Every other branch of the story is cut from it, in its own git worktree, and opens its pull request against it. Your checkout is never touched.

```mermaid
gitGraph
    commit id: "base"
    branch feature/34-recipes
    branch feature/34-recipes-refine
    commit id: "story"
    checkout feature/34-recipes
    merge feature/34-recipes-refine id: "story PR"
    branch feature/34-recipes-plan
    commit id: "plan"
    checkout feature/34-recipes
    merge feature/34-recipes-plan id: "plan PR"
    branch feature/34-recipes-be
    commit id: "backend"
    checkout feature/34-recipes
    branch feature/34-recipes-fe
    commit id: "frontend"
    checkout feature/34-recipes
    merge feature/34-recipes-be id: "backend PR"
    merge feature/34-recipes-fe id: "frontend PR"
    checkout main
    merge feature/34-recipes id: "final PR"
```

- The story and the plan are reviewed in their own pull requests before any code is written.
- Roles of one repository, such as backend and frontend, get one branch and one worktree each and can run in parallel when their scopes do not overlap.
- Derived branches use a hyphen suffix, never a slash: git cannot hold `feature/34-x` and `feature/34-x/be`.
- Run records in `implementation/` are the only direct commits to the story branch.
- The closing documentation goes in a small pull request against the base branch, after the final merge.

## Where documents live

Stories and plans are saved in the repository where you work, under `docs/stories/`:

```text
docs/stories/
└── <id>/                         # one folder per story, named after the work item number
    ├── story.<lang>.md           # story written by refine-feature (one file per language)
    ├── README.md                 # plan and closing record from plan-feature
    ├── implementation/           # run artifacts from implement-feature
    └── docs-drafts/              # ADR and page drafts from draft-docs, before they are published
```

`<id>` is the story identifier, such as an Azure DevOps work item ID or a GitHub issue number (for example `docs/stories/35/`). All three skills use the same folder. Only when a story has no work item yet does refine-feature use a temporary slug, to be renamed later.

## start-feature

Creates the branch that holds a story from its first document to the final pull request. It reads the work item, proposes the branch name and the base branch, asks once for permission to push, and creates the branch without touching your checkout. It also defines the names of the derived branches and the location of their worktrees, which the other skills follow.

- **Use it when** you start a new story, before `refine-feature`.
- **Output:** the story branch, for example `feature/34-manage-recipes`, local and pushed if you allowed it.
- **Limits:** it never switches branches in your checkout, never merges and never writes to the tracker.

## refine-feature

Turns a feature idea or loose notes into a user story that the business side can check. It acts as a Product Owner: it asks for missing information instead of inventing it.

- **Use it when** you have an idea such as "I want to be able to create a recipe", or you want to resume a story marked "Needs refinement".
- **How it works:** reads the work item, its parent epic and, if needed, the wiki and project (read-only) to get context, then asks up to five questions per round, with proposals marked pending confirmation. Replying "ok" confirms only the explicit proposals of that round. It saves after each round.
- **Output:** `docs/stories/<id>/story.<lang>.md`, with status **Needs refinement** or **Ready for technical planning**.
- **Limits:** no technical design, no estimates, no tracker writes, and no business rules inferred from code or other stories. Tracker context is proposed, never assumed.

## plan-feature

Agrees on a readable implementation plan through conversation, helps you follow it during implementation, and documents the outcome. The original plan is preserved, so the document also explains what changed and why. It can reconstruct a plan after the work is done.

- **Use it when** you are about to implement a story, while you implement it, or when you close it.
- **How it works:** defines the steps with observable outcomes, keeps the plan stable during implementation, and reviews it against the result at closure.
- **Output:** `docs/stories/<identifier>/README.md`, built from the [template](planning/plan-feature/assets/issue-plan.md). The template is in Spanish. A [fictional example](planning/plan-feature/references/completed-example.md) shows the expected detail.
- **Limits:** it stores secret names and purposes, never their values, and it links to operating guides instead of copying them.

## implement-feature

Implements an agreed story across repositories. The orchestrator splits the plan into substeps and runs each one through an implementer subagent and an independent reviewer subagent. It asks you only for decisions it cannot make safely.

- **Use it when** a story has an agreed plan and touches one or more repositories (backend, frontend, or infrastructure as code).
- **How it works:** intake (once, including a preflight of tools and outside data and the list of operational requirements), autonomous execution with a gate and review per substep, integration tests if you allow them, then one pull request per repository. It never merges. When you say the pull requests are merged, a wrap-up phase verifies the release, documents the story and cleans up what the run created, using the `verify-release`, `document-feature` and `clean-feature` skills.
- **Output:** `docs/stories/<identifier>/implementation/` with `state.json` (including the inventory of resources created), `decisions.md`, `operations.md`, and, when needed, `contract.md` and `pr-<repo>.md`.
- **Measuring a run:** `node implementation/implement-feature/scripts/measure-run.js <main-transcript.jsonl>` prints active time, tool calls and tokens per session and subagent, to compare runs.
- **Requirements:** Git, `gh` for GitHub or `az` for Azure DevOps, and a client that supports subagents.
- **Scope:** bugs, shared libraries, and test repositories are out of scope for now.

The [escalation policy](implementation/implement-feature/references/escalation-policy.md), [roles](implementation/implement-feature/references/roles.md), and [story manifest](implementation/implement-feature/references/story-manifest.md) explain the rules in more detail.

## verify-release

Checks the part of a story that fails outside the code: the target of the deployment. Before the merge it walks the operational requirements (settings, files installed by hand, migrations) and tells you what to do first. After the merge it follows the deployment that the merge triggers, checks the application with read-only requests, and, if it fails, explains what state was left and gives the administrator the exact commands.

- **Use it when** the pull requests are about to be merged, were merged, or a deployment failed.
- **Output:** the result in `state.json` (`wrap_up.verify_release`) with the observed status codes and any manual recovery.
- **Limits:** read-only against the target. It never edits a server, uses your personal keys, merges or prints secrets.

## document-feature

Closes the story from evidence that already exists: the plan, `decisions.md`, `state.json`, the pull requests and the result of `verify-release`. It fills the closing of the plan following `plan-feature`, fixes guides that the change made stale, and updates the tracker after one confirmation of a table of writes.

- **Use it when** the story is merged and verified, or to close an older story.
- **Output:** the closing sections of the plan (in each language of the document), small corrections to guides, tracker comments and follow-up items, and a small documentation pull request.
- **Limits:** it never edits the agreed plan, never writes secret values, and never writes to the tracker without your confirmation.

## clean-feature

Removes what the run created: containers, volumes, images, worktrees, branches, processes, generated env files and installed software. It reads the inventory in `state.json`, checks each item, asks only about what needs consent, and reports what it removed and kept.

- **Use it when** the story is merged, or when a run left temporary resources behind.
- **Output:** the inventory updated (`removed`, `kept`, `failed`) and a short report.
- **Limits:** only items of the inventory, exact names, no wildcards or prune commands. Remote branches, installed software and anything with data are asked first.

## draft-docs

A utility: it works alone and other skills call it. It decides which documentation outlives the story and drafts it, so the reason behind a decision or the behavior of a feature does not stay buried in a story folder.

- **Use it when** a story is delivered (`document-feature` calls it), or when you want an ADR or a page for something that already exists, such as a feature that was built before the wiki had a page for it.
- **How it works:** reads the evidence of the story, looks at what already exists at the destination, and proposes candidates: ADRs, functional pages, operational pages and pages the change made stale. You choose; it drafts. It publishes only after you confirm each publication.
- **Where documents go:** each project declares it in a `Documentation` section of its `AGENTS.md` or `CLAUDE.md` (a wiki and its paths, or a repository folder). Without it, the skill asks once and drafts only.
- **Output:** `docs-drafts/` in the story folder, from the [ADR template](utilities/draft-docs/assets/adr-template.md) and the [page template](utilities/draft-docs/assets/page-template.md).
- **Limits:** it never overwrites a page without showing the difference, never changes the decision of an existing ADR, and never writes secret values.

## Installation

The skills are in `planning/`, `implementation/`, `closing/` and `utilities/`. Copy or link each skill folder into a skills directory that your client reads, for example `~/.claude/skills/` for all projects or `.claude/skills/` inside one repository. Then invoke the skill by name, such as `/refine-feature`.

## Conventions

- Skill instructions are in English. Documents are written in the language of the story or the user.
- Generated documents are saved in the target repository, not in this folder.
- The skills never publish to issue trackers or merge pull requests. Publishing and review remain manual.

The [DevFlow project skills](../DevFlow/.claude/skills/) are separate: they apply only inside the DevFlow repository.
