# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. This story is part of the epic "Shared household meal planning and shopping" (#33). Today they have to scroll the whole recipe book to find the recipes they cook most.

## Business rules
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as a favourite.
- A person marks or unmarks a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- When a recipe is deleted, it is also removed from the favourites.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as a favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite.
- Given one person has marked a recipe as a favourite, when their partner views that recipe, then the partner sees it as a favourite.
- Given the household has favourite recipes, when a person filters the recipe list to show only favourites, then only the household's favourite recipes are listed.
- Given a recipe is marked or unmarked as a favourite, when the weekly menu and the shopping list are viewed, then they are unchanged.

### Edge cases
- Given the household already has favourite recipes, when a person marks another recipe as a favourite, then it is marked, because there is no maximum number of favourites.
- Given a recipe is a favourite, when it is deleted, then it is also removed from the favourites.

## Out of scope
- What happens to the household's favourite recipes if the partners stop sharing the household or one of them leaves.
- Whether deleting a recipe that the partner had marked as a favourite is allowed without more, or whether the partner must be notified.
- What the person sees when a recipe cannot be marked or unmarked (for example, because of a connection failure or because the recipe no longer exists).
- What is shown when filtering by favourites and there are none.
- The expected result when both people mark or unmark the same recipe at almost the same time.
- Whether a recipe disappears from a favourites-filtered list immediately or on reload when the partner unmarks it.
- Whether an edited favourite recipe (for example, a change of name or ingredients) keeps its favourite mark.

## Confirmed decisions
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites belong to the household: if one person marks a recipe, both see it as favourite.
- Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites.
- Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it is also removed from the favourites.
