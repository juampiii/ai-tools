# Decision record (ADR)

## Audience

Someone who later wants to know why the system is built this way, or who is about to
change it.

## Context needed

- Required: the problem, the decision and the reason for it.
- Required: the number and the status of the record.
- Optional: the alternatives that were considered and why they lost, the consequences,
  who took the decision, and links to the story, the pull requests and other records.

## Sections

1. Context: the problem and the constraints that made a decision necessary. Always.
2. Options: one short paragraph each, with the reason for rejecting the ones that lost.
   Always.
3. Decision: what was decided and why, in a few sentences. Always.
4. Status: the status given, and the record it supersedes when there is one. Always.
5. Consequences: what becomes easier, what becomes harder, what must be done or watched.
   Always.
6. People involved: who took the decision. Only when known.
7. Links. Only when there are some.

## Rules

- Title: `<number>: <the decision>`.
- One decision per record.
- When a section that is always present has no information, write `TODO: ask <who>`, or
  `TODO` when nobody is named. Never fill it by guessing.
- A reason belongs to the record only when the context gives it.
