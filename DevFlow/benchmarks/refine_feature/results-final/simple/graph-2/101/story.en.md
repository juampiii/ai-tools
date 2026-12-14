# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourites, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Finding the recipes they cook most currently means scrolling the whole recipe book. Favourites let them reach those recipes quickly.

## Business rules
- Favourites belong to the household. If one person marks a recipe as favourite, both people see it as favourite.
- Either person can mark and unmark a recipe as favourite from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as favourite.
- Given a recipe marked as favourite by one person, when the other person views it, then it is shown as favourite for them too.
- Given a favourite recipe, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite for either person.
- Given a recipe list that contains favourite and non-favourite recipes, when the person filters the list to show only favourites, then only the favourite recipes are shown.

### Edge cases
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.
- Given a household with any number of favourites, when the person marks another recipe as favourite, then it is marked, because there is no limit.
- Given recipes marked or unmarked as favourite, when the person looks at the weekly menu and the shopping list, then these are unchanged by the favourites.

## Out of scope
- What happens to the household's favourite recipes, and to a person's access to them, when one of the two people leaves or unlinks from the household.
- What the person sees when a recipe cannot be marked or unmarked, for example because of a connection failure or because the recipe no longer exists.
- The result when both people mark or unmark the same recipe at the same time, or when one marks a recipe as favourite while the other deletes it.
- What the person sees when filtering by favourites and the household has none.

## Confirmed decisions
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Success is: they find the recipes they cook most without scrolling the whole book.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.
