# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourite and filter the recipe list to show only favourites, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today they have to scroll the whole recipe book to find the recipes they cook most. Success is that they find those recipes without scrolling the whole book.

## Business rules
- Both the owner and their partner can mark recipes as favourite.
- Favourites belong to the household. Both people see the same favourite recipes.
- Either person can mark or unmark a recipe from the recipe page, with one tap.
- If either person unmarks a recipe, it stops being a favourite for both.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourite recipes.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps to mark it on the recipe page, then the recipe is shown as a favourite.
- Given a recipe marked as favourite by one person, when the other person opens the household's recipes, then that recipe is shown as a favourite for them too.
- Given a favourite recipe, when either person taps to unmark it on the recipe page, then it is no longer a favourite for either person.
- Given a recipe book with favourite and non-favourite recipes, when a person filters the recipe list by favourites, then only the favourite recipes are shown.
- Given a household that has already marked some recipes as favourite, when a person marks another recipe, then it is marked, because there is no limit.

### Edge cases
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.

## Out of scope
- Favourites do not change the weekly menu or the shopping list.
- What happens to the favourite recipes, and who keeps access to them, if the partner stops being part of the household or the household is dissolved.
- What the person sees when a recipe cannot be marked or unmarked, for example because of a connection failure or because the recipe no longer exists.
- The result when both people mark or unmark the same recipe at the same time.
- What the person sees when the list is filtered by favourites and none is marked.
- Whether a favourite recipe keeps its favourite status when it is modified.
- Whether a deleted recipe is a favourite again when it is restored or recreated.

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourite.
- Favourites are shared by the household: both see the same favourite recipes.
- Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites.
- Success is that they find the recipes they cook most without scrolling the whole book.
- If a recipe is deleted, it disappears from the favourites too.
- Favourites belong to the household, so if either person unmarks a recipe, it stops being a favourite for both.
- There is no limit to the number of favourite recipes.
