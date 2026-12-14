# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark and unmark recipes as favourites and filter the recipe list to show only favourites, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. Finding the recipes they cook most currently means scrolling the whole recipe book. Favourites let them reach those recipes quickly.

## Business rules
- Both the owner and their partner can mark recipes as favourites, with the same permissions.
- Favourites belong to the household. If one person marks a recipe, both people see it as a favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- Either person can remove the mark from a recipe that the other person marked.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps to mark it on the recipe page, then the recipe is a favourite for the whole household.
- Given a favourite recipe, when either person taps to unmark it on the recipe page, then the recipe is no longer a favourite for either person.
- Given a recipe that one person marked as a favourite, when the other person opens it or finds it in the recipe list, then it appears as a favourite.
- Given a recipe book with favourite and non-favourite recipes, when either person filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given favourite recipes exist, when the weekly menu or the shopping list is produced, then they are not changed by the favourite marks.

### Edge cases
- Given a household that already has favourites, when a person marks another recipe, then it is marked, because there is no limit on the number of favourites.
- Given a favourite recipe, when it is deleted from the shared recipe book, then it disappears from the favourites too.

## Out of scope
- The expected result when both people mark or unmark the same recipe at almost the same time.
- What happens to favourite recipes if the couple stops sharing the household or the recipe books are separated.
- What the person sees when a recipe cannot be marked or unmarked (for example, because of a failure or no connection).
- What the person sees when filtering by favourites and none are marked yet.
- Whether a favourite recipe stays a favourite when it is modified (for example, a change of name or ingredients), and whether a deleted recipe that is created again is a favourite again or starts without the mark.

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as a favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites.
- Success is: they find the recipes they cook most without scrolling the whole book. Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.
- A recipe marked by one person appears as a favourite for both, and either of them can remove the mark.
