# refine-feature graph

A LangGraph version of the business refinement done by the `refine-feature` skill. It asks the
product owner in rounds, with proposals, and writes a user story. It calls Claude through
`claude -p` with the subscription login, not the API.

```
uv run refine-feature <work-item-id> [-t ado|github] [--context-file FILE]
                      [--language Spanish] [--overwrite] [--stories-dir docs/stories]
```

## Flow

`read_context` → `round` → `save_progress` → `human_reply` → `apply` → `checklist` →
`confirm_close` → `compose`. The checklist sends the flow back to `round` while the story has
gaps, up to six rounds.

The rules live in code, not in the prompt: an "ok" confirms only the proposals of the round, a
rejection never confirms, "out of scope" is an exclusion, an answer does not replace an earlier
decision without asking, and the story is not "ready" while the checklist finds gaps.

## Compared with the skill

Six scenarios not used to write the graph, three runs each, with a simulated product owner and
a blind judge (December 2026):

| | Graph | Skill |
| --- | --- | --- |
| Ready stories | 11 of 18 | 10 of 18 |
| Coverage of the product owner facts | 0.90 | 0.88 |
| Invented rules per story | 0.8 | 1.4 |
| Cost per story (USD) | 0.27 | 0.40 |

The graph is at least on a par in the content of the stories. Read it with care: the product
owner is a model, the sample is small, and it made unsupported statements only in the skill
runs, which may count against the skill.

For daily work the skill is still the better choice: it resumes a refinement, reads the wiki,
creates the story branch and opens the pull request.

## What was learned

- The models are not the difference: both use Sonnet.
- The checklist decides how long a refinement takes. Blocking only on serious gaps closed more
  stories (16 of 18) but collected fewer facts (0.83), so it was discarded.
- The parent epic and sibling titles made no measurable difference, with very short epics.

## Limits

- No persistent checkpointer: a stopped refinement cannot be resumed.
- A blocking question that the model does not ask again in the next round is dropped.
- Pending non-blocking proposals are not listed in the final story.
- The Azure DevOps context read is tested with fake HTTP responses only.

The benchmark scripts, scenarios and raw results are not in the repository.
