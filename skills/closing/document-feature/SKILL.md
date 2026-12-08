---
name: document-feature
description: Document a delivered story from the evidence of its run. Fills the closing of the plan (final result, deviations, validation, pending work, technical reference) without editing the agreed plan, fixes the guides that the change made stale, drafts the durable documentation (draft-docs), and updates the tracker (comments, state, follow-up items, epic) after one confirmation. Use after a story is merged and verified, when implement-feature reaches its wrap-up phase, or when the user asks to close or document a story. The user may write in Spanish.
---

# Document a delivered story

The document must let the user, months later, recall what was decided, what was done and
what is still open, without opening the chat. Build it from evidence that already
exists, and ask the user only for what only they know.

The closing rules of [plan-feature](../../planning/plan-feature/SKILL.md) (section 3,
"Close or reconstruct the story") and its template apply here. This skill gathers the
evidence and does the surrounding work; it does not redefine the closing.

## Language

Talk to the user in the language they write in. Write the closing in the language of
the plan, and in both files when the story has two (for example `README.md` and
`README.es.md`). Follow the user's global rules about commit messages and pull request
text.

## Inputs

- The story folder: the plan, `implementation/state.json`, `decisions.md` (with its
  table of deviations), `operations.md`, `contract.md`.
- The pull requests of the story (descriptions, review comments, CI result) and the
  result of `verify-release` in `state.json` (`wrap_up.verify_release`).
- The repository's guides and the tracker.

## 1. Gather the evidence

Read the sources above. Do not ask the user for anything that is in them. Separate:

- **Verified**: you saw the output, or the evidence is linked (CI result, deployment
  result, the checks of `verify-release`).
- **Reported by the user**: they told you; say so.
- **Not verified**: say so, with the reason.

Never invent runs, decisions or dates. Never describe how the information reached you.

## 2. Close the plan

Follow plan-feature section 3 and fill the closing sections of the plan document:

- Final result, with the date.
- Changes from the plan, copied from the deviations table of `decisions.md` and mapped
  to the plan steps with their reasons. Do not edit the agreed plan.
- Validation done, with what was and was not verified.
- Pending work and limits: accepted limits from the reviews and from `decisions.md`,
  open items, and the follow-up work with the tracker item that owns it.
- Final technical reference: files, settings and secrets by name and purpose (never
  values), endpoints, tables, and links to the current guides. Do not copy guides.
- The header status: partial if required work remains (for example the deployment is not
  verified); closed only when the criteria of the story are met.

## 3. Fix what the change made stale

Search the repository guides for statements that the change made false: behavior of
endpoints, commands to start or check the application, configuration, setup steps.
Use the items of `operations.md` and the diff of the merged pull requests as the
starting point. Apply small corrections that the change clearly demands. For anything
larger or uncertain, list it in the closing as pending work instead of rewriting a
guide. Add to a guide a lesson from the deployment only if it was missing and a
reader would hit it again.

## 4. Draft the durable documentation

Run the [draft-docs](../../utilities/draft-docs/SKILL.md) skill as a step of its own,
also when the run already wrote an ADR or a guide; if the client does not offer it, read
that file and follow it. Show its candidates and wait for the user's choice before the
table of section 5. The step is done when the chosen drafts are in `docs-drafts/` and
`wrap_up.docs` is written, or when it records that nothing needs a document.

It proposes the ADRs, functional pages,
operational pages and stale pages that the story needs, and drafts the ones the user
chooses in `docs-drafts/` of the story folder. It publishes nothing here: its wiki
publications go in the table of section 5, and its files for a repository folder go in
the pull request of section 6. Its publishing rules (ADR status, open `TODO`s, parent and
list pages) apply to both.

## 5. Update the tracker

The `story-writer` agent writes the texts: comments with the `card-comment` format,
follow-up items with `new-card`, as `formats/README.md`
describes, at the root of the repository that holds this skill (resolve the real path of
the skill folder first). Short changes without prose, such as a state change or a link,
need no writer. Wiki pages come from the drafts of section 4: add one row for each, with
its target path and, for an update, what it removes. If `<real path of the skill folder>/../../../formats/README.md` cannot be read, tell the user and write the text yourself.

Prepare a table of every write you propose, with the exact text and the target: a
comment on the story with the pull requests and limits, the state change, comments on
the items that depend on this one or that receive inputs, follow-up items for pending
work (title and parent), and a summary on the epic. Let the user change any row.

Read the tracker and the wiki, and perform the writes, with the project connector, as
`connector/README.md` at the root of the repository that holds this skill describes. Put
the writes of the table in one operations file, run `prepare`, and show its output with
the table. Ask for one confirmation after that, and run `publish` only then. Before you
create an item, check that the pending work does not already have one. A page read with
the connector has `| ` before each line: remove it before you use the text, and
remove the `<U+...>` markers that stand for invisible characters. If
`connector/README.md` cannot be read, use the other tools.

When the connector is not configured or does not support a write, take it out of the
operations file and use the tracker tools that the session offers (an Azure DevOps
connector, `gh` for GitHub issues), after one confirmation of those rows. Check that
links and parents were set, because creating an item does not always link it. Report the
links.

If no tracker tool is available, write `implementation/tracker-updates.md` with the text
of each update and tell the user to paste it. Write to a wiki only the drafts of
section 4, and only with the same confirmation.

## 6. Deliver the documents

If the user allowed it at intake, or when you ask, commit the documentation on its own
branch, push it and open a small pull request against the base branch of the repository, not the story
branch, which is already merged. Its description is written by `story-writer` with the
`pull-request` format from the changed documents,
the log and diff of the branch and the fact that only documents change and no tests were run. Do not merge it.
If the files are already tracked on a branch with other work, use that branch.

In the wrap-up of `implement-feature`, deliver after `clean-feature`, so that one pull
request holds the closing and the record of the cleanup.
Write the records of section 7 before that commit, and do not open a second pull request
only to add its link to them.

## 7. Record

Write `wrap_up.document` in `state.json`: the files changed, the pull request, the
tracker items written and the follow-up items created.

## Rules

- Never edit the agreed plan sections.
- Never put secret values in any document.
- No tracker write without the confirmation of the table.
- Do not widen the scope: a guide that needs a rewrite becomes a follow-up item.
- If the evidence contradicts the story (for example a criterion was not met), say so in
  the closing and mark the result as partial.
