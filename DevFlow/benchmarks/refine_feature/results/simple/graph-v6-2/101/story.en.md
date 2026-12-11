# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a two-person household (the owner or their partner), I want to mark and unmark recipes as favourites and filter the recipe list to show only favourites, so that we find the recipes we cook most without scrolling the whole book.

## Context and problem
The owner and their partner share one household and keep their recipes in a shared book. This is part of epic #33, "Shared household meal planning and shopping", where they also plan the week's menu and get a shopping list from it. Without favourites, they have to scroll the whole recipe book to reach the recipes they cook most.

## Business rules
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites belong to the household. If one person marks a recipe, both people see it as a favourite.
- A recipe is marked or unmarked from the recipe page with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourite recipes.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it also disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe becomes a favourite after that one tap.
- Given a recipe that one person has marked as a favourite, when the other person views it, then they also see it as a favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite for either person.
- Given a recipe book with favourite and non-favourite recipes, when either person filters the recipe list by favourites, then only the favourite recipes are shown.

### Edge cases
- Given a favourite recipe, when the recipe is deleted, then it no longer appears among the favourites.
- Given a favourite recipe that is in the weekly menu, when it is unmarked as a favourite, then the weekly menu and the shopping list stay unchanged.
- Given any number of recipes already marked as favourites, when a person marks another recipe, then it is marked, because there is no limit.

## Out of scope
- What happens to the favourite recipes if the couple stops sharing the household or one person loses access, including whether they are kept for whoever keeps the recipe book.
- What the person sees when a recipe cannot be marked or unmarked, for example because of a failure or because the recipe no longer exists.
- What the person sees when they filter the list by favourites and there are none.
- Whether a favourite recipe stays a favourite when it is edited.
- The final state when both people mark and unmark the same recipe at almost the same time.

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as a favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list.
- Success is that they find the recipes they cook most without scrolling the whole book.
- There is no limit to the number of favourite recipes.
- If a recipe is deleted, it also disappears from the favourites.
- Unmarking a favourite recipe does not change the weekly menu or the shopping list.
