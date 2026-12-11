# Refine-feature: LangGraph graph vs skill

Status: measured twice. Branch: `feature/devflow-refine-feature-graph`. Date: 2026-12-11.

This report compares two ways of running the business refinement of a story: the
`refine-feature` skill used through Claude Code, and the `refine-feature` graph of
DevFlow (see [the proposal](refine-feature-graph-proposal.md)). Everything needed to
repeat it is in [`benchmarks/refine_feature/`](../benchmarks/refine_feature/README.md).

Three variants appear in the tables:

- `skill`: the skill through `claude -p`.
- `graph`: the first version of the graph (first measurement).
- `graph-v2`: the graph after fixing the four defects that the first measurement found.

## Summary

- **Cost.** The graph is clearly cheaper than the skill, and the gap grows with the
  complexity of the story. With the corrected graph (`graph-v2`): 38 % cheaper on the
  simple scenario, 42 % on the normal one and 54 % on the complex one. The cost of the
  graph stays between 0.13 and 0.20 USD; the cost of the skill goes from 0.21 to 0.44 USD,
  because every turn carries the whole conversation and the fixed context of Claude Code.
- **Closing.** `graph-v2` closed 9 of 9 runs, `graph` 6 of 6 and the skill 5 of 6.
- **Quality, by scenario.** Against the skill, `graph-v2` covered more of the confirmed
  facts on the normal scenario (96 % against 89 %), about the same on the simple one (90 %
  against 93 %) and clearly fewer on the complex one (67 % against 85 %). On the complex
  scenario it also invented one rule per story on average, where the skill invented none.
  Clarity, testability and completeness were similar (about 4 out of 5).
- **What the fixes did.** The first version missed many facts on the normal scenario (61 %).
  After the fixes it covers 96 %. The disclaimers disappeared from the decisions. The
  complex scenario got worse (81 % to 67 %), with only three runs and a wide spread (54 %
  to 85 %), so I do not treat that change as certain.
- **Conclusion.** The graph is a real saving of cost, and the saving is largest where the
  skill is weakest (long refinements). It matches the skill in quality on simple and normal
  stories. On a complex story it closes too early and misses facts, so the skill is still
  the better tool there. See "A weakness the second measurement found".

## What was compared

| | Skill | Graph |
| --- | --- | --- |
| How it runs | `claude -p` with `/refine-feature`, one conversation resumed turn by turn (Sonnet) | `devflow` graph, one `claude -p` call per node (Sonnet for round, checklist and story; Haiku to read replies) |
| Context per call | The whole conversation, the skill (about 260 lines), tools, skills and memory of Claude Code | A short prompt with the rules, the context and the state of the refinement |
| Rules that must not fail | Written in the skill, followed by the model | In code (an "ok" confirms only the current proposals, a rejection never confirms, "out of scope" is an exclusion, the model cannot say "ready" with missing points) |
| Who closes | The model decides when the story is ready | The checklist is a proposal; the user confirms the close |
| Persistence | Files written by the model | The graph writes `refinement.md` after each round and `story.en.md` when closed |

Both use the subscription through the Claude CLI, never the API.

### Scenarios

Each one has a tracker extract (`context.md`) and the facts that the simulated product
owner knows (`facts.md`). When a question is not covered by the facts, the product owner
answers that it is out of scope for now.

| Level | Work item | Facts | Why |
| --- | --- | --- | --- |
| Simple | #101 Mark a recipe as favourite | 7 | One capability, few rules. |
| Normal | #39 Generate a shopping list from the weekly menu | 9 | Rules about quantities, units, regeneration and the boundary with a sibling story. |
| Complex | #102 Invite people to the household and manage their access | 13 | Roles, invitation lifecycle, limits, leaving and removal, ownership transfer. |

Runs per cell: 2 for `skill` and `graph`, 3 for `graph-v2`. Up to three ran at the same time.

### Measures

- **Cost** is the `total_cost_usd` that the CLI reports, at list price. It is not what the
  subscription spends, but it is comparable between variants. For the skill it is the last
  value of the resumed session (it is cumulative).
- **Tokens** are input (cache creation and reads included) plus output. The input of the
  skill is mostly cached reads, so tokens overstate its real cost; cost is the fairer
  measure.
- **Quality** is scored by a judge (Sonnet) that reads each final story without knowing
  which variant wrote it. It marks which confirmed facts the story states, lists every
  rule not supported by the context or the facts ("invented"), and scores clarity,
  testability and completeness from 1 to 5.
- The product owner is simulated by Haiku from the facts. It is not counted in the cost.

## Results

Averages per scenario and variant:

| Scenario | Variant | Runs | Closed | Avg cost ($) | Avg seconds | Avg in+out tokens | Avg facts covered | Avg invented |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 2 | 2/2 | 0.168 | 108 | 45972 | 100% | 0.0 |
| simple | graph-v2 | 3 | 3/3 | 0.130 | 92 | 38426 | 90% | 0.3 |
| simple | skill | 2 | 2/2 | 0.209 | 78 | 345870 | 93% | 2.0 |
| normal | graph | 2 | 2/2 | 0.201 | 128 | 51834 | 61% | 0.5 |
| normal | graph-v2 | 3 | 3/3 | 0.177 | 121 | 49557 | 96% | 0.7 |
| normal | skill | 2 | 2/2 | 0.307 | 147 | 537832 | 89% | 0.0 |
| complex | graph | 2 | 2/2 | 0.194 | 122 | 52938 | 81% | 0.0 |
| complex | graph-v2 | 3 | 3/3 | 0.202 | 139 | 56695 | 67% | 1.0 |
| complex | skill | 2 | 1/2 | 0.437 | 216 | 793207 | 85% | 0.0 |

Every run:

| Scenario | Variant | Run | Closed | Interactions | Calls | Seconds | In tokens | Out tokens | Cost ($) | Facts | Invented | Clarity | Testable | Complete |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 1 | yes | 4 | 9 | 123.8 | 40453 | 11128 | 0.1909 | 7/7 | 0 | 4 | 4 | 4 |
| simple | graph | 2 | yes | 3 | 8 | 92.0 | 32028 | 8336 | 0.1452 | 7/7 | 0 | 5 | 4 | 4 |
| simple | graph-v2 | 1 | yes | 2 | 5 | 66.3 | 20321 | 4584 | 0.0881 | 7/7 | 1 | 4 | 4 | 4 |
| simple | graph-v2 | 2 | yes | 3 | 8 | 87.9 | 33404 | 7041 | 0.1341 | 5/7 | 0 | 4 | 4 | 3 |
| simple | graph-v2 | 3 | yes | 4 | 9 | 122.7 | 40292 | 9637 | 0.1666 | 7/7 | 0 | 5 | 4 | 5 |
| simple | skill | 1 | yes | 1 | 2 | 68.2 | 266466 | 6629 | 0.1836 | 7/7 | 2 | 5 | 5 | 5 |
| simple | skill | 2 | yes | 2 | 3 | 86.8 | 410266 | 8378 | 0.2334 | 6/7 | 2 | 4 | 4 | 4 |
| normal | graph | 1 | yes | 4 | 9 | 143.7 | 43103 | 13416 | 0.2248 | 5/9 | 0 | 4 | 4 | 3 |
| normal | graph | 2 | yes | 3 | 8 | 112.2 | 36174 | 10975 | 0.1778 | 6/9 | 1 | 4 | 4 | 4 |
| normal | graph-v2 | 1 | yes | 2 | 7 | 113.0 | 34163 | 10481 | 0.1641 | 9/9 | 0 | 5 | 5 | 5 |
| normal | graph-v2 | 2 | yes | 2 | 7 | 105.1 | 34985 | 10721 | 0.1603 | 9/9 | 0 | 5 | 5 | 5 |
| normal | graph-v2 | 3 | yes | 3 | 8 | 143.7 | 44365 | 13957 | 0.2073 | 8/9 | 2 | 4 | 4 | 4 |
| normal | skill | 1 | yes | 2 | 3 | 137.9 | 560888 | 13012 | 0.3053 | 8/9 | 0 | 4 | 5 | 4 |
| normal | skill | 2 | yes | 3 | 4 | 156.9 | 485963 | 15800 | 0.3083 | 8/9 | 0 | 4 | 4 | 4 |
| complex | graph | 1 | yes | 3 | 8 | 136.6 | 45965 | 14113 | 0.2211 | 11/13 | 0 | 4 | 4 | 4 |
| complex | graph | 2 | yes | 3 | 9 | 108.1 | 35013 | 10786 | 0.1666 | 10/13 | 0 | 4 | 4 | 4 |
| complex | graph-v2 | 1 | yes | 2 | 7 | 128.2 | 35022 | 12399 | 0.175 | 7/13 | 2 | 4 | 3 | 4 |
| complex | graph-v2 | 2 | yes | 2 | 7 | 117.1 | 36092 | 11534 | 0.1732 | 11/13 | 1 | 4 | 4 | 4 |
| complex | graph-v2 | 3 | yes | 4 | 11 | 173.1 | 59526 | 15512 | 0.2586 | 8/13 | 0 | 4 | 3 | 3 |
| complex | skill | 1 | no | 6 | 6 | 235.7 | 870525 | 23408 | 0.5025 | 11/13 | 0 | 4 | 4 | 4 |
| complex | skill | 2 | yes | 4 | 5 | 195.6 | 674284 | 18197 | 0.3724 | 11/13 | 0 | 4 | 4 | 4 |

## Defects of the first version and what happened

| Defect | Fix | Evidence |
| --- | --- | --- |
| The model wrote "only a proposal, to be confirmed" inside proposals, and an "ok" copied it into the confirmed decisions | The prompt forbids it and the code removes those sentences from every proposal | 1 of 6 progress files of the first version had it; 0 of 9 of `graph-v2` |
| A question that was already confirmed was asked again in the next round | A net in code drops near-duplicate questions; the main cause was the disclaimer above, which made the model think the decision was not confirmed | Covered by unit tests only. The runs did not count repeats, and the net does not catch paraphrases (the original case scores 0.6 on the similarity test, below the 0.8 threshold) |
| `refinement.md` stayed stale after closing | Closing saves it again as "Ready for technical planning" | 9 of 9 `graph-v2` runs; none of the first version |
| Edge cases were asked before the basics, so facts never reached the story | The prompt asks for role, capability, benefit and scope first, and the round number is given | Normal scenario: 61 % to 96 % of facts. No improvement on the complex scenario |

## A weakness the second measurement found

On the complex scenario `graph-v2` closed after two to four interactions and left
several confirmed facts out (the owner and member roles, one household per person, the
rejection of addresses that already belong to another household, the success criterion).
Two causes are likely, and neither was verified:

- The checklist judges only what is already decided, so it cannot know what was never asked.
  A story with a decided role, capability, rules and criteria looks ready even if the
  business has more rules.
- Each round asks at most five questions, and the simulated product owner only answers what
  is asked.

Possible fixes, not done: ask the model, before closing, for the business areas it has not
covered, or give the user the list of what was confirmed and let them add points before
the close.

## Limits

- Two or three runs per cell. A difference of one fact or one invention is within the noise,
  and the complex scenario of `graph-v2` ranged from 54 % to 85 %.
- The product owner and the judge are language models. The judge belongs to the same
  family as every variant, and it was not checked against a human reviewer.
- The tracker is a text extract; real tracker reading, branches and pull requests were not
  part of the comparison. The skill had no shell access in these runs, so it could not do
  them either.
- The skill ran from an empty folder with the user-level skills and memory of this
  machine, which is how it would run in a real session but includes that fixed context.
- The questions asked in each run were not kept, so some explanations above are about
  causes I inferred from the final documents.
- Costs are at list price and depend on the models of the day.

## Recommendation

1. Keep the skill as the reference for the process, and use it for complex stories.
2. Use the graph for simple and normal stories, where it costs 40 % less and matches the
   skill in quality, and when the refinement must pause for days (this needs a persistent
   checkpointer, which the graph does not have yet).
3. Before relying on the graph for complex stories, handle the early close described above
   and repeat the benchmark with more runs per cell.
