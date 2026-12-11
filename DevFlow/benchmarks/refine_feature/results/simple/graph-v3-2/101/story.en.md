# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark a recipe as favourite, so that I can quickly find the recipes we use most when planning the household's weekly menu.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. This story belongs to epic #33, "Shared household meal planning and shopping". Today there is no way to flag the recipes the household uses most, so they cannot be found quickly when planning the weekly menu.

## Business rules
- Both the owner and their partner can mark recipes as favourite.
- Favourite recipes belong to the household. Both people see the same favourites.
- Either person can mark and unmark a recipe as favourite from the recipe's page, with a single tap.
- Both people can see the list of favourites by filtering the recipe book to show only favourites.
- There is no maximum number of favourite recipes per household.
- When a recipe is deleted, it also disappears from the list of favourites.
- Favourites stay with the household. If a person leaves the household, the person who remains keeps access to them.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person of the household taps the favourite control on the recipe's page, then the recipe appears as favourite on its page and in the recipe book.
- Given a recipe marked as favourite by one person, when the other person of the household views it, then they also see it as favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on its page, then the recipe is no longer shown as favourite.
- Given one or more favourite recipes in the household, when either person filters the recipe book by favourites, then only the favourite recipes of the household are listed, including the one just marked.
- Given a household with any number of favourite recipes, when a person marks another recipe as favourite, then it is marked without any limit being applied.

### Edge cases
- Given a favourite recipe, when it is deleted, then it no longer appears in the list of favourites.
- Given a household with favourite recipes, when one person leaves the household, then the person who remains keeps access to the household's favourites.

## Out of scope
- What should prevail if both people mark and unmark the same recipe at the same time (the last action or another criterion).
- What should happen, and what the person should see, if a favourite recipe is deleted while the other person is viewing it.
- What the person should see if a recipe cannot be marked or unmarked, for example because of a connection failure or because the recipe no longer exists.
- What the person should see when filtering the recipe book by favourites and there are none.

## Confirmed decisions
- Both the owner and their partner can mark recipes as favourite.
- The benefit sought is to quickly find the recipes they use most when planning the household's weekly menu.
- Favourite recipes belong to the household: the owner and their partner see the same favourites.
- Either person of the household can mark and unmark a recipe as favourite from its page, with a single tap. Both can see the list of favourites by filtering the recipe book to show only favourites.
- After a recipe is marked, it must appear as favourite on its page and in the recipe book. The other person of the household also sees it as favourite, and it appears in the list when filtering by favourites.
- The scope includes marking and unmarking favourites from the recipe's page and filtering the recipe book to see only favourites. It does not include changing the weekly menu or the shopping list, because favourites do not modify them.
- Favourites remain the household's, and the person who stays in the household keeps access to them.
- There is no maximum number of favourite recipes per household.
- When a recipe is deleted, it also disappears from the list of favourites. What happens to the favourite mark when a recipe is edited is out of scope for now.
