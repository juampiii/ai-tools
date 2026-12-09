---
name: refine-feature
description: Refine a feature idea or a work item that has little more than a title ("I want to be able to create a recipe...", "refine PBI 35") into a user story that is ready for development, by gathering context from the tracker (parent epic, wiki, project) and asking business questions. Resumes an existing story document, saves the refinement under the work item number and delivers Markdown that it can publish to the work item after confirmation, or that the user pastes. Does not design or implement the technical solution. Use when the user wants to define, refine or create a feature, user story, PBI or ticket. The user may write in Spanish.
---

# Refine a feature into a user story

Turn a feature idea or loose notes into a clear story that can be checked from the
business side and is ready for the technical planning that follows. Aim for one
story per feature. Act as a Product Owner: never invent what is missing, ask for it.

## Language

These instructions are in English. Talk to the user in the language they
write in. Write the story in English unless the user asks for another language, and
do not ask which language to use. Translate the template headings and status values
into the language of the story. When you
resume a document, keep its language unless the user asks to change it, and
recognize its status values in either language. To get a story in another language,
save a translation as a new file instead of replacing the original (see Where to save).

## Limits

- Sources of business information: what the user provides, the document being
  resumed, and the tracker context described in "Gather context" (the work item, its
  parent epic and, when needed, the wiki and project). Do not infer business rules
  from code, repository documentation or other stories. Context from the tracker
  informs the questions and the proposals; it is never a confirmed rule until the
  user confirms it. You can locate `docs/stories/`, list its folders and read the
  selected document.
- Tracker access is read-only, with one exception: the story description, published on
  delivery after the user confirms it. Never create or edit other work items, comments,
  wiki pages or content.
- Nothing technical: no endpoints, entities, database, architecture or estimates.
  That belongs to the technical planning.
- Do not call a story ready while it has blocking business decisions that are not
  confirmed.

## Story branch and refine branch

The story branch is created by [start-feature](../start-feature/SKILL.md), before this
skill. Find it by the identifier (`git branch -a --list "*/<id>-*"`). If it does not
exist, tell the user to run `start-feature` first. Do not create it here.

Write the story on its own refine branch, `<story-branch>-refine`, cut from the story
branch in a worktree (see "Names and worktrees" in `start-feature`):
`git worktree add ../<repo>-worktrees/<id>-refine -b <story-branch>-refine <story-branch>`.
The pull request of this branch is the review of the story. The permission to push and
open pull requests was asked in `start-feature`; ask again if you do not know it.

If the repository does not use story branches (the user says so), skip this section and
save in the current checkout.

## Where to save

- In `docs/stories/` of the refine worktree, from its Git root even if the session
  starts in a subfolder. If you cannot find the root, ask. Create the folder if it is
  missing.
- The folder is named after the work item identifier (the Azure DevOps work item ID or
  the GitHub issue number), never after the title: `docs/stories/<id>/`. This is the
  same identifier that `plan-feature` and `implement-feature` use, so all documents of
  a story live together. Each language has one file, `story.<lang>.md`, for example
  `docs/stories/35/story.es.md`. `<lang>` is the two-letter language code. The
  progress of the story is the `**Status:**` field of each file. Do not create
  `README.md`; it belongs to `plan-feature`.
- Get the identifier from the user's request, the work item link or the document you
  resume. If there is none, ask for it. Only when the user confirms that the story has
  no work item yet, use a short slug (lowercase, English, no accents, hyphens) and tell
  the user to rename the folder to the identifier once the work item exists. Never
  invent a number.
- Save the story in the language it is written. Create a file in another language only
  when the user asks. It is a translation of the same story, with the same status.
  When you change a story that has other language files, tell the user that they are
  out of date. Do not translate them unless the user asks.
- Link other stories with a relative path to the same language, for example
  `../34/story.es.md`.
- Before creating a folder, check whether it exists. If it holds the story you are
  resuming, update it. If it holds something else, ask. Do not overwrite a story you
  are not resuming.
- If writing fails, do not say you saved it. Keep the content in the chat and explain
  what is missing to save it.

## Gather context

The work item usually arrives with only a title, so do not start by interrogating the
user about what the tracker already says. Before the first round, read what exists.
Read cards and wiki pages with the project connector, as `connector/README.md` at the
root of the repository that holds this skill describes; use the tools named below for
what it does not cover or when it is not configured.
If that file cannot be read, use the other tools.

1. **The work item.** First find the tracker, as "Which tracker" in
   [start-feature](../start-feature/SKILL.md) says. Fetch the item by its identifier: title, description, acceptance
   criteria, comments, tags, and links to a parent and related items. Without the
   connector, use the Azure DevOps MCP tools for Azure DevOps and `gh issue view` for
   GitHub. If the tools are missing or fail, say so and continue with what the user provides.
2. **The parent epic (or feature).** Follow the parent link and read its title,
   description, goals and acceptance criteria. Use it to understand the business
   goal, the audience and the boundaries of the wider initiative. Read the sibling
   items only by title, to see what the other stories cover and avoid overlap.
3. **The wiki and the project, only if the above leaves business gaps.** Search the
   wiki for pages about the domain terms in the title and the epic (glossary, product
   vision, business rules, existing processes). Check the project and its
   configuration only for business context such as the team, areas and iterations.
   Do not browse widely; stop when you can ask informed questions.
4. **Use it.** Build the summary and the proposals from what you found, and say where
   each piece comes from (for example "from the epic" or "from the wiki page X").
   Treat it as input, not as a decision. Anything found stays a pending proposal until
   the user confirms it. If sources contradict each other, ask. Do not copy technical
   details from these sources into the story.

## Phase 1: Refine

1. **Start.** Identify the work item and read the document `docs/stories/<id>/` if it
   exists. If the user names a document, read it. If there is no identifier, ask for
   it (see Where to save). When resuming, read the story in the language the user
   writes or asks for. Never use another story's content to ask questions or propose
   rules.
2. **Context.** Run "Gather context" for a new story, and also when resuming if the
   work item or the epic may have changed. Then set up the story branch and the
   refine worktree (see "Story branch and refine branch") before the first round.
3. **Summary.** Explain in two or three sentences what you understood, including what
   came from the tracker. When resuming, recall the confirmed decisions, the pending
   proposals and the open questions.
4. **Round of questions.** Ask up to five questions, only the necessary ones, ordered
   by impact. Cover role, capability, benefit, scope and business rules. Also cover
   the happy path, errors and edge cases when they apply, without inventing
   scenarios. Do not repeat decisions that are already resolved.
5. **Proposals.** When there is enough basis, add a proposed answer to each question,
   marked **pending confirmation**, so the user can reply "ok". If there is no basis,
   ask without inventing. Never present a proposal or an example as a rule.
6. **What each reply confirms.** An "ok" (or its equivalent in the user's language)
   confirms only the explicit proposals of the current round. A partial reply
   confirms only what it answers and the rest stays pending. An order to stop
   confirms nothing.
7. **Contradictions.** If a reply contradicts a previous decision and does not clearly
   ask for a change, ask which one wins. Until then, it is a blocking question and
   you do not replace the earlier decision.
8. **Save.** Write the document after the first round and update it after each
   round, before waiting for the reply. Keep confirmed decisions, pending proposals
   and open questions apart, and mark which ones block. Identify the proposals of the
   current round so an "ok" can be read when the story is resumed. Remove what was
   discarded and check that rules and criteria reflect the same decisions.
9. **Size.** Aim for one story. If the feature is too big for one, propose
   deliveries with independent value and ask the user to confirm the split before
   going on. Refine the confirmed stories one at a time, each in its own folder. Do not
   create a story the user has not confirmed. Keep what is confirmed in common and
   the questions of each story.
10. **Repeat** until the checklist is met or the user wants to stop.

## Checklist: ready for technical planning

- The role that benefits, the capability and the business value are clear.
- The business rules are defined and confirmed.
- There are criteria for the happy path, errors and edge cases that apply.
- Each criterion describes an observable result and does not impose how it is built.
- What is out of scope is explicit.
- No blocking business decision is left. A question or proposal is blocking if it
  could change who can do what, the benefit, the scope, the rules or the acceptable
  result. A purely technical question is noted as non-blocking and solved during
  planning.
- INVEST as a guide, without replacing the team's judgment: independent, negotiable,
  valuable, estimable (there is enough information to size it; do not estimate it
  yourself), small and testable. Do not assign points or time.

## Document template

In a story that needs refinement, mark unknown data as pending. In a ready story,
leave no unresolved markers. Include dependencies only when they apply.

```markdown
# <Title>

**Work item:** <identifier and link>
**Status:** Needs refinement / Ready for technical planning

## User story

As a <role>, I want <capability>, so that <benefit>.

## Context and problem

<Current situation and expected result, as provided by the user or found in the epic, wiki or project, naming the source.>

## Business rules

<Confirmed rules only. Unconfirmed proposals are not requirements.>

## Acceptance criteria

<Omit the groups that do not apply.>

### Happy path

- Given <initial situation>, when <action>, then <observable result>.

### Errors

- <What happens on a failure that affects the business.>

### Edge cases

- <Extreme situation and expected result.>

## Out of scope

<Confirmed exclusions. New ones are recorded as proposals.>

## Confirmed decisions

- <Decision and reason when known.>

## Pending proposals

<Numbered proposals, marking those of the current round, or "None".>

## Open questions

<Unresolved questions, saying whether they block closing and why, or "None".>

## Dependencies

<Only when they apply: the dependency and its effect on the story.>
```

## Phase 2: Deliver

- **Ready story.** Update the content and set the status to "Ready for technical
  planning".
- **The user stops with blockers.** Leave the status as "Needs refinement" and
  highlight the decisions that prevent closing. If the user asks to finish anyway,
  do not mark the story as ready.
- **A ready story is reopened.** If blockers appear, set it back to "Needs
  refinement". If not, update the same file.
- **Pull request.** When you deliver or pause, commit the story on the refine branch
  following the repository's commit rules. If the user allowed it, push the branch and
  open a pull request against the story branch (`gh pr create --base <story-branch>`
  for GitHub, `az repos pr create --target-branch <story-branch>` for Azure DevOps).
  The `story-writer` agent writes its description with the `pull-request` format, as
  `formats/README.md` describes, at the root of the repository that holds this skill
  (resolve the real path of the skill folder first). Give it the story document,
  the log and diff of the branch and the fact that only documents change and no tests were run. If `<real path of the skill folder>/../../../formats/README.md` cannot be read, tell the user and write the text yourself.
  Open it with the connector when configured.
  This pull request is the review of the story: do not merge it. Planning starts after
  the user merges it. If you cannot open it, give the branch name and say why.
- **After the merge.** When the user says the pull request is merged, bring the local
  story branch up to date so that `plan-feature` cuts its branch from the refined story
  and does not have to go to the remote. Without switching branches in the user's
  checkout: `git fetch origin <story-branch>:<story-branch>` (fast-forward only). If the
  branch is checked out in a worktree, run `git merge --ff-only origin/<story-branch>`
  there after `git fetch origin`. If it cannot fast-forward, say so and do not force it.
  Then offer to remove the refine worktree and branch.
- **Publish the description.** When the story is ready and the connector has a tracker,
  offer to set the work item description from the story file (`update-description`,
  with `bodyFile`). Run `prepare`, show its whole output, including the item it will
  overwrite, and publish only after the user agrees. Without a yes, or without the
  connector, the user pastes it.
- **What to show.** During the rounds, the summary, the questions and the document
  location are enough. In the final delivery or when pausing, give the path and
  status and show the full document in a single `markdown` code block, ready to copy.
