# Refine-feature: LangGraph graph vs skill

Status: measured five times. Branch: `feature/devflow-refine-feature-graph`. Date: 2026-12-11.

This report compares two ways of running the business refinement of a story: the
`refine-feature` skill used through Claude Code, and the `refine-feature` graph of
DevFlow (see [the proposal](refine-feature-graph-proposal.md)). Everything needed to
repeat it is in [`benchmarks/refine_feature/`](../benchmarks/refine_feature/README.md).

Variants that appear in the tables:

- `skill`: the skill through `claude -p`.
- `graph`: first version of the graph.
- `graph-v2`: after fixing the four defects of the first measurement.
- `graph-v3`: the checklist reviews nine business areas instead of judging only what is decided.
- `graph-v4`: when there is nothing new to ask, the graph offers to close with the gaps as
  open questions; a round can ask up to eight questions.
- `graph-v5`: the story is validated in code and asked again once if the model returns junk.
  This is the current version.

## Summary

- **Cost.** The current graph (`graph-v5`) is 37 %, 47 % and 48 % cheaper than the skill on
  the simple, normal and complex scenarios (0.13, 0.16 and 0.23 USD against 0.21, 0.31 and
  0.44 USD). The skill pays for the whole conversation and the fixed context of Claude Code
  on every turn.
- **Coverage of the confirmed facts.** `graph-v5` covers 100 %, 93 % and 92 % (simple,
  normal, complex). The skill covers 93 %, 89 % and 85 %. The goal was 9x % on the three
  levels, and it is met in this measurement.
- **Closing.** `graph-v5` closed 9 of 9 runs; `graph-v4` also 9 of 9. The skill closed 5 of 6.
- **Invented rules.** The graph still adds about 0.7 to 1 rule per story on the normal and
  complex scenarios (the skill adds none there, and two on the simple one). I did not check
  whether they come from proposals that the simulated product owner confirmed with "ok".
- **Other qualities.** Clarity, testability and completeness are about 4 out of 5 for
  `graph-v5` and for the skill (4.3, 4.0 and 4.1 against 4.2, 4.3 and 4.2).
- **What moved the number.** Two changes: asking the basics first and removing the
  disclaimers (first fix round, normal scenario 61 % to 96 %), and reviewing business areas
  before closing (complex scenario 67 % to 85-92 %). The rest was noise and one bug.
- **Conclusion.** With these changes the graph is cheaper than the skill and as good or
  better on coverage in the three scenarios. The evidence is three runs per cell; see the
  limits before relying on it.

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

Runs per cell: 2 for `skill` and `graph`, 3 for every later version of the graph. Up to three ran at the same time.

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
| simple | graph-v3 | 3 | 3/3 | 0.197 | 133 | 54751 | 90% | 0.3 |
| simple | graph-v4 | 3 | 3/3 | 0.227 | 141 | 65188 | 67% | 1.0 |
| simple | graph-v5 | 3 | 3/3 | 0.132 | 82 | 37207 | 100% | 0.0 |
| simple | skill | 2 | 2/2 | 0.209 | 78 | 345870 | 93% | 2.0 |
| normal | graph | 2 | 2/2 | 0.201 | 128 | 51834 | 61% | 0.5 |
| normal | graph-v2 | 3 | 3/3 | 0.177 | 121 | 49557 | 96% | 0.7 |
| normal | graph-v3 | 3 | 2/3 | 0.204 | 132 | 61753 | 94% | 0.0 |
| normal | graph-v4 | 3 | 3/3 | 0.193 | 118 | 54770 | 96% | 0.7 |
| normal | graph-v5 | 3 | 3/3 | 0.162 | 99 | 43535 | 93% | 0.7 |
| normal | skill | 2 | 2/2 | 0.307 | 147 | 537832 | 89% | 0.0 |
| complex | graph | 2 | 2/2 | 0.194 | 122 | 52938 | 81% | 0.0 |
| complex | graph-v2 | 3 | 3/3 | 0.202 | 139 | 56695 | 67% | 1.0 |
| complex | graph-v3 | 3 | 3/3 | 0.242 | 155 | 63986 | 85% | 0.7 |
| complex | graph-v4 | 3 | 3/3 | 0.289 | 171 | 81007 | 92% | 1.0 |
| complex | graph-v5 | 3 | 3/3 | 0.228 | 142 | 63785 | 92% | 1.0 |
| complex | skill | 2 | 1/2 | 0.437 | 216 | 793207 | 85% | 0.0 |

Every run:

| Scenario | Variant | Run | Closed | Interactions | Calls | Seconds | In tokens | Out tokens | Cost ($) | Facts | Invented | Clarity | Testable | Complete |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 1 | yes | 4 | 9 | 123.8 | 40453 | 11128 | 0.1909 | 7/7 | 0 | 4 | 4 | 4 |
| simple | graph | 2 | yes | 3 | 8 | 92.0 | 32028 | 8336 | 0.1452 | 7/7 | 0 | 5 | 4 | 4 |
| simple | graph-v2 | 1 | yes | 2 | 5 | 66.3 | 20321 | 4584 | 0.0881 | 7/7 | 1 | 4 | 4 | 4 |
| simple | graph-v2 | 2 | yes | 3 | 8 | 87.9 | 33404 | 7041 | 0.1341 | 5/7 | 0 | 4 | 4 | 3 |
| simple | graph-v2 | 3 | yes | 4 | 9 | 122.7 | 40292 | 9637 | 0.1666 | 7/7 | 0 | 5 | 4 | 5 |
| simple | graph-v3 | 1 | yes | 4 | 9 | 121.4 | 35199 | 8739 | 0.1608 | 7/7 | 0 | 5 | 4 | 4 |
| simple | graph-v3 | 2 | yes | 5 | 10 | 160.3 | 53855 | 14386 | 0.2447 | 7/7 | 1 | 4 | 4 | 3 |
| simple | graph-v3 | 3 | yes | 4 | 9 | 117.0 | 41400 | 10674 | 0.1863 | 5/7 | 0 | 4 | 4 | 4 |
| simple | graph-v4 | 1 | yes | 3 | 8 | 109.4 | 37137 | 10223 | 0.1631 | 0/7 | 0 | 1 | 1 | 1 |
| simple | graph-v4 | 2 | yes | 5 | 10 | 157.6 | 56442 | 16095 | 0.2517 | 7/7 | 2 | 4 | 4 | 3 |
| simple | graph-v4 | 3 | yes | 6 | 12 | 155.6 | 62352 | 13315 | 0.2665 | 7/7 | 1 | 4 | 4 | 4 |
| simple | graph-v5 | 1 | yes | 4 | 9 | 106.6 | 39421 | 9220 | 0.1671 | 7/7 | 0 | 5 | 4 | 4 |
| simple | graph-v5 | 2 | yes | 2 | 6 | 67.6 | 26978 | 6620 | 0.1216 | 7/7 | 0 | 5 | 4 | 3 |
| simple | graph-v5 | 3 | yes | 3 | 8 | 71.1 | 23806 | 5576 | 0.1072 | 7/7 | 0 | 4 | 4 | 3 |
| simple | skill | 1 | yes | 1 | 2 | 68.2 | 266466 | 6629 | 0.1836 | 7/7 | 2 | 5 | 5 | 5 |
| simple | skill | 2 | yes | 2 | 3 | 86.8 | 410266 | 8378 | 0.2334 | 6/7 | 2 | 4 | 4 | 4 |
| normal | graph | 1 | yes | 4 | 9 | 143.7 | 43103 | 13416 | 0.2248 | 5/9 | 0 | 4 | 4 | 3 |
| normal | graph | 2 | yes | 3 | 8 | 112.2 | 36174 | 10975 | 0.1778 | 6/9 | 1 | 4 | 4 | 4 |
| normal | graph-v2 | 1 | yes | 2 | 7 | 113.0 | 34163 | 10481 | 0.1641 | 9/9 | 0 | 5 | 5 | 5 |
| normal | graph-v2 | 2 | yes | 2 | 7 | 105.1 | 34985 | 10721 | 0.1603 | 9/9 | 0 | 5 | 5 | 5 |
| normal | graph-v2 | 3 | yes | 3 | 8 | 143.7 | 44365 | 13957 | 0.2073 | 8/9 | 2 | 4 | 4 | 4 |
| normal | graph-v3 | 1 | no | 4 | 13 | 176.6 | 71946 | 14552 | 0.2656 | - | - | - | - | - |
| normal | graph-v3 | 2 | yes | 2 | 7 | 112.5 | 39636 | 11746 | 0.1786 | 9/9 | 0 | 4 | 4 | 5 |
| normal | graph-v3 | 3 | yes | 2 | 7 | 105.6 | 36425 | 10953 | 0.1682 | 8/9 | 0 | 4 | 4 | 4 |
| normal | graph-v4 | 1 | yes | 2 | 7 | 91.9 | 30927 | 8525 | 0.1326 | 9/9 | 0 | 5 | 5 | 5 |
| normal | graph-v4 | 2 | yes | 4 | 11 | 153.2 | 55965 | 16484 | 0.2615 | 8/9 | 2 | 4 | 4 | 4 |
| normal | graph-v4 | 3 | yes | 2 | 7 | 108.8 | 39958 | 12450 | 0.1841 | 9/9 | 0 | 4 | 4 | 5 |
| normal | graph-v5 | 1 | yes | 2 | 7 | 90.8 | 33271 | 9830 | 0.1529 | 8/9 | 0 | 5 | 4 | 4 |
| normal | graph-v5 | 2 | yes | 3 | 10 | 105.5 | 39090 | 10183 | 0.1801 | 9/9 | 0 | 5 | 4 | 5 |
| normal | graph-v5 | 3 | yes | 2 | 7 | 100.7 | 26783 | 11447 | 0.1533 | 8/9 | 2 | 4 | 4 | 4 |
| normal | skill | 1 | yes | 2 | 3 | 137.9 | 560888 | 13012 | 0.3053 | 8/9 | 0 | 4 | 5 | 4 |
| normal | skill | 2 | yes | 3 | 4 | 156.9 | 485963 | 15800 | 0.3083 | 8/9 | 0 | 4 | 4 | 4 |
| complex | graph | 1 | yes | 3 | 8 | 136.6 | 45965 | 14113 | 0.2211 | 11/13 | 0 | 4 | 4 | 4 |
| complex | graph | 2 | yes | 3 | 9 | 108.1 | 35013 | 10786 | 0.1666 | 10/13 | 0 | 4 | 4 | 4 |
| complex | graph-v2 | 1 | yes | 2 | 7 | 128.2 | 35022 | 12399 | 0.175 | 7/13 | 2 | 4 | 3 | 4 |
| complex | graph-v2 | 2 | yes | 2 | 7 | 117.1 | 36092 | 11534 | 0.1732 | 11/13 | 1 | 4 | 4 | 4 |
| complex | graph-v2 | 3 | yes | 4 | 11 | 173.1 | 59526 | 15512 | 0.2586 | 8/13 | 0 | 4 | 3 | 3 |
| complex | graph-v3 | 1 | yes | 4 | 10 | 180.2 | 53131 | 18407 | 0.2808 | 12/13 | 1 | 4 | 4 | 5 |
| complex | graph-v3 | 2 | yes | 4 | 9 | 165.9 | 52347 | 14979 | 0.2528 | 9/13 | 0 | 4 | 4 | 4 |
| complex | graph-v3 | 3 | yes | 2 | 7 | 118.0 | 40151 | 12943 | 0.1926 | 12/13 | 1 | 4 | 4 | 5 |
| complex | graph-v4 | 1 | yes | 4 | 12 | 164.5 | 59719 | 16181 | 0.2597 | 12/13 | 0 | 4 | 4 | 5 |
| complex | graph-v4 | 2 | yes | 5 | 14 | 192.6 | 74803 | 19099 | 0.3378 | 11/13 | 3 | 4 | 4 | 4 |
| complex | graph-v4 | 3 | yes | 3 | 10 | 155.0 | 55141 | 18077 | 0.27 | 13/13 | 0 | 4 | 4 | 5 |
| complex | graph-v5 | 1 | yes | 3 | 9 | 159.1 | 51977 | 16376 | 0.2379 | 12/13 | 0 | 4 | 4 | 5 |
| complex | graph-v5 | 2 | yes | 3 | 8 | 141.9 | 49991 | 15027 | 0.2342 | 11/13 | 0 | 4 | 4 | 5 |
| complex | graph-v5 | 3 | yes | 2 | 7 | 125.8 | 43296 | 14687 | 0.2118 | 13/13 | 3 | 3 | 4 | 4 |
| complex | skill | 1 | no | 6 | 6 | 235.7 | 870525 | 23408 | 0.5025 | 11/13 | 0 | 4 | 4 | 4 |
| complex | skill | 2 | yes | 4 | 5 | 195.6 | 674284 | 18197 | 0.3724 | 11/13 | 0 | 4 | 4 | 4 |

## Defects of the first version and what happened

| Defect | Fix | Evidence |
| --- | --- | --- |
| The model wrote "only a proposal, to be confirmed" inside proposals, and an "ok" copied it into the confirmed decisions | The prompt forbids it and the code removes those sentences from every proposal | 1 of 6 progress files of the first version had it; 0 of 9 of `graph-v2` |
| A question that was already confirmed was asked again in the next round | A net in code drops near-duplicate questions; the main cause was the disclaimer above, which made the model think the decision was not confirmed | Covered by unit tests only. The runs did not count repeats, and the net does not catch paraphrases (the original case scores 0.6 on the similarity test, below the 0.8 threshold) |
| `refinement.md` stayed stale after closing | Closing saves it again as "Ready for technical planning" | 9 of 9 `graph-v2` runs; none of the first version |
| Edge cases were asked before the basics, so facts never reached the story | The prompt asks for role, capability, benefit and scope first, and the round number is given | Normal scenario: 61 % to 96 % of facts. No improvement on the complex scenario |

## What the later iterations did

After `graph-v2` the complex scenario closed too early (67 % of the facts). The checklist
only judged what was already decided, so a story with a decided role, capability and rules
looked ready even when nothing had been asked about the lifecycle or about what happens to
the content when things end.

| Version | Change | Simple | Normal | Complex |
| --- | --- | --- | --- | --- |
| `graph-v2` | Four defects fixed | 90 % | 96 % | 67 % |
| `graph-v3` | The checklist reviews nine areas (actors, capability, benefit and success, rules and limits, lifecycle, ownership and data, errors, edge cases, boundaries); an uncovered area forces another round with its question | 90 % | 94 % | 85 % |
| `graph-v4` | A round can ask up to eight questions; with nothing new to ask the graph offers to close with the gaps as open questions (before, one run of `graph-v3` ended with no story) | 67 % * | 96 % | 92 % |
| `graph-v5` | The story must have a title and sections; otherwise it is asked again once | 100 % | 93 % | 92 % |

\* One run of `graph-v4` saved the word "placeholder" as the story: the model answered
with junk and the graph wrote it. The other two runs covered 100 %. The validation of
`graph-v5` closes that hole.

What is still missing in `graph-v5`, run by run: the negative boundary of the normal
scenario ("what the household already has at home is not subtracted", 2 of 3 runs) and, in
the complex one, "the creator of the household is its owner" (2 of 3) and "a person can
belong to only one household" (1 of 3). They are rules the model does not think of asking
and the product owner does not volunteer.

## Limits

- Two or three runs per cell. A difference of one fact or one invention is within the noise,
  and one complex cell ranged from 54 % to 100 % between runs. The ranking of `graph-v4` and
  `graph-v5` against each other is not meaningful; both are "about 93 %".
- The graph was tuned against these three scenarios and their facts. Its 9x % is a result
  on these scenarios; a fourth, unseen story is the real test.
- The product owner and the judge are language models. The judge belongs to the same
  family as every variant, and it was not checked against a human reviewer.
- The tracker is a text extract; real tracker reading, branches and pull requests were not
  part of the comparison. The skill had no shell access in these runs, so it could not do
  them either.
- The skill ran from an empty folder with the user-level skills and memory of this
  machine, which is how it would run in a real session but includes that fixed context.
- The questions of each run are kept only from `graph-v4` on (`log.json`); the causes given
  for the earlier versions were inferred from the final documents.
- Costs are at list price and depend on the models of the day.

## Recommendation

1. Use the graph for the three kinds of story measured here: it is 37-48 % cheaper and covers
   at least as many facts as the skill.
2. Keep the skill as the reference for the process and as the fallback when the graph closes
   with open questions it cannot resolve.
3. Before trusting the numbers, run the benchmark on a story that was not used to tune the
   graph, with more runs per cell, and review the invented rules by hand.
4. The graph still needs a persistent checkpointer to pause a refinement for days.
