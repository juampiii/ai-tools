# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a person in a shared household (the owner or their partner), I want to mark recipes as favourites, so that I can quickly find the recipes we cook most without going through the whole recipe book.

## Context and problem
Work item #101 belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today, finding the recipes they cook most means going through the whole recipe book. This story lets the household mark favourite recipes and filter the recipe list to show only those.

## Business rules
- Either person in the household, the owner or their partner, can mark recipes as favourites.
- Favourites belong to the household and both people see them.
- Any person in the household can mark and unmark a recipe as favourite from the recipe page, with a single tap.
- Favourites are shared: if one person marks a recipe, the other person also sees it as a favourite.
- The recipe list can be filtered to show only favourites.
- If a recipe is deleted from the shared recipe book, it also disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps to mark it as favourite on the recipe page, then the recipe is marked as a favourite with a single tap.
- Given a recipe that is a favourite, when either person taps to unmark it on the recipe page, then the recipe is no longer a favourite.
- Given one person has marked a recipe as favourite, when the other person views that recipe, then they also see it as a favourite.
- Given the household has favourite recipes, when either person filters the recipe list by favourites, then only the favourite recipes are shown.

### Errors
- No error behaviour is covered by this story.

### Edge cases
- Given a favourite recipe, when it is deleted from the shared recipe book, then it also disappears from the favourites.

## Out of scope
- Using favourites when planning the weekly menu.
- What the person sees when a recipe cannot be marked or unmarked as favourite (for example, the change is not saved).
- What the person sees when filtering by favourites and the household has none yet.
- Which change prevails when both people mark and unmark the same recipe at almost the same time.

## Confirmed decisions
- Either person in the household, the owner or their partner, can mark recipes as favourites.
- Favourites belong to the household and both people see them.
- Any person in the household can mark and unmark a recipe as favourite from the recipe page, with a single tap. Favourites are shared: if one person marks a recipe, the other also sees it as a favourite. The recipe list can be filtered to show only favourites.
- The benefit is finding quickly the recipes they cook most without going through the whole recipe book.
- If a recipe is deleted, it also disappears from the favourites.
