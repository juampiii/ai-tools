# Skills

[Back to AI tools](../README.md)

Claude Code skills for taking a feature from an idea to reviewed pull requests. Each skill is a folder with a `SKILL.md` that holds the instructions the client loads, plus the templates (`assets/`) and reference material (`references/`) it uses.

| Skill | Stage | Purpose | Instructions |
| --- | --- | --- | --- |
| [refine-feature](#refine-feature) | Planning | Turns a feature idea into a user story that is ready for technical planning. | [SKILL.md](planning/refine-feature/SKILL.md) |
| [plan-feature](#plan-feature) | Planning | Agrees on an implementation plan, guides the work, and documents the outcome. | [SKILL.md](planning/plan-feature/SKILL.md) |
| [implement-feature](#implement-feature) | Implementation | Implements an agreed plan across one or more repositories and ends with one pull request per repository. | [SKILL.md](implementation/implement-feature/SKILL.md) |

## Workflow

```mermaid
flowchart LR
    idea([Feature idea]) --> refine[refine-feature]
    refine --> story[(Story: Ready for technical planning)]
    story --> plan[plan-feature]
    plan --> agreed[(Plan: Agreed)]
    agreed --> implement[implement-feature]
    implement --> prs([One pull request per repository])
```

`plan-feature` works on a story, and `refine-feature` produces it. `implement-feature` requires a plan whose status is agreed.

## Where documents live

Stories and plans are saved in the repository where you work, under `docs/stories/`:

```text
docs/stories/
└── <id>/                         # one folder per story, named after the work item number
    ├── story.<lang>.md           # story written by refine-feature (one file per language)
    ├── README.md                 # plan and closing record from plan-feature
    └── implementation/           # run artifacts from implement-feature
```

`<id>` is the story identifier, such as an Azure DevOps work item ID or a GitHub issue number (for example `docs/stories/35/`). All three skills use the same folder. Only when a story has no work item yet does refine-feature use a temporary slug, to be renamed later.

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
- **Requirements:** Git, `gh` for GitHub or `az` for Azure DevOps, and a client that supports subagents.
- **Scope:** bugs, shared libraries, and test repositories are out of scope for now.

The [escalation policy](implementation/implement-feature/references/escalation-policy.md), [roles](implementation/implement-feature/references/roles.md), and [story manifest](implementation/implement-feature/references/story-manifest.md) explain the rules in more detail.

## Installation

Copy or link each skill folder into a skills directory that your client reads, for example `~/.claude/skills/` for all projects or `.claude/skills/` inside one repository. Then invoke the skill by name, such as `/refine-feature`.

## Conventions

- Skill instructions are in English. Documents are written in the language of the story or the user.
- Generated documents are saved in the target repository, not in this folder.
- The skills never publish to issue trackers or merge pull requests. Publishing and review remain manual.

The [DevFlow project skills](../DevFlow/.claude/skills/) are separate: they apply only inside the DevFlow repository.
