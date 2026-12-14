# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that <benefit: pending confirmation, see question 2>.

## Context and problem

From the tracker extract: work item #101 has only a title and no description. It belongs to epic #33, "Shared household meal planning and shopping", where two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Sibling items: "Shared recipe book" and "Plan the weekly menu" (titles only).

The problem this story solves and the expected result are not yet confirmed.

## Business rules

None confirmed yet.

## Acceptance criteria

Pending: they will be written once the business rules are confirmed.

## Out of scope

None confirmed yet. See the pending proposals.

## Confirmed decisions

- None yet.

## Pending proposals

Round 1 (all **pending confirmation**; an "ok" confirms all of them):

1. **Whose favourites (blocking).** Discarded: the user rejected the proposal that the favourite mark is shared by the household. The alternative is still not confirmed, see open question 1.
2. **Benefit (blocking).** Favourites let the household find their preferred recipes quickly, by seeing the mark in the recipe book and filtering the book to show only favourites. No basis in the tracker for anything more.
3. **Unmarking.** A favourite can be unmarked at any time, with the same action used to mark it.
4. **Scope.** There is no limit on the number of favourites. Using favourites when planning the weekly menu or building the shopping list is out of scope (it belongs to "Plan the weekly menu" if the user wants it).
5. **Edge cases.** If a favourite recipe is deleted, it simply disappears from the favourites. If both partners change the mark at nearly the same time, the last action wins.

## Open questions

1. Since the shared favourite mark was rejected, how should favourites work between the two partners? (blocking: it changes who can do what and what each person sees)
2. What is the benefit the household expects from favourites? (blocking, see proposal 2)
3. Should favourites influence the menu planning or the shopping list? (blocking: it changes the scope, see proposal 4)

## Dependencies

- "Shared recipe book": favourites apply to recipes that exist in the shared recipe book. The relationship between the two items still needs to be confirmed by the user (for example, whether this story can be delivered before the recipe book).
