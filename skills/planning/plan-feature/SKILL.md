---
name: plan-feature
description: Agree on a readable feature implementation plan through conversation, orient the user during implementation, and document the outcome while preserving the original plan. Use when preparing or closing stories, or reconstructing their decisions retrospectively. The workflow and template are reusable across projects.
---

# Plan a feature and document its delivery

The document helps the user understand the work and, months later, recall what was
decided, why, and what was done. Write for that person and adapt explanations to
their knowledge. Use the document language requested by the user or established by
the project; otherwise use the user's language. The supplied template and example
are in Spanish. Adapt their language when needed; English skill instructions do
not require English output.

## Location and resources

- Follow repository conventions. By default, use
  `docs/stories/<identifier>/README.md` from the repository root. If there is no
  identifier, agree on a name before creating a permanent folder; do not invent numbers.
  If the repository instructions, the folders that already exist and this default
  disagree, say so and agree on one location before you create the document.
- Branches. Write the plan on its own branch, `<story-branch>-plan`, cut from the story
  branch in a worktree outside the repository folder (default
  `../<repo>-worktrees/<id>-plan`). The story branch is created by
  [start-feature](../start-feature/SKILL.md), which also defines the names and the
  permission to push. If it does not exist, tell the user to run it first. If the story
  is still in an open refine pull request, ask the user to merge it first. Once it is
  merged, the local story branch must contain it (`refine-feature` updates it); if it is
  behind `origin/<story-branch>`, fast-forward it before cutting the plan branch. If the
  repository does not use story branches, write in the current checkout.
- Read [the template](assets/issue-plan.md) to build the document.
  Adapt the number of steps and omit optional sections that add no value.
- Consult [the fictional example](references/completed-example.md) when you need
  a sample of the expected detail or how to explain deviations.
- Keep the skill portable: do not assume an issue provider, programming language,
  infrastructure, or execution tool. Links and paths in the generated document
  must work from its destination location.

## 1. Define the plan through conversation

1. Read the work item and its document when available, local instructions, and relevant
   files. Find the tracker before you look for the item, as "Which tracker" in
   [start-feature](../start-feature/SKILL.md) says, and read it with the project
   connector when configured. Reuse decisions already agreed on in the conversation.
2. Clarify the problem, desired outcome, scope, and decisions that affect the approach.
   Present options and their rationale when a meaningful choice exists. Group pending
   questions; avoid asking about details you can infer.
3. Check the idea against what already exists and is deployed: how the application
   is built, deployed and configured today, and which of its behavior the change
   would alter. A change that makes an existing endpoint fail or the application
   refuse to start affects the running deployment even when deployment is out of
   scope. Put that impact in the context section and give it a step or an explicit
   exclusion with the owner of the follow-up.
   Check each proposal, and each thing you take for granted, against the rules that the
   domain already enforces, such as which states allow a change. When a rule leaves part
   of the proposal without use or contradicts it, say so and ask.
4. Propose an overview of steps with observable outcomes. Explain the technical
   concepts the user needs to assess the proposal.
5. Agree on the approach before implementing. If already agreed, proceed without
   asking for confirmation again. Creating the document does not authorize additional
   external actions, except the push and the pull request agreed for the story branch. Do not mark the plan as agreed while it carries a doubt that can
   be resolved now by asking or by reading the code; settle it first. Keep in the
   pending doubts only what depends on something discovered during the work, and name
   the step that will answer it.
   Before you save the plan, list every point that is still open: a decision you
   proposed or filled in yourself and the user has not explicitly confirmed (a default,
   a time zone, an extra endpoint, a narrowing of the story, where something is
   verified), a question you left unanswered, and a check you did not run. A point you
   took for granted counts as open until the user confirms it. Ask about all of them,
   grouped by topic and with a recommended option for each, and settle them before you
   save the plan. If the answers open new points, ask another round: more rounds are
   allowed, and an extra round costs far less than changing the implementation later.
   To keep the rounds finite: ask only about points whose answer could change the steps,
   the contracts, the data, the deployment or the acceptance criteria. Decide small
   details inside the agreed approach yourself and record them as routine choices, not as
   open points. Never ask the same thing twice, and when the user says to choose, choose
   the recommended option and record it as confirmed by the user.
6. Do not save the plan, commit it, push it or open its pull request while an open point
   remains, however small it looks. The only points that may stay are the pending doubts
   of step 5, which depend on something discovered during the work. For each, name the
   step that will answer it, and check that both possible answers leave the plan,
   contracts and cost of the other steps unchanged. If one answer would change them,
   it is an open point: settle it now. Before you save the plan, say that no open point
   remains, or list the ones that do and ask.
7. Save the plan using the template and record the agreement date. Mark as agreed
   only decisions the user confirmed; list any other as a proposal and go back to
   step 5. Never describe a plan as agreed in the document or in the pull request
   description when a decision in it was not confirmed. Leave the closing section
   pending. Commit the plan
   on the plan branch. If the user allowed it, push it and open a pull request against
   the story branch. The `story-writer` agent writes its description with the
   `pull-request` format, as `formats/README.md` describes, at the root of the
   repository that holds this skill (resolve the real path of the skill folder first). Give it the plan,
   the log and diff of the branch and the fact that only documents change and no tests were run. If `<real path of the skill folder>/../../../formats/README.md` cannot be read, tell the user and write the text yourself.
   Open it with the project connector when configured, as `connector/README.md` at the root of the repository that holds this skill
   describes. If that file cannot be read, use the other tools.
   This pull request is the review of the plan: do not merge it.
   Implementation starts after the user merges it.

Use two short paragraphs for the objective: problem and outcome; scope and expected
experience. Preserve important decisions and their rationale, including rejected
alternatives. Identify unresolved questions and the steps that depend on them.

Use matching identifiers and names in the table, diagram, and step descriptions.
Mermaid arrows represent dependencies; branches can progress in parallel only when
they do not depend on each other. Drawing parallel branches does not itself authorize
delegation or parallel execution.

### Define concrete steps

- Name each step with an action and its specific object or capability. Include the
  destination or system when it distinguishes the outcome. For example, use
  "Build and publish the API and migration images to GHCR" rather than
  "Prepare tests and publishing".
- Make the title understandable from the overview alone. Avoid interchangeable
  headings such as "Prepare the environment", "Connect the pieces", or "Validate
  everything" when the actual resource, connection, or behavior is known.
- Derive the step from its deliverable: what artifact will exist, what capability
  will work, or what uncertainty will be resolved? Name the principal outcome;
  keep prerequisites and supporting tasks inside the step. Tests required before
  image publication should not obscure the goal of making both images available.
- Use the overview columns for different purposes: the title identifies the action,
  "What we will do" describes the work, and "Expected outcome" states the observable
  end state. Acceptance criteria must demonstrate that end state rather than merely
  say that configuration or implementation is complete.
- Keep steps at a useful scale for the user: split independently verifiable outcomes
  when they have distinct dependencies; keep commands and routine subtasks in the
  description. Precision does not require one step per file or command.
- Be specific only where supported by the issue, repository, or agreed decisions.
  Mark unknown targets as unresolved and identify what will determine them; do not
  invent tools or architecture to make a title sound concrete.

## 2. Guide the user during implementation

- Before a phase, identify the corresponding step and explain its intended outcome.
  In progress updates, explain what was learned and what remains unresolved.
- Keep the agreed plan stable during implementation. Do not turn it into a command
  log or continually update every subtask in the document.
- When a significant deviation in scope, solution, or risk arises, explain its impact
  and agree on the change before executing dependent work. Routine choices within
  the agreed approach do not require new approval.
- When another agent resumes the story, read the document and compare it with the
  available code, PR, and evidence. The plan records intent; it does not prove which
  tasks were executed. Do not assume results or repeat sensitive operations.
- If the user explicitly requests a plan revision during the story, preserve an
  identified copy of the original version and date the revision; do not silently
  replace it.

## 3. Close or reconstruct the story

At the end, review the document once against the actual outcome. Preserve the original
plan and complete the closing section, validation, outstanding work, and technical
reference. If required work remains, describe the outcome as partial rather than closed.

When the story was delivered with `implement-feature`, take the evidence from the
story's `implementation/` folder: `decisions.md` (including its table of deviations),
`state.json`, `operations.md`, the pull requests and the deployment result. Do not
ask the user to repeat what they hold.

Map deviations to the original steps and explain their reasons. Distinguish verified
results, user-reported results, and unverified items. Link relevant evidence and do
not invent runs, decisions, or dates.

For retrospective analysis, state that the plan was reconstructed after the work and
integrate the relevant facts into a self-contained account. Separate known initial
decisions from later discoveries; express any uncertainty. Prefer durable references
such as issues, PRs, commits, files, and validation procedures. Do not narrate how
information reached the agent through chats, screenshots, or another session unless
the user explicitly asks for an evidence audit. Preserve verification limits by
describing what was and was not checked, rather than requiring readers to consult a chat.

The final reference should help locate files, configuration, logs, and operational
guides. Document secret names and purposes, never their values. Keep current operating
instructions in their dedicated guide and link to it to avoid duplication.

## Document review

Check that the user can explain the objective, step order, rationale for decisions,
and how the outcome will be demonstrated. Check that dependencies and identifiers
match and every step has an outcome and observable acceptance criteria. At closure,
ensure the changes can be understood without consulting the chat history.
Read the overview on its own: can the user tell what each step produces and where,
without opening its description? Replace generic titles and check that the principal
outcome matches the title, diagram, description, and acceptance criteria.
