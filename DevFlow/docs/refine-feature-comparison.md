# Refine-feature: LangGraph graph vs skill

Status: measured. Branch: `feature/devflow-refine-feature-graph`. Date: 2026-12-11.

This report compares two ways of running the business refinement of a story: the
`refine-feature` skill used through Claude Code, and the `refine-feature` graph of
DevFlow (see [the proposal](refine-feature-graph-proposal.md)). Everything needed to
repeat it is in [`benchmarks/refine_feature/`](../benchmarks/refine_feature/README.md).

## Summary

- **Cost.** The graph is cheaper in the three scenarios, and the gap grows with the
  complexity of the story: 20 % cheaper on the simple one, 35 % on the normal one and
  56 % on the complex one. The cost of the graph is almost flat (about 0.17 to 0.20 USD);
  the cost of the skill grows with the number of turns, because every turn carries the
  whole conversation and the fixed context of Claude Code.
- **Closing.** The graph closed 6 of 6 runs. The skill closed 5 of 6; in the other one it
  stopped at six turns without marking the story as ready.
- **Quality is not better.** The judge found the graph and the skill equal in clarity,
  testability and completeness (all around 4 out of 5). The graph covered fewer of the
  confirmed facts in the normal scenario (61 % against 89 %) and slightly fewer in the
  complex one (81 % against 85 %); in the simple one it covered more (100 % against 93 %). It invented fewer rules than the skill in the simple scenario (0
  against 2 per story).
- **Speed.** The graph was slower on the simple scenario (108 s against 78 s) and faster
  on the complex one (122 s against 216 s).
- **Conclusion.** The graph is a clear saving of cost on normal and complex stories, and
  it keeps the closing under rules in code. It does not improve the content of the story,
  and on a simple story the skill is as cheap and faster. The benchmark also found defects
  in the graph (see "Defects found in the graph").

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

Each scenario and variant ran twice (12 runs), up to three at the same time.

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

Averages per scenario and variant (two runs each):

| Scenario | Variant | Runs | Closed | Avg cost ($) | Avg seconds | Avg in+out tokens | Avg facts covered | Avg invented |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 2 | 2/2 | 0.168 | 108 | 45972 | 100% | 0.0 |
| simple | skill | 2 | 2/2 | 0.209 | 78 | 345870 | 93% | 2.0 |
| normal | graph | 2 | 2/2 | 0.201 | 128 | 51834 | 61% | 0.5 |
| normal | skill | 2 | 2/2 | 0.307 | 147 | 537832 | 89% | 0.0 |
| complex | graph | 2 | 2/2 | 0.194 | 122 | 52938 | 81% | 0.0 |
| complex | skill | 2 | 1/2 | 0.437 | 216 | 793207 | 85% | 0.0 |

Every run:

| Scenario | Variant | Run | Closed | Interactions | Calls | Seconds | In tokens | Out tokens | Cost ($) | Facts | Invented | Clarity | Testable | Complete |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 1 | yes | 4 | 9 | 123.8 | 40453 | 11128 | 0.1909 | 7/7 | 0 | 4 | 4 | 4 |
| simple | graph | 2 | yes | 3 | 8 | 92.0 | 32028 | 8336 | 0.1452 | 7/7 | 0 | 5 | 4 | 4 |
| simple | skill | 1 | yes | 1 | 2 | 68.2 | 266466 | 6629 | 0.1836 | 7/7 | 2 | 5 | 5 | 5 |
| simple | skill | 2 | yes | 2 | 3 | 86.8 | 410266 | 8378 | 0.2334 | 6/7 | 2 | 4 | 4 | 4 |
| normal | graph | 1 | yes | 4 | 9 | 143.7 | 43103 | 13416 | 0.2248 | 5/9 | 0 | 4 | 4 | 3 |
| normal | graph | 2 | yes | 3 | 8 | 112.2 | 36174 | 10975 | 0.1778 | 6/9 | 1 | 4 | 4 | 4 |
| normal | skill | 1 | yes | 2 | 3 | 137.9 | 560888 | 13012 | 0.3053 | 8/9 | 0 | 4 | 5 | 4 |
| normal | skill | 2 | yes | 3 | 4 | 156.9 | 485963 | 15800 | 0.3083 | 8/9 | 0 | 4 | 4 | 4 |
| complex | graph | 1 | yes | 3 | 8 | 136.6 | 45965 | 14113 | 0.2211 | 11/13 | 0 | 4 | 4 | 4 |
| complex | graph | 2 | yes | 3 | 9 | 108.1 | 35013 | 10786 | 0.1666 | 10/13 | 0 | 4 | 4 | 4 |
| complex | skill | 1 | no | 6 | 6 | 235.7 | 870525 | 23408 | 0.5025 | 11/13 | 0 | 4 | 4 | 4 |
| complex | skill | 2 | yes | 4 | 5 | 195.6 | 674284 | 18197 | 0.3724 | 11/13 | 0 | 4 | 4 | 4 |

## Reading the results

- **Cost scales differently.** The graph pays for four to nine small calls; the skill pays
  for a long conversation that grows with each turn. The more rounds a story needs, the
  better the graph looks. With one or two turns the skill is cheaper per turn and the
  difference is small.
- **Fewer facts in the normal scenario.** In the graph runs the first rounds asked about
  edge cases (for example ingredients without quantity) before the basics (who generates
  the list, which part of the menu). The product owner only answers what is asked, so
  several confirmed facts never reached the story. I only checked this in the first graph
  run of the scenario; the questions of the skill runs were not kept, so I do not know what
  it asked first. With two runs this could be partly chance, but the gap (3 or 4 facts
  missing against 1) is larger than the differences in the other scenarios.
- **Inventions.** The judge flagged two inventions per story in the simple scenario for
  the skill: a rule about "levels of favourites" and, in one run, a "Ready for technical
  planning" status with out-of-scope points that nobody confirmed. The graph had one
  invention in total (an edge case about quantities without a unit).
- **Closing under rules.** One skill run on the complex scenario ended without closing
  after six turns. The graph has a limit of rounds and it asks the user before closing.

## Defects found in the graph

The benchmark measured the graph as it was before these fixes. They were seen in the runs
and are not fixed yet:

1. **Disclaimers inside decisions.** The model writes proposals such as "...Es solo una
   propuesta que hay que confirmar". When the user answers "ok", that sentence becomes part
   of the confirmed decision and appears in `refinement.md`. The proposal text should be
   cleaned, or the model told not to add disclaimers.
2. **Repeated questions.** In at least one run (normal, graph run 1) a question was asked
   again in the next round even though it already had a confirmed decision (ingredients
   without quantity, asked in rounds 1 and 2). The "do not repeat" rule should be checked in code.
3. **Stale progress file.** `refinement.md` is written after each round, but not after
   closing. A closed story keeps a progress file that still lists open questions.
4. **Coverage of the basics.** The round prompt should make sure that the role, the
   capability and the benefit are asked in the first round.

## Limits

- Two runs per cell. A difference of one fact or one invention is within the noise.
- The product owner and the judge are language models. The judge belongs to the same
  family as both variants, and it was not checked against a human reviewer.
- The tracker is a text extract; real tracker reading, branches and pull requests were not
  part of the comparison. The skill had no shell access in these runs, so it could not do
  them either.
- The skill ran from an empty folder with the user-level skills and memory of this
  machine, which is how it would run in a real session but includes that fixed context.
- Costs are at list price and depend on the models of the day.

## Recommendation

1. Keep the skill as the reference for the process and for simple stories.
2. Fix the four defects above, then repeat the benchmark (`run_all.py`, `judge.py`,
   `aggregate.py`) to see whether the coverage gap closes.
3. Use the graph when a story needs several rounds, or when the refinement must pause for
   days. The next step for that is a persistent checkpointer, which the graph does not
   have yet.
