# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of the household (owner or partner), I want to mark and unmark recipes as favourites and filter the recipe list to see only the favourites, so that I can quickly find the recipes we cook most often without going through the whole recipe book.

## Context and problem
The owner and their partner share one household and keep their recipes in a shared recipe book. Within the epic "Shared household meal planning and shopping" (#33), they use these recipes to plan the week's menu and obtain a shopping list. To find the recipes they cook most, they now have to go through the whole recipe book. Favourites let them find those recipes quickly. Favourites do not change the weekly menu or the shopping list.

## Business rules
- Both people in the household, the owner and the partner, can mark recipes as favourites, with the same permissions.
- Favourites are a single list shared by the household. Both people see the same favourite recipes.
- Either person can mark and unmark a recipe as a favourite from the recipe's page, with a single tap.
- Favourites belong to the household, not to an individual person.
- There is no limit on the number of favourites. There can be as many favourites as there are recipes in the recipe book.
- The recipe list can be filtered to show only the favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person in the household marks it as a favourite from its page with a single tap, then the recipe appears as a favourite for both people in the household.
- Given a recipe that is a favourite, when either person in the household unmarks it from its page with a single tap, then the recipe no longer appears as a favourite for either person.
- Given a household with favourite recipes, when either person filters the recipe list by favourites, then they see only the household's favourite recipes, the same ones for both people.

### Edge cases
- Given a household whose recipe book has several recipes, when the household marks any number of them as favourites, then all of them are accepted, with no limit.
- Given a favourite recipe, when it is deleted from the recipe book, then it also disappears from the favourites.
- Given a household with favourites, when one person leaves the household, then the favourites are kept for the person who remains.

## Out of scope
- Using favourites when planning the weekly menu.
- Whether the favourite mark applies to all recipes in the household's recipe book or only to those each person created, and whether it matters who created the recipe.
- What happens to the favourite mark when a recipe is modified.
- Behaviour when both people mark or remove the same favourite at almost the same time, including whether the last change prevails.
- The message shown when a favourite cannot be marked or removed, for example because the recipe no longer exists or because of a failure.
- What is shown when filtering by favourites and there are none yet.
- What happens when a recipe is already a favourite and the other person tries to mark it again.

## Confirmed decisions
- Both people in the household, the owner and the partner, can mark recipes as favourites with the same permissions.
- Favourites are a single list shared by the household, and both people see the same favourite recipes.
- Either person can mark and unmark a recipe as a favourite from its page, with a single tap.
- The benefit is to quickly find the recipes they cook most without going through the whole recipe book. Favourites do not change the weekly menu or the shopping list.
- After a recipe is marked, it must appear as a favourite for both people in the household.
- The scope includes marking and unmarking favourites and filtering the list to see only the favourites. It does not include using them when planning the weekly menu.
- Favourites belong to the household, so they are kept for the person who remains if someone leaves.
- There is no limit: there can be as many favourites as there are recipes in the recipe book.
- If a recipe is deleted, it also disappears from the favourites.
- Which recipes the favourite mark applies to, and whether the recipe's creator matters, is out of scope for now.
- What happens to the favourite mark when a recipe is modified is out of scope for now.
