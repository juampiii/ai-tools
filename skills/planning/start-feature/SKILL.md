---
name: start-feature
description: Start a story by creating its story branch from the base branch, named after the work item (feature/<id>-<short-name> or bugfix/<id>-<short-name>), pushing it when the user allows it. It is the first step of the flow, before refine-feature, and it also defines the branch and worktree names that the other skills use. Use when the user wants to start working on a feature, user story, PBI or ticket, or asks for the branch of a story. The user may write in Spanish.
---

# Start a feature

Create the branch that holds a story from the first document to the final pull
request. Every other branch of the story is cut from it, in its own worktree, and opens
its pull request against it. You do not write the story or the plan: that is
[refine-feature](../refine-feature/SKILL.md) and [plan-feature](../plan-feature/SKILL.md).

## Language

Talk to the user in the language they write in. Branch names and commit text are in
English.

## Steps

1. **Identify the work item.** Get the identifier from the request or the link (Azure
   DevOps work item ID, GitHub issue number). Without one, ask for it. Only when the
   user confirms that there is no work item yet, use a short slug instead and say it
   must be renamed later. Never invent a number.
2. **Read it.** First find the tracker (see "Which tracker"). Then fetch the title and the type, read-only, with the project connector, as
   `connector/README.md` at the root of the repository that holds this skill describes.
   If that file cannot be read, use the other tools.
   When it is not configured, use the Azure DevOps MCP tools for Azure DevOps and
   `gh issue view` for GitHub. If the tools fail, say so and ask the user
   for the title.
3. **Repository and base.** Work in the repository the user names, or the current
   one. Read the base branch (`develop`, `main`...) from `AGENTS.md`, `CLAUDE.md` or the
   repository. Do not guess it. If the repository has no instructions about it, ask.
4. **Propose the name.** Follow the repository convention (`AGENTS.md`, `CLAUDE.md`,
   existing branches). By default `feature/<id>-<short-name>`, or
   `bugfix/<id>-<short-name>` for a bug. The short name is lowercase, in English, with
   hyphens, taken from the title. Show the name and the base branch.
5. **Permission.** Ask once, in the same message as the name: create the branch, push
   it, and open pull requests against it later. Without a yes, create everything
   locally and say what was not pushed.
6. **Create it** without touching the user's checkout:

   ```text
   git fetch origin
   git branch <story-branch> origin/<base>
   git push -u origin <story-branch>     # only if allowed
   ```

   If the branch already exists, reuse it and say so. Do not recreate it or move it.
7. **Report** the branch, the base and what was pushed. Tell the user to run
   `refine-feature` next.

If the repository does not use story branches (the user says so), do nothing and tell
the user that the other skills will write in the current checkout.

## Which tracker

The other skills follow this too. Know the tracker before the first command that looks
for a work item:

1. The `tracker` section of the project's `.workflow/project.json`, which the `config`
   command of the connector prints.
2. Without it, what `AGENTS.md` or `CLAUDE.md` say.
3. Without both, ask the user.

The git remote does not tell: a repository on GitHub can keep its work items in Azure
DevOps. Run `gh issue view` only when the tracker is GitHub. With another tracker, the
same number in GitHub is a different issue or pull request.

## Names and worktrees

The other skills follow these rules.

| Branch | Name | Cut from | Pull request into |
| --- | --- | --- | --- |
| Story branch | `feature/<id>-<short-name>` | `origin/<base>` | `<base>` (final pull request) |
| Story document | `<story-branch>-refine` | story branch | story branch |
| Plan document | `<story-branch>-plan` | story branch | story branch |
| One role of the implementation | `<story-branch>-<repo.id>` (for example `-be`, `-fe`) | story branch | story branch |
| Run records | story branch itself | | direct commits, only `implementation/` |

- Use a hyphen suffix, never a slash. Git cannot hold `feature/34-x` and
  `feature/34-x/refine` at the same time.
- Every derived branch lives in its own git worktree outside the repository folder, by
  default `../<repo>-worktrees/<id>-<suffix>`, for example
  `../Happymeal-worktrees/34-refine`. If the repository has another convention, follow
  it. Create one with
  `git worktree add <path> -b <branch> <story-branch>`.
- If a branch name is already taken by a merged pull request, add a number:
  `-refine-2`.
- Roles that share one git repository get one branch and one worktree each.

## Rules

- Never switch branches or change files in the user's checkout.
- Never merge, and never push without the permission of step 5.
- Never write to the tracker.
