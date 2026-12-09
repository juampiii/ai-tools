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
| [draft-docs](#draft-docs) | Utility | Finds the durable documentation a story needs, such as ADRs and functional pages, and drafts it. | [SKILL.md](utilities/draft-docs/SKILL.md) |

## Workflow

Agents do the work, automated gates reject what is broken, and a human owns every decision that is expensive to undo.

**Legend:** 🟧 human in the loop · 🟦 agent work · 🟩 automated gate or independent review

### The whole story at a glance

```mermaid
flowchart TB
    idea([💡 Feature<br/>idea])

    subgraph define["1 · DEFINE"]
        direction TB
        start["🤖<br/>start-feature<br/>story branch"] --> refine["🤖<br/>refine-feature<br/>business<br/>questions"]
        refine --> g1{{"🧑 GATE 1<br/>merge the<br/>story PR"}}
        g1 --> plan["🤖<br/>plan-feature<br/>agree the<br/>plan"]
        plan --> g2{{"🧑 GATE 2<br/>merge the<br/>plan PR"}}
    end

    subgraph build["2 · BUILD"]
        direction TB
        intake{{"🧑 GATE 3<br/>contract,<br/>decisions,<br/>permissions"}}
        intake --> be["🤖<br/>Backend<br/>implement<br/>and review"]
        intake --> fe["🤖<br/>Frontend<br/>implement<br/>and review"]
        be --> integrate["⚙️<br/>Integration<br/>and E2E tests<br/>if allowed"]
        fe --> integrate
        integrate --> g4{{"🧑 GATE 4<br/>merge the<br/>role PRs"}}
        g4 --> g5{{"🧑 GATE 5<br/>merge the<br/>final PR"}}
    end

    subgraph close["3 · CLOSE"]
        direction TB
        verify["⚙️<br/>verify-release<br/>read-only<br/>checks"] --> document["🤖 document-<br/>feature<br/>you confirm<br/>tracker<br/>writes"]
        document --> clean["🤖<br/>clean-feature<br/>asks before<br/>risky<br/>removals"]
    end

    idea --> start
    g2 --> intake
    g5 --> verify
    clean --> done([✅ Story<br/>closed])

    classDef human fill:#ffe0b2,stroke:#e65100,stroke-width:3px,color:#000
    classDef agent fill:#dbeafe,stroke:#1d4ed8,color:#000
    classDef auto fill:#dcfce7,stroke:#15803d,color:#000
    class g1,g2,intake,g4,g5 human
    class start,refine,plan,be,fe,document,clean agent
    class integrate,verify auto
```

### Inside implement-feature: parallel lanes with their own gates

The orchestrator writes no production code. Each lane has its own branch and git worktree. The orchestrator launches subagents in the background, and a lane that finishes a substep gets its gate and review without waiting for the other lane.

```mermaid
flowchart TB
    orch["🤖<br/>Orchestrator<br/>splits plan<br/>into substeps"]

    subgraph BE["Backend lane"]
        direction TB
        bi["🤖<br/>Implementer<br/>one substep,<br/>one commit"] --> bg{"⚙️ Gate<br/>build, tests,<br/>style"}
        bg -- red --> bi
        bg -- green --> br{"🔍 Reviewer<br/>independent,<br/>read-only"}
        br -- "fail,<br/>max 2 fixes" --> bi
        br -- "pass,<br/>next substep" --> bf["🔍<br/>Full-branch<br/>review"]
    end

    subgraph FE["Frontend lane"]
        direction TB
        fi["🤖<br/>Implementer<br/>one substep,<br/>one commit"] --> fg{"⚙️ Gate<br/>build, tests,<br/>style"}
        fg -- red --> fi
        fg -- green --> fr{"🔍 Reviewer<br/>independent,<br/>read-only"}
        fr -- "fail,<br/>max 2 fixes" --> fi
        fr -- "pass,<br/>next substep" --> ff["🔍<br/>Full-branch<br/>review"]
    end

    orch ==> bi
    orch ==> fi
    br -. "stuck or<br/>undecided" .-> you{{"🧑 You<br/>grouped<br/>questions"}}
    fr -. "stuck or<br/>undecided" .-> you
    bf --> pr["Integration<br/>tests, then<br/>one PR<br/>per role"]
    ff --> pr

    classDef human fill:#ffe0b2,stroke:#e65100,stroke-width:3px,color:#000
    classDef agent fill:#dbeafe,stroke:#1d4ed8,color:#000
    classDef auto fill:#dcfce7,stroke:#15803d,color:#000
    class you human
    class orch,bi,fi agent
    class bg,br,bf,fg,fr,ff auto
```

The reviewer receives the specification, the diff and the gate results, never the implementer's reasoning. Lanes run in parallel only when the contract can be written up front and their scopes do not overlap. Otherwise the run is sequential, backend first.

### Example: "Manage recipes", from idea to production

An illustrative walkthrough, not the log of a real run: story 34 of a meal-planning app with a backend and a frontend in one repository.

```mermaid
sequenceDiagram
    autonumber
    actor You as 🧑 You
    participant O as 🤖 Main agent
    participant BE as 🤖 Backend agent
    participant FE as 🤖 Frontend agent
    participant R as 🔍 Reviewer agents

    rect rgba(255, 167, 38, 0.18)
        Note over You,O: DEFINE · human in the loop
        You->>O: I want to create and edit recipes
        O->>You: Business questions (can a recipe have no ingredients?)
        You->>O: Answers, then merge the story PR (gate 1)
        O->>You: Proposed plan with acceptance criteria
        You->>O: Agree, then merge the plan PR (gate 2)
        O->>You: Intake: API contract, DB migration, permissions
        You->>O: Approved (gate 3)
    end

    Note over O,R: BUILD · autonomous
    par Backend lane
        O->>BE: Recipe model, migration and endpoints
        BE-->>O: Commit
        O->>O: Gate: build, tests, style ✅
        O->>R: Spec + diff + gate results
        R-->>O: pass
    and Frontend lane (mocks the contract)
        O->>FE: Recipe form
        FE-->>O: Commit
        O->>O: Gate: build, tests, style ✅
        O->>R: Spec + diff + gate results
        R-->>O: fail: double click saves two recipes
        O->>FE: Fix only this finding
        FE-->>O: Commit
        O->>O: Gate ✅
        O->>R: Review again
        R-->>O: pass
    end

    rect rgba(255, 167, 38, 0.18)
        Note over You,O: ESCALATION · the story does not say
        O->>You: Are duplicate recipe names allowed? (recommends: no)
        You->>O: Not allowed
    end

    O->>BE: Apply the rule (gate and review as above)
    O->>O: Full-branch reviews, integration and E2E tests

    rect rgba(255, 167, 38, 0.18)
        Note over You,O: DELIVER · you are the only one who merges
        O->>You: Backend PR and frontend PR
        You->>O: Merged (gate 4)
        O->>You: Final PR + what to configure before merging
        You->>O: Merged (gate 5)
    end

    Note over You,O: CLOSE
    O->>O: Verify the deployment with read-only requests
    O->>You: Confirm tracker updates and risky cleanup
    You->>O: Confirmed
    O->>You: Story closed
```

### Gates and guardrails

| Checkpoint | Who decides | What cannot happen without it |
| --- | --- | --- |
| Story PR | 🧑 You | Planning |
| Plan PR | 🧑 You | Implementation |
| Intake | 🧑 You | The autonomous run: contract, data model, permissions |
| Build, tests, style | ⚙️ Automated | Code review of a substep |
| Independent review | 🔍 Reviewer agent | Moving to the next substep |
| Escalation | 🧑 You | New business rules, contract or data model changes, new production dependencies, deployment changes |
| Role PRs and final PR | 🧑 You | Anything reaching the base branch (agents never merge) |
| Tracker writes, risky cleanup | 🧑 You | Changes to work items, remote branches or data |

`start-feature` creates the story branch, `refine-feature` produces the story and `plan-feature` agrees the plan on it. `implement-feature` requires that plan to be agreed and merged into the story branch. Its wrap-up phase runs `verify-release`, `document-feature` and `clean-feature` in that order. Each can also be invoked alone, and `verify-release` is useful before the final merge too.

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
    └── docs-drafts/              # ADR and page drafts from draft-docs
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
- **Limits:** no technical design, no estimates, no tracker writes except the story description when you confirm it, and no business rules inferred from code or other stories. Tracker context is proposed, never assumed.

## plan-feature

Agrees on a readable implementation plan through conversation, helps you follow it during implementation, and documents the outcome. The original plan is preserved, so the document also explains what changed and why. It can reconstruct a plan after the work is done.

- **Use it when** you are about to implement a story, while you implement it, or when you close it.
- **How it works:** defines the steps with observable outcomes, keeps the plan stable during implementation, and reviews it against the result at closure.
- **Output:** `docs/stories/<identifier>/README.md`, built from the [template](planning/plan-feature/assets/issue-plan.md). The template is in Spanish. A [fictional example](planning/plan-feature/references/completed-example.md) shows the expected detail.
- **Limits:** it stores secret names and purposes, never their values, and it links to operating guides instead of copying them.

## implement-feature

Implements an agreed story across repositories. The orchestrator splits the plan into substeps and runs each one through an implementer subagent and an independent reviewer subagent. It asks you only for decisions it cannot make safely. Its subagents are defined in [agents](../agents/README.md). The skills that publish text get it written by `story-writer` with the [text formats](../formats/README.md), and read and publish with the [project connector](../connector/README.md).

- **Use it when** a story has an agreed plan and touches one or more repositories (backend, frontend, or infrastructure as code).
- **How it works:** intake (once, including a preflight of tools and outside data and the list of operational requirements), autonomous execution with a gate and review per substep, integration tests if you allow them, then one pull request per repository. It never merges. When you say the pull requests are merged, a wrap-up phase verifies the release, documents the story and cleans up what the run created, using the `verify-release`, `document-feature` and `clean-feature` skills.
- **Output:** `docs/stories/<identifier>/implementation/` with `state.json` (including the inventory of resources created), `decisions.md`, `operations.md`, and, when needed, `contract.md` and `pr-<repo>.md`.
- **Measuring a run:** `node implementation/implement-feature/scripts/measure-run.js <main-transcript.jsonl>` prints active time, tool calls and tokens per session and subagent, to compare runs.
- **Requirements:** Git, `gh` for GitHub or `az` for Azure DevOps, a client that supports subagents, and the [agent definitions](../agents/README.md) of this repository.
- **Scope:** bugs, shared libraries, and test repositories are out of scope for now.

The [escalation policy](implementation/implement-feature/references/escalation-policy.md), [roles](implementation/implement-feature/references/roles.md), and [story manifest](implementation/implement-feature/references/story-manifest.md) explain the rules in more detail.

## verify-release

Checks the part of a story that fails outside the code: the target of the deployment. Before the merge it walks the operational requirements (settings, files installed by hand, migrations) and tells you what to do first. After the merge the [release verifier](../verifier/README.md), a script, follows the deployment that the merge triggers and checks the application with read-only requests; if it fails, the skill explains what state was left and gives the administrator the exact commands.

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
- **Limits:** only items of the inventory, exact names, no wildcards or prune commands. Branches whose pull request is merged are deleted (the story branch once it is in `develop`); other remote branches, installed software and anything with data are asked first.

## draft-docs

Decides which documentation outlives a story, so the reason behind a decision or the behavior of a feature does not stay buried in a story folder. It works alone, and `document-feature` uses it.

- **Use it when** a story is delivered, or when you want an ADR or a page for something that already exists.
- **How it works:** reads the evidence and what the destination already has, and proposes ADRs, functional pages, operational pages and pages the change made stale. You choose; `story-writer` drafts them with the [text formats](../formats/README.md).
- **Where documents go:** the wiki of the [project connector](../connector/README.md) or a repository folder. The paths are in a `Documentation` section of the project's `AGENTS.md` or `CLAUDE.md`.
- **Output:** `docs-drafts/` in the story folder, and the pages you confirm.
- **Limits:** it publishes only after you confirm, never changes the decision of an existing ADR, and never writes secret values.

## Installation

The skills are in `planning/`, `implementation/`, `closing/` and `utilities/`. Copy or link each skill folder into a skills directory that your client reads, for example `~/.claude/skills/` for all projects or `.claude/skills/` inside one repository. Link the skills rather than copy them, because they read `agents/` and `formats/` at the root of this repository, and [install the agents](../agents/README.md#installation). Then invoke a skill by name, such as `/refine-feature`.

## Conventions

- Skill instructions are in English. Documents are written in the language of the story or the user.
- Generated documents are saved in the target repository, not in this folder.
- The skills never merge pull requests. They write to a tracker or wiki only after you confirm the exact text.

The [DevFlow project skills](../DevFlow/.claude/skills/) are separate: they apply only inside the DevFlow repository.
