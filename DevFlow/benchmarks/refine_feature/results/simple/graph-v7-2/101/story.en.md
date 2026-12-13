# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.

Today they have to scroll the whole recipe book to find the recipes they cook most. The feature is successful if they can find those recipes without scrolling the whole book.

## Business rules
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household. If one person marks a recipe, both see it as a favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps to mark it on the recipe page, then the recipe is shown as a favourite.
- Given a recipe that is a favourite, when either person taps to unmark it on the recipe page, then the recipe is no longer shown as a favourite.
- Given one person has marked a recipe as a favourite, when the other person views that recipe, then it is shown to them as a favourite too.
- Given a recipe book with favourite and non-favourite recipes, when either person filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given favourite recipes exist, when the weekly menu or the shopping list is produced, then they are the same as they would be without favourites.

### Edge cases
- Given the household already has favourites, when either person marks another recipe, then it is marked as a favourite, because there is no limit.
- Given a recipe is a favourite, when it is deleted, then it is no longer among the favourites and no longer appears in the favourites filter.

## Out of scope
- What happens to the household's favourite recipes if one of the two people leaves the household or unlinks from the couple.
- What the person sees when a recipe cannot be marked or unmarked (for example, the action fails or the recipe no longer exists).
- The result when both people mark or unmark the same recipe at almost the same time.
- What the person sees when filtering by favourites and there are no favourite recipes.
- Whether a favourite recipe that is modified (for example, renamed) stays a favourite and appears in the favourites filter.

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Success is: they find the recipes they cook most without scrolling the whole book.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.
