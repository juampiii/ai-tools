# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourites and filter the recipe list to show only them, so that I can quickly find the recipes we cook most often without going through the whole recipe book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. Today they have to go through the whole recipe book to find the recipes they cook most. Favourites let them reach those recipes quickly. Favourites do not change the weekly menu.

## Business rules
- Both the household owner and their partner can mark and unmark recipes as favourites.
- Favourites are shared by the household. Both people see the same favourite recipes.
- A recipe is marked or unmarked from its own page with one tap.
- The list of recipes can be filtered to show only favourites.
- There is no limit on the number of favourites.
- If a recipe is deleted, it also disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on its page, then the recipe is marked as a favourite.
- Given a recipe marked as a favourite, when either person taps the favourite control on its page, then the favourite mark is removed.
- Given a recipe that one person marked as a favourite, when the other person views the household's recipes, then that recipe also appears as a favourite for them.
- Given a household with favourite recipes, when either person filters the recipe list to show only favourites, then only the favourite recipes are shown, so they can find their most-cooked recipes without scrolling through the whole recipe book.

### Edge cases
- Given a recipe marked as a favourite, when it is deleted, then it no longer appears among the favourites.
- Given a household that already has favourite recipes, when either person marks another recipe, then it is marked, because there is no limit on favourites.

## Out of scope
- What the final result should be when both people mark or unmark the same recipe at almost the same time.
- What a person sees when they filter the list to show only favourites and no recipe is marked.
- Using favourites when planning the weekly menu.
- Using favourites in the shopping list.
- What happens when saving fails while marking or unmarking a recipe. This is not defined yet.

## Confirmed decisions
- Both the household owner and their partner can mark recipes as favourites.
- Favourites are shared by the household: both people see the same favourite recipes.
- The benefit is finding the recipes they cook most quickly, without going through the whole recipe book. Favourites do not change the weekly menu.
- They will know the feature works if they find their most-cooked recipes without scrolling through the whole recipe book. They can check this by filtering the list to show only favourites.
- In scope: marking and unmarking a recipe from its page with one tap, either person being able to do it, and filtering the list to show only favourites. Favourites are shared by the household, have no limit, and disappear if the recipe is deleted. Out of scope: using them when planning the weekly menu and in the shopping list, because they do not change either.
- If a recipe was deleted, it also disappears from the favourites. If saving fails when marking or unmarking, the behaviour is not defined yet and is out of scope for now.
