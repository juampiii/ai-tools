# Reviewer task

Fill the placeholders and pass this text as the prompt of the `story-reviewer` agent. Never
include the implementer's report, reasoning or conversation. Pass only what is listed
here. The rules and the report format are in the agent definition
(`agents/story-reviewer.md`); do not repeat them here.

Give every file as an absolute path; the records are in the story worktree. For a
full-branch review, the criteria are those of all the substeps of the repository and the
range starts where the branch left the story branch.

---

## What you review

- Repository: `{repo.id}` (role: `{repo.role}`), worktree at `{worktree_path}`
- Commit range: `{base_sha}..{head_sha}`
- Diff file: `{diff_path}`
- Review scope: `{substep | full branch}`

## Specification

- Acceptance criteria:
{acceptance_criteria}
- Plan steps: {plan_step_ids}, in `{story_doc}`.
- Contract: `{contract_path}`.
- Decisions already taken: `{decisions_path}`.
- Operational requirements: `{operations_path}`.
- Role checks: the `{repo.role}` reviewer section in `{roles_path}`.

## Gate results (already run by the orchestrator)

{gate_results}
