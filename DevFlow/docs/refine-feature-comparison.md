# Refine-feature: LangGraph graph vs skill

Status: measured in two rounds with two different simulated product owners. Branch:
`feature/devflow-refine-feature-graph`. Date: 2026-12-11.

This report compares two ways of running the business refinement of a story: the
`refine-feature` skill used through Claude Code, and the `refine-feature` graph of
DevFlow (see [the proposal](refine-feature-graph-proposal.md)). Everything needed to
repeat it is in [`benchmarks/refine_feature/`](../benchmarks/refine_feature/README.md).

## Summary

**The first round overstated the graph. The second one is better, but read its limits.**

- **Round 1 (first product owner, Haiku writing free text).** Graph versions v1 to v5 against
  the skill. The last graph version was 37-48 % cheaper and covered 92-100 % of the facts.
  Those results are kept in `benchmarks/refine_feature/results-po1/` and in the section
  "Round 1" below.
- **The audit of that product owner found it was not reliable.** In 7 of 18 runs it stated or
  accepted (with "ok") rules that are not in the facts, and in several runs it answered "out
  of scope" to questions that a fact answered. So the round-1 numbers measure the graph
  against a product owner that was too generous.
- **Round 2 (honest product owner).** A model only chooses which numbered facts answer each
  question; the code writes the answer by copying the facts word for word, and an "ok" is
  accepted only when facts support the whole proposal. A fourth scenario that was never used
  to tune the graph (`unseen`, #57) was added. Three runs per cell.

Results of round 2 (current graph, `graph-v7`, against the skill):

| Scenario | Cost graph / skill | Facts covered graph / skill | Closed as ready graph / skill |
| --- | --- | --- | --- |
| Simple | 0.16 $ / 0.27 $ | 95 % / 95 % | 3/3 / 2/3 |
| Normal | 0.30 $ / 0.30 $ | 89 % / 93 % | 0/3 / 1/3 |
| Complex | 0.31 $ / 0.35 $ | 97 % / 92 % | 2/3 / 0/3 |
| Unseen | 0.53 $ / 0.34 $ | 100 % / 83 % | 1/3 / 0/3 |
| Average | 0.32 $ / 0.31 $ | 96 % / 90 % | 6/12 / 3/12 |

- **Cost: about the same on average.** The graph is cheaper on the simple and complex
  stories, equal on the normal one and 55 % more expensive on the unseen one. The graph
  sends far fewer tokens, but most of the skill's tokens are cheap cache reads.
- **Coverage: higher for the graph in this harness** (96 % against 90 %; see the limits below). It reaches 9x % on
  three scenarios and 89 % on the normal one.
- **Invented rules.** 0.4 per story for the graph and 1.4 for the skill.
- **Closing.** "Ready" means the checklist was satisfied. The graph was ready in 6 of 12
  runs and closed with open questions in the other 6; the skill was ready in 3 of 12.
- **Noise.** Between `graph-v6` and `graph-v7` (one routing rule apart) one scenario got
  much cheaper and another much more expensive, where the new rule cannot have added cost.
  Differences of that size between cells of three runs are not meaningful.
- **Conclusion.** The graph keeps the rules in code at about the same cost as the skill. It
  is not a saving, and its coverage advantage is not proven.

### How far to trust this comparison

An independent review pointed out that the two variants are not measured alike. Read the
table with this in mind:

- **Different budgets.** The skill gets at most 5 replies from the product owner; the graph
  gets up to 6 rounds. "Interactions" counts calls for the skill and replies for the graph.
- **Closing is not comparable.** The harness always accepts the graph's close question, so
  the graph always writes a story. The product owner cannot answer the skill's close
  question, and the skill's story is the draft that existed after its last turn. "Ready 6/12
  against 3/12" and part of the coverage gap come from the harness.
- **The product owner missed more facts in skill runs** (about 1.2 per run against 0.6),
  which lowers the skill's coverage.
- **"Invented rules" is shaky.** One skill run alone has 6, and 3 of the product owner's
  wrong "ok" answers were in skill runs.
- **Coverage averages only include runs with a story.** The complex and unseen rows of
  `graph` (v5) come from fewer than 3 runs.
- **The code changed after the measurement.** The review also found defects that are now
  fixed (answers not saved on some endings, free text dropped, "ready" without approval,
  overwriting an earlier refinement). The benchmark was not run again.

So the data supports "about the same cost" and "coverage at least similar". It does not
prove that the graph covers more or closes more often.

The last change (`graph-v7`): when a round confirms no new decision and nothing blocking is
left, the graph offers to close before spending another round.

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
| Unseen | #57 Dietary restrictions per person (round 2 only) | 12 | Never used to tune the graph. |

Runs per cell: 3 in round 2; in round 1, 2 for `skill` and `graph` and 3 for later versions. Up to three ran at the same time.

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
- The product owner is simulated from the facts (Haiku in round 1, Sonnet choosing facts in
  round 2). It is not counted in the cost.

## Results

### Round 2 (honest product owner), all runs

Closed = the checklist was satisfied ("ready"). Variants: `graph` is the graph as of
commit `bada534` (v5), `graph-v6` adds closing with open questions when the rounds run out,
`graph-v7` also offers to close after a round that confirms nothing.

| Scenario | Variant | Runs | Closed | Avg cost ($) | Avg seconds | Avg in+out tokens | Avg facts covered | Avg invented |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 3 | 3/3 | 0.182 | 103 | 54742 | 100% | 0.0 |
| simple | graph-v6 | 3 | 2/3 | 0.168 | 88 | 49490 | 100% | 0.7 |
| simple | graph-v7 | 3 | 3/3 | 0.158 | 79 | 44712 | 95% | 0.0 |
| simple | skill | 3 | 2/3 | 0.267 | 108 | 429468 | 95% | 2.0 |
| normal | graph | 3 | 2/3 | 0.300 | 178 | 87095 | 85% | 0.0 |
| normal | graph-v6 | 3 | 1/3 | 0.303 | 161 | 89795 | 85% | 0.0 |
| normal | graph-v7 | 3 | 0/3 | 0.300 | 164 | 85327 | 89% | 0.7 |
| normal | skill | 3 | 1/3 | 0.299 | 144 | 619638 | 93% | 0.0 |
| complex | graph | 3 | 1/3 | 0.403 | 220 | 119276 | 100% | 3.0 |
| complex | graph-v6 | 3 | 0/3 | 0.463 | 247 | 128770 | 100% | 0.7 |
| complex | graph-v7 | 3 | 2/3 | 0.309 | 171 | 85786 | 97% | 0.3 |
| complex | skill | 3 | 0/3 | 0.345 | 178 | 649213 | 92% | 0.7 |
| unseen | graph | 3 | 1/3 | 0.331 | 191 | 95122 | 92% | 0.0 |
| unseen | graph-v6 | 3 | 2/3 | 0.386 | 203 | 110242 | 89% | 0.0 |
| unseen | graph-v7 | 3 | 1/3 | 0.531 | 265 | 155527 | 100% | 0.7 |
| unseen | skill | 3 | 0/3 | 0.344 | 169 | 786131 | 83% | 3.0 |

Every run:

| Scenario | Variant | Run | Closed | Interactions | Calls | Seconds | In tokens | Out tokens | Cost ($) | Facts | Invented | Clarity | Testable | Complete |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 1 | yes | 3 | 9 | 99.9 | 43273 | 10186 | 0.1801 | 7/7 | 0 | 5 | 5 | 4 |
| simple | graph | 2 | yes | 3 | 9 | 101.3 | 45318 | 11053 | 0.1878 | 7/7 | 0 | 5 | 5 | 4 |
| simple | graph | 3 | yes | 3 | 9 | 108.4 | 44212 | 10183 | 0.1788 | 7/7 | 0 | 5 | 5 | 4 |
| simple | graph-v6 | 1 | no | 2 | 8 | 87.5 | 42072 | 9910 | 0.1742 | 7/7 | 1 | 4 | 4 | 4 |
| simple | graph-v6 | 2 | yes | 3 | 9 | 94.2 | 43028 | 10236 | 0.1887 | 7/7 | 0 | 5 | 4 | 4 |
| simple | graph-v6 | 3 | yes | 2 | 7 | 82.8 | 33440 | 9784 | 0.1425 | 7/7 | 1 | 4 | 3 | 4 |
| simple | graph-v7 | 1 | yes | 3 | 9 | 94.2 | 41517 | 10520 | 0.1938 | 6/7 | 0 | 4 | 4 | 3 |
| simple | graph-v7 | 2 | yes | 3 | 9 | 79.2 | 36483 | 8996 | 0.1641 | 7/7 | 0 | 5 | 4 | 4 |
| simple | graph-v7 | 3 | yes | 2 | 7 | 64.6 | 29082 | 7539 | 0.1174 | 7/7 | 0 | 4 | 4 | 3 |
| simple | skill | 1 | yes | 2 | 3 | 70.3 | 368145 | 7664 | 0.2126 | 7/7 | 3 | 5 | 4 | 5 |
| simple | skill | 2 | no | 6 | 6 | 175.2 | 568645 | 14846 | 0.4163 | 7/7 | 2 | 4 | 4 | 4 |
| simple | skill | 3 | yes | 2 | 3 | 77.0 | 321844 | 7261 | 0.1715 | 6/7 | 1 | 4 | 4 | 5 |
| normal | graph | 1 | yes | 3 | 10 | 140.7 | 55757 | 15853 | 0.2553 | 7/9 | 0 | 5 | 5 | 4 |
| normal | graph | 2 | yes | 3 | 10 | 160.0 | 56305 | 16115 | 0.2523 | 8/9 | 0 | 5 | 5 | 4 |
| normal | graph | 3 | no | 5 | 15 | 232.5 | 91650 | 25604 | 0.3938 | 8/9 | 0 | 5 | 4 | 4 |
| normal | graph-v6 | 1 | yes | 2 | 7 | 95.2 | 36424 | 11077 | 0.175 | 8/9 | 0 | 5 | 5 | 4 |
| normal | graph-v6 | 2 | no | 4 | 13 | 148.0 | 62355 | 16168 | 0.2543 | 7/9 | 0 | 4 | 4 | 4 |
| normal | graph-v6 | 3 | no | 6 | 19 | 240.4 | 115371 | 27989 | 0.479 | 8/9 | 0 | 4 | 4 | 4 |
| normal | graph-v7 | 1 | no | 4 | 12 | 177.1 | 76321 | 20183 | 0.3447 | 9/9 | 0 | 5 | 5 | 5 |
| normal | graph-v7 | 2 | no | 4 | 14 | 187.3 | 82091 | 19772 | 0.3435 | 7/9 | 1 | 4 | 4 | 4 |
| normal | graph-v7 | 3 | no | 4 | 9 | 126.8 | 43176 | 14439 | 0.2131 | 8/9 | 1 | 4 | 5 | 4 |
| normal | skill | 1 | no | 6 | 6 | 143.7 | 705194 | 12520 | 0.3278 | 8/9 | 0 | 5 | 4 | 5 |
| normal | skill | 2 | yes | 2 | 3 | 116.3 | 380154 | 12121 | 0.2435 | 9/9 | 0 | 5 | 5 | 5 |
| normal | skill | 3 | no | 6 | 6 | 173.0 | 734611 | 14315 | 0.3261 | 8/9 | 0 | 4 | 4 | 4 |
| complex | graph | 1 | no | 6 | 16 | 202.7 | 80327 | 20548 | 0.3222 | - | - | - | - | - |
| complex | graph | 2 | no | 6 | 15 | 195.5 | 88107 | 20906 | 0.374 | - | - | - | - | - |
| complex | graph | 3 | yes | 6 | 18 | 262.2 | 120041 | 27900 | 0.5128 | 13/13 | 3 | 4 | 4 | 5 |
| complex | graph-v6 | 1 | no | 5 | 16 | 202.5 | 76976 | 21859 | 0.3741 | 13/13 | 0 | 4 | 4 | 5 |
| complex | graph-v6 | 2 | no | 6 | 18 | 288.6 | 114881 | 32831 | 0.5044 | 13/13 | 2 | 4 | 4 | 4 |
| complex | graph-v6 | 3 | no | 6 | 16 | 251.2 | 110312 | 29450 | 0.5116 | 13/13 | 0 | 4 | 4 | 5 |
| complex | graph-v7 | 1 | yes | 3 | 10 | 151.4 | 57102 | 16456 | 0.2678 | 12/13 | 1 | 4 | 4 | 5 |
| complex | graph-v7 | 2 | no | 4 | 12 | 186.6 | 74248 | 21761 | 0.3456 | 13/13 | 0 | 4 | 4 | 5 |
| complex | graph-v7 | 3 | yes | 4 | 12 | 174.7 | 67244 | 20548 | 0.3125 | 13/13 | 0 | 5 | 4 | 5 |
| complex | skill | 1 | no | 6 | 6 | 160.6 | 557248 | 14558 | 0.3345 | 11/13 | 0 | 4 | 2 | 2 |
| complex | skill | 2 | no | 6 | 6 | 183.2 | 621360 | 17005 | 0.3442 | 13/13 | 0 | 4 | 4 | 5 |
| complex | skill | 3 | no | 6 | 6 | 191.2 | 720312 | 17155 | 0.3573 | 12/13 | 2 | 4 | 4 | 4 |
| unseen | graph | 1 | no | 4 | 14 | 203.3 | 78090 | 20759 | 0.3483 | 10/12 | 0 | 4 | 4 | 4 |
| unseen | graph | 2 | no | 6 | 17 | 203.8 | 83827 | 18514 | 0.3446 | - | - | - | - | - |
| unseen | graph | 3 | yes | 3 | 10 | 167.2 | 65221 | 18955 | 0.3004 | 12/12 | 0 | 4 | 4 | 5 |
| unseen | graph-v6 | 1 | yes | 3 | 10 | 155.2 | 58923 | 18784 | 0.2731 | 10/12 | 0 | 4 | 4 | 4 |
| unseen | graph-v6 | 2 | yes | 4 | 12 | 194.5 | 80737 | 22380 | 0.3651 | 10/12 | 0 | 4 | 4 | 3 |
| unseen | graph-v6 | 3 | no | 6 | 18 | 258.3 | 120345 | 29556 | 0.5183 | 12/12 | 0 | 4 | 3 | 3 |
| unseen | graph-v7 | 1 | yes | 6 | 19 | 238.9 | 117301 | 27693 | 0.5059 | 12/12 | 0 | 4 | 4 | 5 |
| unseen | graph-v7 | 2 | no | 6 | 17 | 259.8 | 113297 | 30772 | 0.488 | 12/12 | 1 | 4 | 3 | 4 |
| unseen | graph-v7 | 3 | no | 6 | 19 | 297.2 | 141378 | 36139 | 0.6001 | 12/12 | 1 | 4 | 3 | 4 |
| unseen | skill | 1 | no | 6 | 6 | 164.3 | 608622 | 13967 | 0.3363 | 11/12 | 2 | 3 | 3 | 3 |
| unseen | skill | 2 | no | 6 | 6 | 159.7 | 1081296 | 14749 | 0.3706 | 10/12 | 1 | 4 | 4 | 3 |
| unseen | skill | 3 | no | 6 | 6 | 183.5 | 624544 | 15216 | 0.3246 | 9/12 | 6 | 3 | 4 | 3 |

### Round 1 (first product owner)

The tables of round 1 are in `benchmarks/refine_feature/results-po1/aggregate.md`. Final
numbers of the graph (v5) against the skill, in cost and facts covered: simple 0.13 $ and
100 % against 0.21 $ and 93 %; normal 0.16 $ and 93 % against 0.31 $ and 89 %; complex
0.23 $ and 92 % against 0.44 $ and 85 %. The intermediate versions (v1 to v4) are in the
same file. They are shown here only to explain the history, not as evidence.

## Audit of the simulated product owner

`audit_po.py` gives a reviewer model the facts and one run's questions and replies, and asks
for every statement or accepted proposal that the facts do not support (`unsupported`) and
every fact that answered a question but was not given (`missed_facts`).

| Product owner | Runs audited | Unsupported | Missed facts |
| --- | --- | --- | --- |
| First (Haiku, free text), graph runs | 18 (v4, v5) | 7 runs with at least one | up to 13 in one run |
| Honest, graph runs | 36 (`graph`, `graph-v6`, `graph-v7`) | 1 | 20 |
| Honest, skill runs | 12 (one repeated) | 26 flagged, 3 real | 14 |

The 26 items flagged in the skill runs were reviewed by hand. 23 are false positives: the
reviewer counted an "Out of scope for now" answer as an invention, which is the right
answer when no fact applies (its instructions are fixed now). 3 are real: the product owner
accepted with "ok" a proposal that the facts do not support (two in the complex scenario,
one in the unseen one). "Missed facts" remain: the model sometimes misses a fact that
answers a question.

One isolation defect was also found: the skill ran inside this repository, and one run
saved its story at the repository root, so it was counted as missing. No run read the facts
or the results. The skill now runs in a temporary folder outside git, and that run was
repeated.

## Defects of the first version and what happened

| Defect | Fix | Evidence |
| --- | --- | --- |
| The model wrote "only a proposal, to be confirmed" inside proposals, and an "ok" copied it into the confirmed decisions | The prompt forbids it and the code removes those sentences from every proposal | 1 of 6 progress files of the first version had it; 0 of 9 of `graph-v2` |
| A question that was already confirmed was asked again in the next round | A net in code drops near-duplicate questions; the main cause was the disclaimer above, which made the model think the decision was not confirmed | Covered by unit tests only. The runs did not count repeats, and the net does not catch paraphrases (the original case scores 0.6 on the similarity test, below the 0.8 threshold) |
| `refinement.md` stayed stale after closing | Closing saves it again as "Ready for technical planning" | 9 of 9 `graph-v2` runs; none of the first version |
| Edge cases were asked before the basics, so facts never reached the story | The prompt asks for role, capability, benefit and scope first, and the round number is given | Normal scenario: 61 % to 96 % of facts. No improvement on the complex scenario |

## What the later iterations did

The percentages in this section come from round 1 (first product owner), so they are
inflated; the iterations themselves are real changes to the graph.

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
  on these scenarios. The fourth, unseen story of round 2 is a first check of this, with three
  runs only.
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

1. Do not choose the graph for cost: on average it costs the same as the skill.
2. The graph is worth it for what the skill cannot give: rules in code and, once it has a
   persistent checkpointer (not built yet), a flow that can pause for days.
3. Before claiming better coverage: give both variants the same budget and a close question
   the product owner can answer, run more than three runs per cell, and check stories by hand.
4. To lower the cost, try a lower maximum of rounds, and ask the user once, at the start,
   for the points they already know.
