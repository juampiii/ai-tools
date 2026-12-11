# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a two-person household, I want to mark a recipe as favourite and filter the recipe list to show only favourites, so that I can quickly find the recipes we cook most without browsing the whole recipe book.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". In that epic, two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. Today there is no way to single out the recipes they cook most. They have to go through the whole recipe book to find them.

## Business rules
- Favourites are shared by the household. Both people see the same favourites.
- Both people in the household can mark and unmark a recipe as favourite.
- A recipe is marked or unmarked with one tap from the recipe page.
- The recipe list can be filtered to show only favourites.
- There is no limit on the number of favourites.
- If a recipe is deleted, it also disappears from the favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite.
- Given a recipe marked as favourite by one person, when the other person in the household views the recipes, then they see it as a favourite too.
- Given a household with favourite recipes, when a person filters the recipe list by favourites, then only the favourite recipes are shown.
- Given a household that already has favourites, when a person marks another recipe as favourite, then it is marked without any limit on the number of favourites.
- Given a recipe is marked or unmarked as favourite, when the person views the weekly menu and the shopping list, then neither has changed because of it.

### Edge cases
- Given a recipe that is a favourite, when it is deleted, then it no longer appears among the favourites.

## Out of scope
- What the person sees when filtering by favourites and there are none yet.
- What the person sees, and the state the recipe is left in, when the favourite change cannot be saved or the recipe no longer exists when it is marked.
- The expected result when both people mark or unmark the same recipe at almost the same time.

## Confirmed decisions
- Favourites are shared by the household, not kept per person.
- The expected benefit is to quickly find the recipes they cook most, without going through the whole recipe book.
- This story covers marking and unmarking with one tap from the recipe page, and filtering the list to show only favourites.
- Favourites do not change the weekly menu or the shopping list, so that is not part of this story.
- Both people in the household can mark and unmark a recipe as favourite.
- There is no limit on the number of favourites.
- If a recipe is deleted, it also disappears from the favourites.
