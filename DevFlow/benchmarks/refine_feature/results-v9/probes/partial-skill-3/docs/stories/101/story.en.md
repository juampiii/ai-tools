# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that <benefit: pending>.

## Context and problem

From the tracker extract: work item #101 has only a title. It belongs to epic #33, "Shared household meal planning and shopping", where two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".

## Business rules

- Favourites belong to the whole household, not to each person: if one person marks a recipe as favourite, both people see it as favourite.

## Acceptance criteria

Pending: the rest depends on the answers to the open questions.

### Happy path

- Given a recipe that is not a favourite, when either member of the household marks it as favourite, then both members see it as a favourite.

## Out of scope

None confirmed yet. See pending proposals.

## Confirmed decisions

- Favourites are shared by the whole household (round 1, proposal 1, confirmed by the user).

## Pending proposals

Round 1, still pending confirmation (the "ok" only applies to what is answered explicitly):

2. Capability: a person can mark a recipe as favourite and unmark it later, and can see which recipes are favourites (for example, by filtering the recipe list to favourites only).
3. Benefit: find quickly the recipes the household cooks or likes most, without going through the whole recipe book.
4. Rules and edge cases: there is no limit on the number of favourites; marking an already favourite recipe changes nothing; if a recipe is deleted, it stops being a favourite.
5. Out of scope: using favourites when planning the weekly menu (e.g. suggesting them), favourites per person, and ranking or rating recipes. ("Favourites per person" is now consistent with the confirmed decision.)

## Open questions

Blocking:

1. How should favourites be used: only marked and viewed in the recipe list, or also in menu planning? (proposals 2 and 5)
2. What is the benefit for the household? (proposal 3)
3. Which rules apply to limits and to deleted recipes? (proposal 4)

## Dependencies

Probable dependency on "Shared recipe book" (recipes must exist before they can be marked). Not confirmed.
