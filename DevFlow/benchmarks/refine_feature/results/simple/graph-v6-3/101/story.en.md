# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourites and filter the recipe list to show only favourites, so that I find the recipes we cook most without scrolling the whole book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. Without favourites, finding the recipes they cook most means scrolling the whole recipe book.

## Business rules
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites belong to the household. If one person marks a recipe, both see it as a favourite.
- A person marks or unmarks a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit on the number of favourite recipes. Any recipe can be marked.
- Deleting a recipe also removes it from the favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe becomes a favourite for the household.
- Given a recipe that one person marked as a favourite, when the other person views it, then it shows as a favourite.
- Given a favourite recipe, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite for the household.
- Given a household with favourite recipes, when a person filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given a household with favourite recipes, when a person uses the favourites filter, then they can find the recipes they cook most without scrolling the whole book.

### Edge cases
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.
- Given any number of recipes in the household, when a person marks them all as favourites, then every one is accepted as a favourite.
- Given a recipe marked or unmarked as a favourite, when the weekly menu and the shopping list are reviewed, then they are unchanged by that action.

## Out of scope
- What happens to the household's favourite recipes, and who keeps access to them, if the partner leaves the household or they separate.
- What the person sees and what the final result is when a recipe cannot be marked or unmarked as a favourite (because of a failure or because the other person changed it at the same time), or when both people mark or unmark the same recipe at almost the same time.
- What the person sees when they filter by favourites and there are none.

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as a favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites.
- Success is: they find the recipes they cook most without scrolling the whole book.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit: all the recipes the household wants can be marked as favourites.
- When a recipe is deleted, it also disappears from the favourites. Editing, renaming and duplicating recipes are out of scope for now.
