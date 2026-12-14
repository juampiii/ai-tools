# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Ready for technical planning

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that we can quickly find the recipes we like most.

## Context and problem

- From the tracker extract: work item #101 has only a title, no description.
- From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu". This story does not cover what they cover.
- Expected result: the household can flag recipes as favourite and see only those recipes when they want to.

## Business rules

1. Favourites belong to the household, not to each person. If either person marks a recipe, both see it as favourite.
2. A favourite can be unmarked at any time. A recipe can be marked and unmarked repeatedly.
3. There is no limit on the number of favourites.
4. The recipe list can be filtered to show only favourite recipes.
5. If a recipe is deleted, it is no longer a favourite and disappears from the favourites.
6. Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria

### Happy path

- Given a recipe that is not a favourite, when a household member marks it as favourite, then the recipe is shown as favourite to both members of the household.
- Given a favourite recipe, when a household member unmarks it, then it is no longer shown as favourite to either member.
- Given several favourite and non-favourite recipes, when a member filters the recipe list by favourites, then only the favourite recipes are shown.
- Given any number of favourites, when a member marks one more, then it is accepted (no limit).

### Edge cases

- Given a recipe that the partner already marked as favourite, when the owner views it, then it appears as favourite, and marking it again leaves it as a single favourite.
- Given a household with no favourites, when a member filters by favourites, then no recipes are shown.
- Given a favourite recipe, when it is deleted, then it no longer appears in the recipe list or in the favourites.
- Given a favourite recipe that is in the weekly menu, when it is marked or unmarked as favourite, then the weekly menu and the shopping list stay exactly the same.

## Out of scope

- Any effect of favourites on the weekly menu or the shopping list: no suggestions, no automatic inclusion, no change of results (confirmed). That belongs to "Plan the weekly menu".
- Personal favourites per household member (favourites are shared).

## Confirmed decisions

- Favourites are shared by the household, in line with the shared recipe book of the epic.
- Purpose: find the most liked recipes quickly, by filtering the recipe list to favourites only.
- A favourite can be unmarked at any time, and there is no limit on favourites.
- Favourites do not change the weekly menu or the shopping list.
- A deleted recipe disappears from the favourites too.

## Pending proposals

None.

## Open questions

None. The order of delivery relative to "Shared recipe book" is a planning matter and does not block this story.

## Dependencies

- "Shared recipe book": favourites apply to recipes that exist in the household's recipe book.
