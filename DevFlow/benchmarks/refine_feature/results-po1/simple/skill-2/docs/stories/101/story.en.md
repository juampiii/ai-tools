# Mark a recipe as favourite

**Work item:** #101 (no link available: tracker not accessible in this run)
**Status:** Ready for technical planning

## User story

As a member of the household, I want to mark a recipe as favourite and filter the recipe list to show only favourites, so that I can find the recipes we cook most without going through the whole recipe book.

## Context and problem

- From the work item #101: only the title, "Mark a recipe as favourite". No description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".
- Problem (confirmed by the user): finding the recipes the household cooks most requires going through the whole recipe book. Expected result: the household can mark those recipes and see only them.

## Business rules

- A favourite belongs to the household, not to a person. If one of the two people marks a recipe, both see it as favourite.
- Either of the two people can mark and unmark a recipe as favourite.
- A recipe is marked or unmarked from its own page, with a single tap.
- The recipe list can be filtered to show only favourite recipes.
- When a favourite recipe is deleted, it also disappears from the favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria

### Happy path

- Given a recipe that is not a favourite, when either person marks it from its page with one tap, then the recipe is a favourite for the whole household.
- Given a recipe marked as favourite by one person, when the other person looks at it, then they see it as favourite.
- Given a favourite recipe, when either person unmarks it from its page with one tap, then it is no longer a favourite for the household.
- Given a recipe list with favourite and non-favourite recipes, when a person filters by favourites, then only the favourite recipes are shown.
- Given a weekly menu and its shopping list, when a recipe is marked or unmarked as favourite, then the menu and the shopping list stay the same.

### Edge cases

- Given a favourite recipe, when it is deleted, then it no longer appears when filtering by favourites.

## Out of scope

- What happens when marking a recipe that is already a favourite.
- How favourite recipes are visually marked in the recipe list.
- What the person sees when filtering by favourites and there are none.
- Any effect of favourites on the weekly menu or the shopping list (they change neither).

## Confirmed decisions

- The favourite is the household's, shared by both people.
- Both can mark and unmark from the recipe page with one tap.
- Benefit: finding the most cooked recipes without going through the whole recipe book.
- The recipe list can be filtered to show only favourites.
- Favourites do not affect the weekly menu or the shopping list.
- A deleted recipe also disappears from the favourites.
- The four points listed under "Out of scope" were left out by the user for now.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- "Shared recipe book": there must be recipes in the household's recipe book to mark and filter. When one is deleted, its favourite mark disappears with it.
