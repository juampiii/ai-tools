# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourites, so that we can quickly find the recipes we cook most without browsing the whole recipe book.

## Context and problem
Work item #101 belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today there is no way to single out the recipes they cook most, so they have to go through the whole recipe book to find them.

## Business rules
- Both people in the household, the owner and their partner, can mark recipes as favourites.
- A recipe can be marked or unmarked as favourite with one tap from its page.
- The recipe list can be filtered to show only favourites.
- There is no limit on the number of favourites.
- Favourites belong to the household, not to each person. If one person marks or unmarks a recipe, the other sees the same state.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, its favourite mark disappears too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on its page, then the recipe is marked as a favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on its page, then the recipe is no longer a favourite.
- Given one person has marked a recipe as favourite, when the other person views that recipe, then it is shown as a favourite.
- Given one person has unmarked a favourite recipe, when the other person views that recipe, then it is shown as not a favourite.
- Given some recipes are favourites, when a person filters the recipe list by favourites, then only the favourite recipes are shown.
- Given a household with any number of favourites, when a person marks another recipe, then it is marked with no limit applied.
- Given a recipe is marked or unmarked as favourite, when the weekly menu and shopping list are viewed, then they are unchanged.

### Errors
- Given a favourite recipe is deleted, when the recipe book is viewed, then the recipe and its favourite mark no longer appear, including in the favourites filter.

### Edge cases
- Given both people change the favourite state of the same recipe, when the changes are saved, then there is a single household state and both people see the same one.

## Out of scope
- What the person sees when filtering by favourites and there are none yet.
- What the person sees when marking or unmarking a recipe as favourite cannot be saved.
- Sorting the recipe list by favourites.
- Showing favourite counters.
- Favourites per person.
- What happens to the favourite mark when a recipe stops being shared.

## Confirmed decisions
- Both people in the household, the owner and their partner, can mark recipes as favourites.
- The benefit is finding quickly the recipes they cook most, without going through the whole recipe book.
- They can mark and unmark a recipe with one tap from its page, and filter the list to see only favourites. There is no limit on favourites. Favourites do not change the weekly menu or the shopping list.
- Favourites are shared by the whole household: if one person marks or unmarks a recipe, the other sees the same state.
- Sorting the list by favourites and showing counters are out of scope for now. Favourites are not per person: they belong to the household, so if one person marks a recipe, both see it as a favourite.
- If a recipe is deleted, its favourite mark disappears too. What happens if the recipe stops being shared is out of scope for now.
