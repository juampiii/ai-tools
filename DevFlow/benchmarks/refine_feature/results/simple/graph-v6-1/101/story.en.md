# Mark a recipe as favourite

**Work item:** #101
**Status:** Needs refinement

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourite and filter the recipe list to show only favourites, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today they have no way to single out the recipes they cook most, so they have to scroll the whole recipe book to find them. This story belongs to epic #33, "Shared household meal planning and shopping".

## Business rules
- Favourites belong to the household. If one person marks a recipe, both people see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- A recipe is either marked or not marked, with no levels.
- There is no limit on the number of favourites.
- The recipe list can be filtered to show only favourites.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is no longer marked as favourite.
- Given one person has marked a recipe as favourite, when the other person views that recipe or the recipe list, then they see it as favourite.
- Given a household with some favourite recipes, when either person filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given a household that already has favourites, when either person marks another recipe, then it is marked, because there is no limit on favourites.
- Given recipes are marked as favourite, when the weekly menu or the shopping list is viewed, then they are the same as they would be without favourites.

### Edge cases
- Given a recipe marked as favourite, when it is deleted from the recipe book, then it disappears from the favourites too.

## Out of scope
- What happens to the household's favourite recipes if one of the two people leaves the household or is unlinked, and whether they are kept for the person who stays.
- What the person sees when a recipe cannot be marked or unmarked (because of a failure or lack of connection).
- What is shown when filtering by favourites while none is marked yet.
- What happens if one person unmarks a recipe while the other is viewing it, or if both mark or unmark the same recipe at the same time.

## Confirmed decisions
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Favourites do not change the weekly menu or the shopping list.
- Success is: they find the recipes they cook most without scrolling the whole book.
- In scope: marking and unmarking a recipe from the recipe page with one tap, and filtering the recipe list to show only favourites.
- No limit on the number of favourites.
- A recipe is either marked or not marked, with no levels.
- If a recipe is deleted, it disappears from the favourites too.

## Open questions
- ¿Qué pasa con la marca de favorita cuando una receta se edita o se renombra? ¿Se conserva la marca?
