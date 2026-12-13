# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a person sharing a household (the owner or their partner), I want to mark recipes as favourites, remove that mark and see my list of favourite recipes, so that I find the recipes we cook most without scrolling the whole book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today they have no way to single out the recipes they cook most, so they have to scroll the whole recipe book to find them.

## Business rules
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household. If one person marks a recipe, both see it as a favourite.
- Either person can remove the favourite mark from a recipe, whoever placed it.
- There is no limit to the number of favourites.
- The recipe list can be filtered to show only favourites.
- If a recipe is deleted, it also disappears from the favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person marks it as a favourite, then the recipe shows as a favourite for both people in the household.
- Given a recipe that is a favourite, when either person removes the mark, then the recipe no longer shows as a favourite for either person, even if the other person placed the mark.
- Given a household with favourite recipes, when either person filters the recipe list to show only favourites, then only the household's favourite recipes are listed.
- Given a household that already has favourites, when a person marks another recipe, then it is added with no limit on the number of favourites.
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites or in the favourites filter.
- Given favourite recipes, when a person looks at the weekly menu and the shopping list, then these are not changed by the favourite marks.

## Out of scope
- What happens to the favourite recipes, and to each person's access to them, if the household is dissolved or the partner stops sharing it.
- What the person sees when a favourite cannot be marked or removed (for example, because the recipe no longer exists or saving fails), and what they see when they filter by favourites and have none.
- What happens when both people mark or unmark the same recipe at the same time, or when one marks it just as the other removes the mark.
- Whether a favourite recipe keeps its mark and stays in the favourites filter when it is modified (for example, its name or ingredients change).

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as a favourite.
- Each person can mark a recipe as a favourite, remove the mark and see the list of their favourite recipes.
- Success is that they find the recipes they cook most without scrolling the whole book.
- The recipe list can be filtered to show only favourites.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- Either person can remove the favourite mark from a recipe, whoever placed it.
- If a recipe is deleted, it disappears from the favourites too.
