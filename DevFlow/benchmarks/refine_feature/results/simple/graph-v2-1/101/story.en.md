# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a person in a shared household, I want to mark recipes as favourite and filter the list to see only those, so that I can quickly find the recipes we cook most without going through the whole recipe book.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it (epic #33, "Shared household meal planning and shopping"). Today there is no way to single out the recipes they cook most, so finding them means going through the whole recipe book.

## Business rules
- Both people in the household can mark recipes as favourite.
- Any person in the household can mark and unmark a recipe as favourite with one tap from the recipe's page.
- Any person in the household can filter the recipe list to see only the favourites.
- The favourite mark is shared by the whole household: if one person marks a recipe, both see it as favourite.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it also disappears from the favourites.
- There is no limit on the number of favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on its page, then the recipe is marked as favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on its page, then the favourite mark is removed.
- Given one person has marked a recipe as favourite, when their partner views that recipe, then it appears as favourite for them too.
- Given a recipe book with some favourite recipes, when a person filters the list to show only favourites, then only the favourite recipes are listed.

### Errors
- No error cases were confirmed.

### Edge cases
- Given a recipe that is a favourite, when it is deleted, then it no longer appears in the favourites or in the favourites filter.
- Given a household with any number of favourites, when a person marks another recipe as favourite, then it is marked, since there is no limit.
- Given recipes marked as favourite, when the weekly menu and the shopping list are viewed, then they are unaffected by the favourite marks.

## Out of scope
None.

## Confirmed decisions
- Both people in the household can mark recipes as favourite.
- Any person in the household can mark and unmark a recipe as favourite with one tap from its page, and can filter the list to see only the favourites.
- The benefit sought is to quickly find the recipes they cook most without going through the whole recipe book.
- The favourite mark is shared by the whole household: if one person marks a recipe, both see it as favourite. Favourites do not change the weekly menu or the shopping list. If a recipe is deleted, it also disappears from the favourites. There is no limit on favourites.
