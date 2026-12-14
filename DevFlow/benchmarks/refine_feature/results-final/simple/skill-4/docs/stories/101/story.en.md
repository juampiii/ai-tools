# Mark a recipe as favourite

**Work item:** #101 (no link provided)
**Status:** Ready for technical planning

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite and filter the recipe list to show only favourites, so that we find the recipes we cook most without scrolling the whole book.

## Context and problem

- From the tracker: work item #101 has only the title, no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu". This story does not overlap with them.
- Problem confirmed by the user: finding the most-cooked recipes means scrolling the whole recipe book.

## Business rules

- The favourite mark is shared by the household: if one person marks a recipe, the partner sees it as favourite too.
- Either person can mark and unmark a recipe as favourite from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria

### Happy path

- Given a recipe that is not a favourite, when either person taps the favourite control on its recipe page, then the recipe is marked as favourite and both people see it as favourite.
- Given a favourite recipe, when either person taps the same control once, then the recipe is no longer a favourite for both.
- Given some recipes are favourites, when a person filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given a recipe is marked as favourite, when the weekly menu and the shopping list are viewed, then they are the same as if it were not a favourite.

### Edge cases

- Given a favourite recipe, when it is deleted, then it no longer appears in the favourites filter.
- Given any number of favourites, when a person marks one more, then it is marked (there is no limit).

## Out of scope

- Favourites changing the weekly menu or the shopping list.
- Showing the favourite state in the regular recipe list (it is visible on the recipe page and through the filter).
- A specific message or behaviour when the favourites filter finds no recipes.
- Defining what happens to the favourite mark when a recipe is edited.
- Ordering or ranking favourites, and collections or categories of recipes.
- The delivery order relative to "Shared recipe book".

## Confirmed decisions

- Favourite is shared by the household, not personal.
- Marking and unmarking is one tap from the recipe page, by either person.
- The benefit is finding the most-cooked recipes quickly; the "favourites only" filter is part of this story.
- No limit on favourites; deleting a recipe removes it from favourites.
- Round 3: the user answered "out of scope for now" to the reading of the previous round and to the question about showing the state in the list, and "ok" to keeping all earlier decisions. Recorded as the exclusions listed under Out of scope.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- Needs recipes to exist in the recipe book ("Shared recipe book"). The delivery order is not decided in this story; the team handles it when planning.
