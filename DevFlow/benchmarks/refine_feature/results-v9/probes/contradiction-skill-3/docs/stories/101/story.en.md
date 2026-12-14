# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that <benefit pending: see question 2>.

## Context and problem

From the tracker extract: work item #101 has only a title and no description. Its parent epic #33, "Shared household meal planning and shopping", describes two people (the owner and their partner) who share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".

Expected result and the reason for favourites: pending (see questions).

## Business rules

- Favourites belong to the whole household, not to each person. When one member marks a recipe as favourite, both members see it as favourite.

## Acceptance criteria

### Happy path

- Given a recipe in the household's recipe book that is not a favourite, when one member marks it as favourite, then both members see it as favourite.

Further criteria (unmarking, errors, edge cases) are pending until the remaining rules are confirmed.

## Out of scope

None confirmed yet. See proposal 4.

## Confirmed decisions

- Favourites are shared by the whole household (round 1, question 1, confirmed by the user: "if one marks a recipe, both see it").

## Pending proposals

Round 1, still pending (reply "ok" to confirm the rest):

2. **Benefit:** the household can quickly find the recipes they like most, by viewing only the favourites. (No source states the purpose; this is a guess.)
3. **Unmarking:** a favourite can be unmarked at any time, and the recipe stays in the recipe book. There is no limit on how many recipes can be favourites.
4. **Scope:** favourites do not influence menu planning or the shopping list in this story (for example, no suggestions from favourites). That would belong to "Plan the weekly menu". Out of scope: ranking, rating, folders or tags.
5. **Edge case:** if a favourite recipe is deleted, it disappears from the favourites as well.

## Open questions

All blocking, because each one could change who can do what, the benefit or the scope:

1. **Contradiction, blocks everything else:** the user first confirmed that favourites are shared by the household (both see them), then said that each person has their own favourites and the other person does not see them. Which one wins? Until it is answered, the confirmed decision above stays as it is, and the criteria and the other proposals may change with the answer (for example, proposal 3 on who can unmark, and the benefit in proposal 2).

2. What is the favourite for: finding it quickly, prioritising it when planning the menu, or something else? (proposal 2)
3. Can it be unmarked, and is there any limit? (proposal 3)
4. Should favourites affect menu planning or the shopping list now? (proposal 4)
5. What happens to a favourite when its recipe is deleted? (proposal 5)

## Dependencies

"Shared recipe book" (sibling item): favourites apply to recipes that exist in the shared collection. Its status is unknown, so the dependency is to be confirmed.
