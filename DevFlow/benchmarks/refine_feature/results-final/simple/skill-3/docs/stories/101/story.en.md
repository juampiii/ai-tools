# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Ready for technical planning

## User story

As a member of the household, I want to mark a recipe as favourite, so that we can quickly find the recipes we cook most often by viewing only our favourites within the recipe list.

## Context and problem

- From the tracker (work item #101): only the title "Mark a recipe as favourite"; there is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items, by title only: "Shared recipe book"; "Plan the weekly menu".

## Business rules

- Favourites are shared by the household: if either person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- There is no limit to the number of favourites.
- The recipe list can be filtered to show only favourites.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it stops appearing among the favourites.

## Acceptance criteria

### Happy path

- Given a recipe that is not a favourite, when either person taps to mark it from the recipe page, then the recipe is a favourite for both.
- Given a favourite recipe, when either person taps to unmark it from the recipe page, then it is no longer a favourite for either.
- Given several favourite recipes, when a person filters the recipe list to show only favourites, then only those recipes are shown.
- Given a recipe marked by one person, when the partner filters the recipe list to show only favourites, then that recipe is shown.

### Edge cases

- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.
- Given any number of favourites, when a person marks one more, then it is accepted (no limit).
- Given the weekly menu and the shopping list, when a recipe is marked or unmarked, then neither changes.

## Out of scope

- Any effect of favourites on the weekly menu or the shopping list.
- A visible mark on favourite recipes in the recipe list (out of scope for now).
- Handling of both people changing the same recipe at the same time (out of scope for now).

## Confirmed decisions

- Favourites are shared by the household, not personal.
- Benefit: quickly find the most cooked recipes by viewing only favourites in the recipe list.
- Mark and unmark from the recipe page, one tap, by either person; no limit.
- The recipe list can be filtered to show only favourites.
- Favourites do not affect the weekly menu or the shopping list.
- A deleted recipe stops appearing among favourites.
- A visible mark in the recipe list and simultaneous changes by both people are out of scope for now.

## Pending proposals

None.

## Open questions

None.
