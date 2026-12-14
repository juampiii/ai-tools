# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark a recipe as favourite and filter the recipe list to show only favourites, so that we can find the recipes we cook most without going through the whole recipe book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". In that epic, two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and get a shopping list from it. Work item #101 has only a title, with no description. Without a way to single out the recipes they cook most, the household has to go through the whole recipe book to find them. Success means they can find those recipes without going through the whole book.

## Business rules
- Both the owner and their partner can mark and unmark a recipe as favourite.
- Favourites belong to the household. If one person marks a recipe, both people see it as a favourite.
- A person marks or unmarks a recipe from the recipe page with one tap.
- The recipe list can be filtered to show only favourite recipes.
- There is no limit on the number of favourite recipes.
- If a recipe is deleted, it also disappears from the favourites.
- Favourites do not affect weekly menu planning or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when the owner or their partner taps the favourite control on the recipe page, then the recipe is marked as favourite and both people see it as a favourite.
- Given a favourite recipe, when the owner or their partner taps the favourite control on the recipe page, then the recipe is no longer a favourite for either person.
- Given a recipe list with some favourite recipes, when a person filters the list by favourites, then only the favourite recipes are shown.
- Given a recipe that one person has marked as favourite, when the other person views the recipe list or the recipe page, then the recipe appears as a favourite.

### Edge cases
- Given a household that already has many favourite recipes, when a person marks another recipe as favourite, then it is marked, because there is no limit.
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.

## Out of scope
- What happens to the favourite recipes if the partner leaves the household or the household is dissolved, including who keeps access to them and who loses it.
- What the person sees when a recipe cannot be marked or unmarked, for example because of a failure or because the other person has just changed it.
- What the person sees when filtering by favourites while there are none yet.
- The final result when both people mark or unmark the same recipe at the same time.
- Whether a favourite recipe stays a favourite when it is edited, for example if its name or ingredients change.

## Confirmed decisions
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as a favourite.
- The recipe list can be filtered to show only favourites. Success is that they find the recipes they cook most without going through the whole book.
- Either person can mark and unmark a recipe from the recipe page with one tap, and the recipe list can be filtered to show only favourites.
- There is no limit: as many favourite recipes as wanted can be marked.
- If a recipe is deleted, it also disappears from the favourites.
- This story is limited to marking and unmarking favourite recipes and filtering the recipe list by favourites. It does not affect weekly menu planning or the shopping list.
