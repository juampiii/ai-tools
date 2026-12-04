# Implementer task

Fill the placeholders and pass this text as the prompt of the `story-implementer` agent. Run
it with the repository worktree as its working directory. The rules and the report
format are in the agent definition (`agents/story-implementer.md`); do not repeat them here.

Give every file as an absolute path; the records are in the story worktree. Remove the
"Fix round" section on the first round. To fix findings of a full-branch review or of
integration, use the story as the substep and the affected criteria as its criteria.
The commit suffix follows the convention of the repository's recent commits. Pending
changes are the `uncommitted` paths of an earlier report of this substep, or what an
interrupted run of it left in the worktree.

---

## Your task

- Repository: `{repo.id}` (role: `{repo.role}`), worktree at `{worktree_path}`
- Branch: `{branch}`
- Substep: `{substep.id}` · `{substep.title}`
- Expected outcome: `{substep.outcome}`
- Acceptance criteria:
{substep.acceptance_criteria}
- Editable paths: `{repo.scope or "the whole repository"}`
- Pending changes from an earlier run of this substep: `{pending_changes or "none"}`
- Commit suffix: `{commit_suffix or "none"}` (for example `(#34)`)

## Specification

- Plan steps covered: {plan_step_ids}, in `{story_doc}`. Read only those steps.
- Contract: `{contract_path}`. Follow it exactly.
- Decisions already taken: `{decisions_path}`. Respect them.
- Role guidance: the `{repo.role}` implementer section in `{roles_path}`.

## Fix round

Findings to fix, and only these:

{findings_to_fix}
