# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a shared household, I want to mark recipes as favourites and filter the recipe list to show only them, so that we find the recipes we cook most without scrolling the whole book.

## Context and problem
Two people (the owner and their partner) share one household and keep their recipes in a shared recipe book. This is part of epic #33, "Shared household meal planning and shopping". Today they have to scroll the whole book to find the recipes they cook most. Favourites let them mark those recipes and show only them.

## Business rules
- Both people in the household can mark and unmark recipes as favourites.
- Favourites belong to the household. There is one shared list, so if one person marks a recipe, both see it as a favourite.
- A person marks or unmarks a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourite recipes.
- If a recipe is deleted, it also disappears from the favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as a favourite and both people see it as a favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is unmarked and neither person sees it as a favourite.
- Given a household with favourite recipes, when a person filters the recipe list to show only favourites, then only the favourite recipes are listed.

### Edge cases
- Given a household that already has many favourite recipes, when a person marks another recipe as a favourite, then it is marked, because there is no limit.
- Given a favourite recipe, when it is deleted from the recipe book, then it also disappears from the favourites.
- Given a favourite recipe, when the weekly menu and the shopping list are viewed, then they are not changed by the recipe being a favourite.

## Out of scope
- What the person sees if a recipe cannot be marked or unmarked as a favourite, for example because of a failure or no connection.
- Which state is valid when both people mark and unmark the same recipe at the same time.
- What a person sees when filtering by favourites while no recipe is marked yet.
- Whether a favourite recipe keeps its mark when it is edited or renamed.
- What happens to the list of favourite recipes, and to each person's access to it, if one of the two people leaves the household or the shared household is dissolved.

## Confirmed decisions
- Both people in the household can mark and unmark recipes as favourites, and the list of favourites is shared by the household.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Success is that they find the recipes they cook most without scrolling the whole book.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit: the household can mark any number of recipes as favourites.
- If a recipe is deleted, it also disappears from the favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as a favourite.
