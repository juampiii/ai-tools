# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (either of the two people who share it), I want to mark a recipe as favourite, so that I can find the household's preferred recipes quickly by seeing only the favourites in the recipe book.

## Context and problem

- From the tracker: work item #101 has only a title, "Mark a recipe as favourite"; there is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu". This story must not overlap with them.
- Expected result (confirmed): the household can flag recipes as favourites and view only the favourites in the recipe book.

## Business rules

- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- There is no limit to the number of favourites.
- Favourites do not change the weekly menu or the shopping list.
- If a favourite recipe is deleted, it disappears from the favourites too.

## Acceptance criteria

Drafted from confirmed decisions only. Criteria on which recipes can be marked and on the default state wait for P4.

### Happy path

- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is shown as favourite to both people.
- Given a recipe that is a favourite, when either person taps the same control on the recipe page, then the recipe is no longer shown as favourite to either person.
- Given several favourite recipes, when a person views the favourites in the recipe book, then only the favourite recipes are listed.

### Errors

- None for this story: behaviour when the change cannot be saved is out of scope for now.

### Edge cases

- Given a household with many favourites, when another recipe is marked, then it is marked; there is no limit.
- Given a favourite recipe, when the weekly menu is planned or the shopping list is obtained, then the result is the same as if the recipe were not a favourite.
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.

## Out of scope

- Favourites changing the weekly menu or the shopping list.
- Rating or ranking recipes, several kinds of favourite lists, and using favourites to suggest meals when planning the menu (out of scope for now).
- Behaviour when saving the change fails (out of scope for now).

## Confirmed decisions

- Favourites are shared by the household; either person can mark or unmark any recipe and both see the same favourites.
- The benefit is to find preferred recipes quickly, by seeing only the favourites in the recipe book.
- Either person marks and unmarks a recipe from the recipe page, with one tap; no limit on the number of favourites; favourites do not change the weekly menu or the shopping list.
- A deleted favourite recipe disappears from the favourites too.
- Round 4: the exclusions listed in P3 and the error behaviour (P6) are out of scope for now.

## Pending proposals

Round 4. An "ok" confirms only this.

1. **P4, pending confirmation:** Any recipe in the shared recipe book can be marked, a recipe is not a favourite by default, its favourite state is clearly visible, and unmarking leaves the recipe in the book.

## Open questions

- **Q1 (blocking).** Your reply to P4 repeated the one-tap rule, which was already confirmed, but did not say yes or no to the rest of P4. Can any recipe in the book be marked, and is a recipe not a favourite by default? This could change who can mark what, so it blocks closing.
- **Q2 (non-blocking).** Your "Out of scope for now" on P7 (repeated in round 5) does not say whether this story must wait for "Shared recipe book". I have not recorded it as a decision. It does not change the rules or the result, so the team can settle the delivery order during planning.

## Dependencies

- "Shared recipe book": favourites apply to recipes in the shared book. The delivery order is not decided here (Q2).
