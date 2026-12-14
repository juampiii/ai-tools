# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourite, so that I find the recipes we cook most without scrolling the whole book.

## Context and problem
The owner and their partner share one household and keep their recipes in a shared recipe book (epic #33, "Shared household meal planning and shopping"). To reach the recipes they cook most, they currently have to scroll the whole book.

## Business rules
- Both the owner and their partner can mark recipes as favourite, with the same permissions.
- Favourites belong to the household. If one person marks a recipe, both people see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as favourite with that one tap.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite.
- Given one person has marked a recipe as favourite, when the other person views that recipe or the recipe list, then they see it as favourite.
- Given the household has favourite recipes, when either person filters the recipe list to show only favourites, then only the favourite recipes are listed.

### Edge cases
- Given the household already has favourite recipes, when either person marks another recipe as favourite, then it is marked, because there is no limit.
- Given a recipe is a favourite, when it is deleted, then it no longer appears among the favourites.

## Out of scope
- Favourites do not change the weekly menu or the shopping list.
- What happens to the favourite recipes if the partner leaves the household or the household is dissolved.
- What the user sees when a recipe cannot be marked or unmarked (for example because of a failure, or because the other person has just deleted it).
- The result when both people mark or unmark the same recipe at the same time.
- What is shown when filtering by favourites and there are none.
- What happens to the favourite mark when someone edits a recipe (for example, changes its name or ingredients).

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourite.
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites.
- Success is that they find the recipes they cook most without scrolling the whole book. Favourites do not change the weekly menu or the shopping list.
- In scope: either person can mark and unmark a recipe from the recipe page, with one tap, and the recipe list can be filtered to show only favourites. Out of scope: favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.
