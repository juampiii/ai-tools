# Mark a recipe as favourite

**Work item:** #101 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that I can find the recipes we cook most often quickly.

## Context and problem

- From the tracker extract: work item #101 has only a title, no description.
- From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items, by title only: "Shared recipe book"; "Plan the weekly menu".
- The household wants to pick out the recipes they cook most often and reach them quickly among all the recipes they keep.

## Business rules

- Favourites belong to the household and are shared: if either person marks a recipe as favourite, both see it as a favourite.
- Either person can mark and unmark a recipe as favourite, from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- If a recipe is deleted, it also disappears from the favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria

### Happy path

- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe becomes a favourite for the whole household.
- Given a favourite recipe, when either person taps the favourite control on the recipe page, then the recipe stops being a favourite for the whole household.
- Given a recipe marked as favourite by one person, when the other person opens it, then it appears as a favourite.
- Given a recipe list with favourites, when the person filters by favourites, then only the favourite recipes are shown.

### Edge cases

- Given a favourite recipe, when it is deleted, then it no longer appears in the favourites filter.
- Given many recipes marked as favourite, when another is marked, then it is accepted (there is no limit).
- Given a recipe marked or unmarked as favourite, when the weekly menu and the shopping list are checked, then they are unchanged.

## Out of scope

- Any effect of favourites on the weekly menu or the shopping list (for example, suggesting favourites when planning).
- A visible favourite mark on recipes in the recipe list (outside the filter), for now.
- A specific message or screen when the favourites filter has no results, for now.

## Confirmed decisions

- Favourites are shared by the household.
- The benefit is finding the most-cooked recipes quickly.
- Either person can mark and unmark from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- No limit on favourites; a deleted recipe leaves the favourites; favourites do not affect the menu or shopping list.
- The visible mark in the list and the empty-filter message are left out of this story, by the user's decision.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- "Shared recipe book": favourites apply to recipes kept in the recipe book, so the recipes must exist. The order of delivery is decided during technical planning.
