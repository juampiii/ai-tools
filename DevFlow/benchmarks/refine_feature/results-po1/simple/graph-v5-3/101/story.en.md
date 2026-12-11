# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a person in a shared household, I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without going through the whole recipe book.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it (epic #33, "Shared household meal planning and shopping"). Today they have to go through the whole recipe book to find the recipes they cook most often. Favourites let them reach those recipes faster. Favourites do not change the weekly menu.

## Business rules
- Both people in the household can mark and unmark recipes as favourites.
- Favourites are shared by the whole household, not personal to each person.
- There is no limit on the number of favourite recipes.
- When a recipe is deleted, it also disappears from the favourites.
- Favourites do not modify the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps once on the recipe page, then the recipe appears as a favourite for both people in the household.
- Given a recipe that is a favourite, when either person unmarks it, then it is no longer a favourite for either person in the household.
- Given a household with some favourite recipes, when a person filters the recipe list to show only favourites, then only the favourite recipes are shown.
- Given a household with any number of favourite recipes, when a person marks another recipe as a favourite, then it is marked, because there is no limit.
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.

## Out of scope
- What the person sees, and how they learn that nothing was saved, when marking or unmarking a recipe cannot be completed (for example, because the other person deleted it at that moment, or because of a failure).
- The result when both people mark or unmark the same recipe at almost the same time.
- What is shown when the list is filtered by favourites and there are none.
- Whether a deleted recipe that is created again becomes a favourite again or starts unmarked.

## Confirmed decisions
- Both people in the household can mark and unmark recipes as favourites, and favourites are shared by the whole household.
- The benefit is finding the recipes they cook most faster, without going through the whole recipe book. Favourites are not meant to change the weekly menu.
- With one tap on the recipe page, the recipe appears as a favourite for both people in the household. The recipe list can also be filtered to show only favourites.
- The story includes marking and unmarking a recipe, and filtering the list to show only favourites, because without the filter the goal of finding them without going through the whole recipe book is not met. The weekly menu and the shopping list are left out, because favourites do not modify them.
- There is no limit on the number of favourites. If a recipe is deleted, it also disappears from the favourites.
