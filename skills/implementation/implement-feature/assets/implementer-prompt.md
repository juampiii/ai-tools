# Implementer task

Fill the placeholders and pass this text as the prompt of the `implementer` agent. Run
it with the repository worktree as its working directory. The rules and the report
format are in the agent definition (`agents/implementer.md`); do not repeat them here.

---

## Your task

- Repository: `{repo.id}` (role: `{repo.role}`), worktree at `{worktree_path}`
- Branch: `{branch}`
- Substep: `{substep.id}` · `{substep.title}`
- Expected outcome: `{substep.outcome}`
- Acceptance criteria:
{substep.acceptance_criteria}
- Editable paths: `{repo.scope or "the whole repository"}`

## Specification

- Plan steps covered: {plan_step_ids}, in `{story_doc}`. Read only those steps.
- Contract: `{contract_path}`. Follow it exactly.
- Decisions already taken: `{decisions_path}`. Respect them.
- Role guidance: the `{repo.role}` implementer section in `{roles_path}`.

## Fix round

Findings to fix, and only these (leave empty on the first round):

{findings_to_fix}
