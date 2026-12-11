# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a two-person household (the owner or their partner), I want to mark recipes as favourites in a list shared by the household, so that we can find the recipes we cook most without going through the whole recipe book.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. They want to find the recipes they cook most without going through the whole recipe book.

## Business rules
- Both people in the household, the owner and their partner, can mark and unmark recipes as favourites.
- Favourites are one list shared by the household. If one person marks a recipe as a favourite, the other person also sees it as a favourite.
- A recipe is marked or unmarked with one tap from its page.
- The list of recipes can be filtered to show only the favourites.
- There is no limit on the number of favourites.
- If a recipe is deleted, it also disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person of the household taps to mark it from its page, then the recipe is marked as a favourite.
- Given a recipe that is a favourite, when either person of the household taps to unmark it from its page, then the recipe is no longer a favourite.
- Given a recipe that one person has marked as a favourite, when the other person of the household views it, then the recipe appears as a favourite for them too.
- Given a recipe list with some favourites, when a person filters the list to show only favourites, then only the favourite recipes are shown.
- Given a household with any number of favourites, when a person marks another recipe as a favourite, then it is marked, because there is no limit.

### Edge cases
- Given a recipe that is a favourite, when it is deleted, then it also disappears from the favourites.

## Out of scope
- Favourites changing the weekly menu or the shopping list.
- What the person sees if marking or unmarking a recipe fails (out of scope for now).
- What happens to the favourite recipes and to a person's access to them if the household stops being shared (for example, the partner leaves the household).
- Which state is valid if both people mark and unmark the same recipe almost at the same time.
- What is shown when filtering to see only favourites and there are none.

## Confirmed decisions
- Both people in the household, the owner and their partner, can mark and unmark recipes as favourites.
- Favourites are a common household list: if one person marks a recipe as a favourite, the other also sees it as a favourite.
- The goal is to find the recipes they cook most without going through the whole recipe book.
- The story includes marking and unmarking a recipe with one tap from its page, filtering the list to see only favourites, and favourites shared by the household with no limit on the number. Favourites changing the weekly menu or the shopping list is left out. If a recipe is deleted, it also disappears from the favourites.
- The feature is considered good if they can find the recipes they cook most without going through the whole recipe book. To check it, they must be able to mark and unmark a recipe with one tap, filter the list to see only favourites, and both people in the household must see the same favourites.
- If the recipe has already been deleted, it also disappears from the favourites. What the person sees if marking or unmarking fails is out of scope for now.
