# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a person in a shared household (the owner or their partner), I want to mark a recipe as favourite and see the household's favourite recipes, so that I can quickly find the recipes we cook most without going through the whole recipe book.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today, finding the recipes they cook most means going through the whole recipe book. Favourites let them find those recipes quickly.

## Business rules
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites belong to the household. Both people see the same favourite recipes.
- Each person can see the list of the household's favourite recipes.
- There is no limit on the number of favourite recipes.
- If both people mark the same recipe, it appears as a single favourite for both.
- If a recipe is deleted, it disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when a person marks it as favourite from the recipe's page, then it becomes a favourite of the household.
- Given a recipe marked as favourite by one person, when the other person filters the recipe list by favourites, then they see that recipe.
- Given a favourite recipe, when either person unmarks it, then it disappears from the favourites list for both people.

### Edge cases
- Given a recipe already marked as favourite by one person, when the other person also marks it, then it appears as a single favourite for both.
- Given a household with any number of favourite recipes, when a person marks another recipe, then it is added with no limit applied.
- Given a favourite recipe, when it is deleted, then it disappears from the favourites for both people.

## Out of scope
- Using favourites in the weekly menu planning.
- What happens if the couple stops sharing the household or separates: who keeps the favourite recipes and who retains access to them.
- What the person sees when a recipe cannot be marked or unmarked as favourite (for example, because the other person already deleted it, or because of a failure).
- What the person sees when filtering by favourites and the household has none.
- Conflicts when one person marks and the other unmarks or deletes the same recipe at the same time.
- Whether a deleted recipe that is created again becomes a favourite again.

## Confirmed decisions
- Who can mark a recipe as favourite: both the owner and their partner can mark and unmark recipes as favourites.
- Whether favourites are shared or per person: favourites are shared by the household, and both see the same favourite recipes.
- What each person can do with favourites: each person in the household can mark and unmark a recipe as favourite and see the list of the household's favourite recipes.
- Scope: in scope are marking, unmarking and viewing the household's favourite recipes. Out of scope is using favourites in the weekly menu planning.
- Benefit: each person quickly finds the recipes they cook most, without going through the whole recipe book.
- How to know it works: one person marks a recipe as favourite from its recipe page, and the other sees it when filtering the list by favourites. When it is unmarked, it disappears from that list for both. If the recipe is deleted, it also disappears from the favourites.
- Limit and duplicates: there is no limit on the number of favourite recipes. Favourites belong to the household, so if both people mark the same recipe, it appears as a single favourite for both.
- Concurrency and deletion: if a recipe is deleted, it disappears from the favourites. Conflicts when marking and unmarking at the same time, and what happens if a deleted recipe is created again, are out of scope for now.
