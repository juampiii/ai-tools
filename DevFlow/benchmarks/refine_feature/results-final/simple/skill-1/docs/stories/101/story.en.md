# Mark a recipe as favourite

**Work item:** #101 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that we can quickly find the recipes we like most.

## Context and problem

- From the tracker (work item #101): only the title "Mark a recipe as favourite"; there is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu". This story must not overlap with them.
- Expected result: the household can single out the recipes it likes most and see or list them easily in the recipe book.

## Business rules

- Either member of the household can mark and unmark any recipe as favourite.
- The favourite mark belongs to the household and is shared: if one person marks a recipe, both see it as favourite.
- A favourite is visible on the recipe, and the recipe book can be narrowed to show only favourites.
- A recipe can be unmarked at any time. There is no limit on the number of favourites.
- If a recipe is deleted, its favourite mark disappears with it.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria

### Happy path

- Given a recipe that is not a favourite, when either member marks it as favourite, then both members see it as favourite.
- Given a favourite recipe, when either member unmarks it, then both members see it as a normal recipe.
- Given some recipes are favourites, when a member narrows the recipe book to favourites, then only the favourite recipes are shown.
- Given the weekly menu and the shopping list, when a recipe is marked or unmarked as favourite, then the menu and the list stay exactly the same.

### Edge cases

- Given there are no favourites, when a member narrows the recipe book to favourites, then no recipes are shown.
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.
- Given any number of favourites, when a member marks one more, then it is accepted (there is no limit).

## Out of scope

- Using favourites to suggest or fill in the weekly menu, and any effect of favourites on the shopping list.
- Ordering or ranking favourites, and any rating system (for now).

## Confirmed decisions

- The favourite mark is shared by the household and either member can mark and unmark it (round 1, proposals 1 and 2).
- The benefit is finding the preferred recipes quickly, by seeing them marked and filtering the recipe book (proposal 3).
- Unmarking is always possible and there is no limit (proposal 4).
- Favourites do not change the weekly menu or the shopping list (user's answer to question 4).
- The favourite mark disappears when the recipe is deleted (proposal 6).
- Ordering or ranking favourites and any rating system are out of scope for now (round 2).

## Pending proposals

None

## Open questions

None

## Dependencies

- Needs recipes to exist in the recipe book, covered by "Shared recipe book". Favourites can only be marked on recipes that item provides.
