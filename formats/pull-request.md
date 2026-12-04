# Pull request description

## Audience

The person who reviews the change and decides whether to merge it.

## Context needed

- Required: what the change is for (story, plan steps or request), what changed (diff or
  list of changed files with the commits) and the verification done with its result,
  or the statement that nothing was run.
- Required when they exist: the plan, the decisions taken without the user and the
  operational requirements.
- Optional: deviations from the plan, links to related pull requests and to the card.

## Sections

1. What changed and why. Always. Include the plan steps it covers when there is a plan.
2. Decisions taken without the user. Only when there are some.
3. Verification: what was checked with its evidence, and what was not verified. Always.
4. Before merging: what must be configured or done. Only when there is something.
5. Related pull requests and card. Only when there are links.

## Rules

- Title: at most 70 characters, following the commit convention of the repository when
  the context shows it.
- Describe the change, not the process that produced it, as it stands when the pull
  request is opened.
- When there are many decisions, list those a reviewer could want to change, say that
  there are more and where they are recorded. Never drop an item to do before merging.
- Short paragraphs and lists. Do not repeat the diff file by file.
