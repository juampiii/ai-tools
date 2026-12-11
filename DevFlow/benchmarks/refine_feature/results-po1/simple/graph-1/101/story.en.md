# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household that shares a recipe book, I want to mark and unmark a recipe as favourite with a single tap and filter the recipe list to show only favourites, so that I can find the recipes we cook most quickly without going through the whole book.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it (epic #33, "Shared household meal planning and shopping"). Today they have to go through the whole recipe book to find the recipes they cook most. This story lets the household mark favourites and view only those in the recipe list.

## Business rules
- Favourites belong to the household. If one person marks a recipe, both people see it as a favourite.
- Both people in the household can mark and unmark a recipe as favourite.
- Marking or unmarking is a single tap from the recipe page.
- There is no limit to the number of favourites.
- If a recipe is deleted from the recipe book, it also disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person in the household taps to mark it from the recipe page, then the recipe becomes a favourite.
- Given a recipe that is a favourite, when either person in the household taps to unmark it from the recipe page, then the recipe is no longer a favourite.
- Given one person has marked a recipe as favourite, when the other person opens that recipe, then they see it as a favourite.
- Given the household has favourite recipes, when a person filters the recipe list to show only favourites, then only the household's favourite recipes are shown.

### Edge cases
- Given a household that already has favourites, when a person marks another recipe, then it is marked, because there is no maximum number of favourites.
- Given a recipe that is a favourite, when it is deleted from the recipe book, then it also disappears from the favourites.

## Out of scope
- How the favourites filter is turned on and off in the recipe list, and whether the list shows which recipes are favourites when it is not filtered.
- What happens if the favourite change cannot be saved, for example whether the person is told the change was not applied and the recipe keeps its previous state.
- What is shown when filtering by favourites and the household has none yet.
- Prioritising favourites when planning the weekly menu, and using them in menu planning. Favourites do not change the weekly menu or the shopping list.
- The message or indicator that confirms a favourite change.
- The resulting state when both people change the same recipe at almost the same time.
- What the second person sees when trying to mark a recipe that has already been deleted.

## Confirmed decisions
- Both people in the household can mark and unmark a recipe as favourite.
- Favourites are shared by the whole household.
- The benefit is finding the recipes the household cooks most more quickly in the recipe book, without going through the whole book.
- Scope includes marking and unmarking with a single tap from the recipe page, and filtering the recipe list to show only favourites. Using favourites when planning the menu is out of scope for now.
- There is no limit on the number of favourites. If one person marks a recipe, both see it as a favourite, and either can mark or unmark it.
- If a recipe is deleted, it also disappears from the favourites.
- Marking or unmarking is a single tap from the recipe page, and the other person sees the recipe as a favourite. The message or indicator that confirms the change is out of scope for now.
- The resulting state when both people change the same recipe at the same time, and what the second person sees when trying to mark an already deleted recipe, are out of scope for now.
