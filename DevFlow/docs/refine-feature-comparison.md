# Refine-feature: LangGraph graph vs skill

Branch: `feature/devflow-refine-feature-graph`. Final evaluation: 2026-12-13, graph at commit
`c52a28d` against the user-level `refine-feature` skill.

This report compares two ways of running the business refinement of a story: the
`refine-feature` skill used through Claude Code, and the `refine-feature` graph of DevFlow
(see [the proposal](refine-feature-graph-proposal.md)). Everything needed to repeat it is in
[`benchmarks/refine_feature/`](../benchmarks/refine_feature/README.md).

## Trial 2026-12-14: only blocking gaps keep a story open

The checklist marks each gap as blocking or minor, and minor ones become open questions. Six
new scenarios, three runs each, criteria fixed before running
(`benchmarks/refine_feature/results-blockers/criteria.md`).

| Measure | Graph with the change | Previous graph | Skill |
| --- | --- | --- | --- |
| Ready stories | 16 of 18 | 11 of 18 | 10 of 18 |
| Coverage of the facts | 0.83 | 0.90 | 0.88 |
| Invented rules per story | 0.39 | 0.78 | 1.39 |
| Judge completeness (1 to 5) | 3.4 | 3.9 | 3.8 |
| Questions per story | 8.9 | 16.6 | 19.9 |
| Cost per story (USD) | 0.16 | 0.27 | 0.40 |

**Not a success by those criteria:** the rise in ready stories is not significant against the
previous graph, and coverage fell by more than allowed. The change asks half as many questions,
so it closes sooner and collects less. The simulated product owner made unsupported statements
only in the skill runs (11), which may count against the skill. The change was discarded; it is
kept in `benchmarks/refine_feature/results-blockers/change.patch`.

## Update 2026-12-14: after fixing the two defects

The two defects below (contradictions and mixed languages) were fixed, and the graph also
reads the work item, epic and sibling titles from the tracker. The graph ran again on the same
six scenarios, four times each; the skill runs are the ones of the table further down
([full output](../benchmarks/refine_feature/results-v9/verdict.md)).

| Dimension | Graph before | Graph now | Skill | Result now |
| --- | --- | --- | --- | --- |
| Product owner facts in the story | 96 % | 97 % | 88 % | Graph |
| Invented rules per story | 1.2 | 0.7 | 2.0 | Graph |
| Contradicting reply | 0/3 | 3/3 | 3/3 | Tie |
| Stories that mix languages | 8/24 | 0/24 | 0/24 | Tie |
| Closed as ready | 14/24 | 8/24 | 17/24 | Skill |
| Blind head-to-head, overall (judgements) | | 29 | 19 | Tie by the interval |
| Clarity, testability, completeness | | | | Tie |
| Cost per story | 0.31 $ | 0.31 $ | 0.36 $ | Tie |
| Wait per turn | 34 s | 28 s | 30 s | Tie |

Read it with these limits:

- The fixes were made after seeing these scenarios, and the contradiction probe is exactly
  what was fixed. The two holdout scenarios have now been used once too.
- The graph's advantage in coverage was a tie before with almost the same value, and it is a
  tie again without the runs where the product owner gave a wrong answer. The advantage in
  invented rules holds in that case.
- Fewer runs close as ready. Most graph runs that do not close spend the six rounds and end
  with one or two new edge-case questions of the checklist. The cause of the drop from 14 to
  8 was not isolated.
- One run showed false contradictions: "out of scope" answers were read as contradicting
  three decisions. It is fixed and tested; only the contradiction probes were run again after
  that change (3/3).

**What the tracker context adds.** The fixed graph was also run with only the title of the
work item. Coverage (96 % against 97 %) and invented rules (0.5 against 0.7) did not change
measurably, and the context made each story cost 27 % more and take 32 s longer. The test is
weak for this question: the epic of each scenario is a few lines, and the simulated product
owner answers every question it has facts for.

## Verdict before the fixes

**No: the graph is not better than the skill in every sense.** By the criteria fixed before
the run, it wins on one measure (fewer invented rules, and that win is fragile), loses on
contradictions and waiting time, and ties on the rest. The skill also does things that the
graph does not do at all.

| Dimension | Graph | Skill | Result |
| --- | --- | --- | --- |
| Invented rules per story | 1.2 | 2.0 | Graph (fragile, see below) |
| Product owner facts in the story | 96 % | 88 % | Tie (interval starts at zero) |
| Clarity / testable / complete (1-5) | 4.2 / 3.9 / 4.2 | 4.3 / 4.0 / 4.0 | Tie |
| Blind head-to-head, overall | | | Tie |
| Cost per story | 0.31 $ | 0.36 $ | Tie |
| Total time per story | 170 s | 156 s | Tie |
| Wait per turn | 34 s | 30 s | Skill |
| Replies / questions asked of the user | 4.0 / 19 | 4.1 / 17 | Tie |
| Closed as ready | 14/24 | 17/24 | Tie (new scenarios: 3/8 against 7/8, skill) |
| Partial reply, then stop | 3/3 | 3/3 | Tie |
| Rejected proposal | 3/3 | 3/3 | Tie |
| **Contradicting reply** | **0/3** | **3/3** | **Skill** |

## How it was measured

- Six scenarios, four runs per cell: 48 runs, plus 18 behaviour probes. `holdout1` (#52, meal
  history) and `holdout2` (#47, offline shopping list) were written by a model that never saw
  the graph. The other four had been used while the graph was developed.
- Equal conditions: same simulated product owner, up to six replies each, Spanish
  conversation and English story, both get a "yes" when they ask to close, and the skill gets
  a final "close now" when its replies run out (the graph closes by itself).
- A variant wins a measure only if the 95 % paired bootstrap interval of the difference does
  not include zero ([criteria](../benchmarks/refine_feature/results-final/criteria.md)). All
  numbers are in [verdict.md](../benchmarks/refine_feature/results-final/verdict.md).
- Judges are Opus and do not know which variant wrote a story. The head-to-head judges every
  pair twice, swapping the order (48 judgements).

## Where each one is better

**Contradictions (the clearest difference).** The user first says that favourites are shared
and then that each person has their own. The skill asked which one wins, three times out of
three. The graph kept the first answer without saying so in two runs; in the third it asked,
but saved both answers as confirmed decisions. This is a defect of the graph.

**Head-to-head by criterion.** The graph is preferred on fidelity (+0.42 on a scale from -1
to +1) and the skill on clarity (-0.42). Both intervals include zero, so they are trends.
`usefulness` and `overall` are even, and vary a lot by scenario: the graph took every
judgement of `holdout1`, the skill most of `holdout2`, `normal` and `complex`.

**Language.** 8 of the 24 graph stories are in English with their open questions in Spanish.
No skill story mixes languages. This is a second defect of the graph.

**Capabilities that the benchmark does not measure** (from the code and the skill, not run):

| | Skill | Graph |
| --- | --- | --- |
| Reads the work item, parent epic and wiki | Yes | Title and type only when evaluated (see note) |
| Resumes a stopped refinement | Yes, from the saved document | No (no persistent checkpointer) |
| Story branch, commit, pull request, publishing to the work item | Yes | No |
| Story in other languages | Yes | English only |
| Rules enforced in code and covered by tests | No | Yes |
| Cost and tokens per step | No | Yes |

Note: after this evaluation the graph learned to read from the tracker the description of the
work item, its parent (epic) and the titles of the sibling items. It still does not read the
wiki (use `--context-file`). The numbers above do not change: in the benchmark both variants
received the same context.

## How far to trust it

- **The product owner was still wrong sometimes**, mostly in skill runs: 12 unsupported
  statements in 5 skill runs against 1 in 1 graph run. Accepted proposals count as invented
  rules of the story. Without the 6 pairs with a wrong answer, the invented difference is
  -0.89 with an interval that includes zero; also without the 2 pairs where it missed three
  or more facts, it is -1.25 and does not. Coverage goes the other way: in those two subsets
  the graph's advantage (about 9 points) does clear zero. These subsets were chosen after
  seeing the data ([sensitivity.py](../benchmarks/refine_feature/sensitivity.py)).
- **"Ready" leans slightly to the skill**: in 3 skill runs the product owner answered "close
  it and mark it ready", and 2 ended as ready. The graph never marks a story with gaps as ready.
- Four runs and six scenarios. Product owner and judges are models of the same family as the
  variants, and no story was checked by a person.
- The skill ran without tracker or shell access, in a temporary folder outside git. Its
  transcripts show no access to the facts or the results.
- Costs are at list price.

## Recommendation

1. Keep the skill as the daily tool.
2. Before offering the graph as an alternative, fix the two defects: detect contradictions,
   and write the open questions in the language of the story.
3. After that, the graph needs a persistent checkpointer and the wiki to do the same
   job. Without them it is a learning project with good rules in code, not a replacement.

---

# History: earlier rounds (superseded)

The rounds below compared the two variants under unequal conditions. Keep them for the
history of the graph, not as evidence.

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
