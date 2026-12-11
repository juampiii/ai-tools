# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a shared household (the owner or their partner), I want to mark recipes as favourites and filter the recipe list to show only them, so that we find the recipes we cook most without scrolling the whole book.

## Context and problem
Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. Today, finding the recipes they cook most means scrolling the whole recipe book. Favourites let them reach those recipes quickly.

## Business rules
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household. If one person marks a recipe, both see it as a favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as a favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the favourite mark is removed.
- Given one person has marked a recipe as a favourite, when the other person views that recipe, then it appears as a favourite for them too.
- Given the household has favourite recipes, when either person filters the recipe list by favourites, then only the favourite recipes are shown.
- Given a household with any number of favourites, when a person marks another recipe, then it is marked, because there is no limit.
- Given a recipe is marked or unmarked as a favourite, when the weekly menu and the shopping list are viewed, then they are unchanged by that action.

### Edge cases
- Given a recipe that is a favourite, when it is deleted, then it no longer appears among the favourites.

## Out of scope
- What happens to the household's favourite recipes, and who keeps them, if the couple stops sharing the household or one person's access is removed.
- What the person sees, and what happens to the mark, when marking or unmarking a favourite fails (for example, because of a connection failure).
- The result, and what each person sees, when both people change the mark on the same recipe at the same time.
- What is shown when a person filters by favourites and none are marked.
- Whether a favourite recipe stays a favourite when it is modified, and whether a deleted recipe that is restored becomes a favourite again or must be marked anew.

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites.
- Success is: they find the recipes they cook most without scrolling the whole book.
- There is no limit to the number of favourites. Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it disappears from the favourites too.
