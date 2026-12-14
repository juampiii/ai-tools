# Mark a recipe as favourite

**Work item:** #101
**Status:** Needs refinement

## User story
As a member of a household, I want to mark a recipe as favourite, so that I find the recipes we cook most without scrolling the whole book.

## Context and problem
The recipe book can be long. Household members want to find the recipes they cook most without scrolling the whole book. Success is that they can find those recipes quickly.

## Business rules
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person marks it as favourite from the recipe page with one tap, then the recipe is shown as favourite to both people in the household.
- Given a recipe that is a favourite, when either person unmarks it from the recipe page with one tap, then the recipe is no longer shown as favourite to either person.
- Given a household with favourite recipes, when a person filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given a household with any number of favourites, when a person marks another recipe as favourite, then it is accepted, because there is no limit.
- Given a favourite recipe, when it is marked or unmarked, then the weekly menu and the shopping list stay unchanged.

### Edge cases
- Given a favourite recipe, when the recipe is deleted, then it disappears from the favourites too.

## Out of scope
- Behaviour when marking again a recipe that is already a favourite, or when trying to mark a recipe that is no longer available.
- What the person sees when a recipe cannot be marked or unmarked as favourite (for example, because of a connection failure or because the recipe no longer exists).

## Confirmed decisions
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- The benefit is that they find the recipes they cook most without scrolling the whole book.
- Success is: they find the recipes they cook most without scrolling the whole book.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.

## Open questions
- If a person leaves the household or the accounts are separated, what happens to the household's favourite recipes?
- What happens to the favourites if a recipe is unpublished or becomes private?
