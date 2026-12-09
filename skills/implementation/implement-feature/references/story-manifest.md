# Story manifest

The manifest describes which repositories take part in the story. It lives inside
`implementation/state.json`. Build it during intake and ask the user to confirm it.

## Fields

| Field | Meaning |
| --- | --- |
| `story` | Identifier and title of the story. |
| `story_doc` | Path of the story document with the agreed plan. |
| `story_branch` | Story branch, created by `start-feature`. Role branches are cut from it and their pull requests target it. |
| `mode` | `parallel` or `sequential`. |
| `contract` | Path of `implementation/contract.md` or of an OpenAPI file. Empty in `sequential` mode until the backend is done. |
| `operations` | Path of `implementation/operations.md`: settings, secrets, installed files, migrations and checks the change needs outside the code. |
| `permissions.cleanup` | `local-auto` (default): remove local resources the run created and the branches whose pull request is merged; ask for other remote branches and installed software. `ask`: ask for everything. |
| `preflight` | Tools checked at intake with the decision taken for each missing one, and outside data (such as an OAuth client id) still pending. |
| `created` | Inventory of every resource created outside the git history: `kind`, `name`, `location`, `created_at`, `how_to_remove`, `cleanup` (`auto` or `ask`) and `status` (`active`, `kept`, `removed`). Filled when each resource is created. |
| `wrap_up` | Result of `verify_release`, `document`, `docs` and `clean` in Phase 5. |
| `repos[].id` | Short name, for example `be`, `fe`, `iac`. |
| `repos[].role` | `backend`, `frontend` or `iac`. |
| `repos[].path` | Absolute path of the git repository. Roles in the same repository share it. |
| `repos[].scope` | Sub-paths that this role may edit. Required when roles share a repository (for example `Happymeal-BE` and `Happymeal-FE`, or IaC inside the backend). Run the role's commands from its scope inside its worktree. |
| `repos[].base_branch` | Branch the story branch was cut from. The final pull request targets it. |
| `repos[].host` | `github` or `azure-devops`. |
| `repos[].commands` | `build`, `unit_tests`, `style`, `integration_tests`, `e2e_tests`. Leave empty what does not exist. |
| `repos[].bootstrap` | Commands and local files that prepare a new worktree of this role: install dependencies, copy ignored configuration. Run when the worktree is created in Phase 2, not at intake. |
| `repos[].integration_local` | `allowed` or `ask`. Default `ask`. |
| `repos[].plan_steps` | Plan steps that belong to this repository. |

## Rules

- One writer per worktree at a time. Roles that share a repository get their own
  branch and worktree and can run in parallel. Their scopes must not overlap; if they
  do, the roles take turns.
- Several repositories can have the same role, for example two backends. Give each a
  different `id`. The contract says which one owns which part.
- A story without a frontend or without a backend is valid. Create only the repos that
  take part.
- Commands come from the repository files. If you did not read them there, ask.
- Do not guess a base branch. Read it from the repository or ask.

## Example

```json
{
  "story": { "id": "34", "title": "Manage recipes" },
  "story_doc": "docs/stories/34/README.md",
  "story_branch": "feature/34-manage-recipes",
  "mode": "parallel",
  "contract": "docs/stories/34/implementation/contract.md",
  "repos": [
    {
      "id": "be",
      "role": "backend",
      "path": "C:/REPO/Personal/Happymeal",
      "scope": ["Happymeal-BE"],
      "base_branch": "develop",
      "host": "github",
      "commands": {
        "build": "dotnet build",
        "unit_tests": "dotnet test --filter Category=Unit",
        "style": "dotnet format --verify-no-changes",
        "integration_tests": "dotnet test --filter Category=Integration"
      },
      "bootstrap": ["dotnet restore"],
      "integration_local": "allowed",
      "plan_steps": ["1", "2", "3"]
    },
    {
      "id": "fe",
      "role": "frontend",
      "path": "C:/REPO/Personal/Happymeal",
      "scope": ["Happymeal-FE"],
      "base_branch": "develop",
      "host": "github",
      "commands": {
        "build": "npm run build",
        "unit_tests": "npm test",
        "style": "npm run lint",
        "e2e_tests": "npx playwright test"
      },
      "bootstrap": ["npm ci"],
      "integration_local": "allowed",
      "plan_steps": ["4", "5"]
    }
  ]
}
```

The example paths and commands only show the shape. Always read the real values.
