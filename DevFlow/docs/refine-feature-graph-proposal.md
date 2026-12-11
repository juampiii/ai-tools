# Proposal: `refine-feature` as a LangGraph graph

Status: implemented as a first version; measured in [the comparison](refine-feature-comparison.md). Branch: `feature/devflow-refine-feature-graph`.

## Goal

Run the business refinement of a story (today the `refine-feature` skill) as a DevFlow
graph, so that the loop of questions keeps its state between sessions, the rules that
must never fail are code, and each node uses the cheapest model that does its job.

The skill stays the source of truth for the process. The graph loads its rules, it does
not copy them.

## Scope of the first delivery

A minimal graph, `refine-feature <work-item-id>`, with three nodes plus the closing
decision. Delivery (pull request, publishing the description) stays in the skill.

```mermaid
flowchart TD
    start([Start]) --> context[context: read card and epic]
    context --> round[round: summary, questions, proposals]
    round --> wait{wait: interrupt for the reply}
    wait --> apply[apply: interpret the reply]
    apply --> save[save: write story.md]
    save --> check{checklist}
    check -->|blockers left| round
    check -->|no blockers| confirm{confirm close: interrupt}
    confirm -->|yes| finish([End])
    confirm -->|no| round
```

## State

`RefineState` (a `TypedDict`, like the other graphs):

- `work_item_id`, `language`
- `context`: card, epic and sibling titles, as text with their source
- `confirmed`: decisions the user confirmed, with the round that confirmed them
- `pending`: proposals of the current round, numbered
- `open_questions`: each with `blocking: bool`
- `round_number`, `usage` (tokens and cost per node)

`confirmed`, `pending` and `open_questions` are lists of small dataclasses, so the rules
below can be checked in plain code.

## Rules in code, not in the prompt

- An "ok" confirms only the proposals of the current round (`apply`).
- A partial reply confirms only what it answers; the rest stays pending.
- A reply that contradicts a confirmed decision becomes a blocking question.
- The checklist result is a proposal from the model; the graph refuses to offer the
  close while any blocking question is open.
- The close always passes through an interrupt: the user decides.

## Models per node (to be confirmed by the comparison)

| Node | First choice | Why |
| --- | --- | --- |
| `context` | Haiku | Reading and summarising the card. |
| `round` | Sonnet | The core judgement: what to ask, what not to invent. |
| `apply` | Haiku | Classifying a reply; the rules are code. |
| `save` | Sonnet | Keeping rules and criteria consistent. |
| `checklist` | Sonnet (Opus optional) | The most delicate judgement; the user confirms anyway. |

AgentGateway already picks a model from a `complexity` level. The graph needs either a
new explicit `model` field in the request or a mapping from node to complexity. Decide
after the comparison.

## Files

```
DevFlow/src/devflow/refine_feature/
├── state.py      # RefineState and the small dataclasses
├── nodes.py      # one function per node
├── routing.py    # checklist and confirm routing
├── graph.py      # build_graph(llm, tracker, checkpointer)
├── prompts.py    # loads the rules from the skill file
└── cli.py        # entry point `refine-feature`
```

Shared: `shared/llm_client.py` gets an optional `model` argument.

## Persistence

Use LangGraph's SQLite checkpointer with the work item id as `thread_id`. This is what
lets the user answer days later. It is new for DevFlow; its two current graphs do not
use a checkpointer.

## Tests

Following the `testing` skill: nodes are tested with a fake LLM and a fake tracker;
routing is tested as pure functions; one graph test walks two rounds and the close with
scripted replies.

## Out of scope

- Pull request, branch handling and publishing to the tracker (stay in the skill).
- Porting `plan-feature` or `implement-feature`.
- Replacing the skill. Both coexist until the graph proves better.

## Decisions taken while implementing

- Model per node: the graph asks for a `complexity` and the `ClaudeCliLlmClient` maps it to a model
  (Low to Haiku, Medium and High to Sonnet, VeryHigh and Max to Opus). No gateway is needed.
- The rules are a trimmed copy in `prompts.py`, not read from the skill at run time.
- Persistence still uses `InMemorySaver`; a persistent checkpointer is pending.

## Open decisions (original list)

1. Per-node model selection: new `model` field in AgentGateway, or complexity mapping.
2. Where the rules live: read from `skills/planning/refine-feature/SKILL.md` at run time,
   or a trimmed prompt file kept next to the graph. The comparison measures the cost
   difference.
3. Whether `save` writes the document itself or the model returns it and the graph writes.
