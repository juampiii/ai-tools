# Reviewer task

Fill the placeholders and pass this text as the prompt of the `reviewer` agent. Never
include the implementer's report, reasoning or conversation. Pass only what is listed
here. The rules and the report format are in the agent definition
(`agents/reviewer.md`); do not repeat them here.

---

## What you review

- Repository: `{repo.id}` (role: `{repo.role}`), worktree at `{worktree_path}`
- Commit range: `{base_sha}..{head_sha}`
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
