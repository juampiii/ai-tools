# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark a recipe as favourite and filter the recipe list to show only favourites, so that I find the recipes we cook most without scrolling the whole book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today they have to scroll the whole recipe book to find the recipes they cook most.

## Business rules
- Either person in the household can mark and unmark a recipe as favourite.
- Marking and unmarking is done from the recipe page, with one tap.
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- The recipe list can be filtered to show only favourites.
- There is no limit on the number of favourite recipes.
- Favourites do not change the weekly menu or the shopping list.
- When a recipe is deleted, it also disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page once, then the recipe is marked as favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page once, then the favourite mark is removed.
- Given one person has marked a recipe as favourite, when the other person views that recipe, then it shows as favourite for them too.
- Given a recipe list with some favourite recipes, when either person filters the list to show only favourites, then only the favourite recipes are listed.

### Edge cases
- Given a recipe that is a favourite, when it is deleted, then it no longer appears among the favourites or in the favourites filter.
- Given a household that already has many favourite recipes, when a person marks one more, then it is marked and no limit is applied.

## Out of scope
- Whether an edited favourite recipe keeps its favourite mark.
- What happens to the household's favourite recipes if the couple stops sharing the household or one of them leaves, and who keeps access to them.
- What the person sees and how the mark ends up when a recipe cannot be marked or unmarked, for example because of a connection failure.
- What the person sees when filtering by favourites and none are marked yet.
- Whether a recipe disappears immediately from a person's filtered list, or stays visible until refresh, when the other person unmarks it while the favourites filter is active.
- The final result (favourite or not) and what both people see when one person marks a recipe and the other unmarks it at almost the same time.

## Confirmed decisions
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- The recipe list can be filtered to show only favourites.
- Success is: they find the recipes they cook most without scrolling the whole book.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit on the number of favourite recipes.
- When a recipe is deleted, it also disappears from the favourites.
