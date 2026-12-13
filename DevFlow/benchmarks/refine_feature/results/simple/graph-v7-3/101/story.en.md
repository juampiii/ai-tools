# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a two-person household (the owner or their partner), I want to mark recipes as favourites and filter the recipe list to show only them, so that we find the recipes we cook most without scrolling the whole book.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today they have to scroll the whole recipe book to find the recipes they cook most.

## Business rules
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe as favourite.
- Marking and unmarking is done from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as favourite for the whole household.
- Given a recipe marked as favourite by one person, when their partner views that recipe, then it appears as favourite for the partner too.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the favourite mark is removed for both people.
- Given a household with some favourite recipes, when a person filters the recipe list to show only favourites, then only the household's favourite recipes are listed.
- Given a household with any number of favourites, when a person marks another recipe as favourite, then it is marked, since there is no limit.

### Errors

### Edge cases
- Given a recipe that is a favourite, when it is deleted from the recipe book, then it no longer appears among the favourites.

## Out of scope
- The result when both people mark or unmark the same recipe at almost the same time.
- What happens to the household's favourite recipes, and to access to them, when one person leaves the household or the household is dissolved.
- What the person sees, and how they know whether the recipe was marked, when marking or unmarking fails (for example, because of a connection failure).
- What the person sees when filtering by favourites and none is marked yet.
- Whether a recipe unmarked while the favourites filter is active disappears from the list immediately or stays visible until the filter changes or reloads.
- Any effect of favourites on the weekly menu or the shopping list.

## Confirmed decisions
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Success is: they find the recipes they cook most without scrolling the whole book.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.
