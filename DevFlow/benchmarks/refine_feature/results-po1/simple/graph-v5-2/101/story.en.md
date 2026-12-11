# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a shared household (the owner or their partner), I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without having to scroll through the whole recipe book.

## Context and problem
The owner and their partner share one household and keep their recipes together, as part of the epic "Shared household meal planning and shopping" (#33). Today they have to go through the whole recipe book to find the recipes they cook most often. This story lets them mark those recipes as favourites and show only the favourites in the recipe list.

## Business rules
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites are shared by the whole household. If one person marks a recipe, both people see it as a favourite.
- Each person marks or unmarks a recipe from the recipe's own page with a single tap.
- Each person can filter the recipe list to show only the favourites.
- There is no limit on the number of favourites.
- If a recipe is deleted, it also disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe's page, then the recipe is marked as a favourite with that single tap.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe's page, then the recipe is no longer a favourite.
- Given one person has marked a recipe as a favourite, when their partner views that recipe, then it appears as a favourite for them too.
- Given the household has marked several recipes as favourites, when a person opens the recipe list with the favourites filter, then only the favourite recipes are shown, so they can find their most-cooked recipes without scrolling through the whole recipe book.
- Given the household has marked any number of recipes as favourites, when a person marks another recipe, then it is accepted, because there is no limit.
- Given a recipe is a favourite, when it is deleted, then it no longer appears among the favourites.

## Out of scope
- What the person sees when a recipe cannot be marked or unmarked (for example, because their partner has already deleted it, or because of a failure).
- What the person sees when they open the favourites filter and no recipe has been marked yet.
- Which state is valid when both people mark or unmark the same recipe at the same time.
- What happens in the partner's filtered favourites list when one person unmarks a recipe while the partner has that list open.
- Favourites influencing the weekly menu or the shopping list.

## Confirmed decisions
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites are shared by the whole household. If one person marks a recipe, both see it as a favourite.
- Each person can mark or unmark a recipe from its page with a single tap, and can filter the list to show only favourites. There is no limit on favourites. Favourites do not change the weekly menu or the shopping list. If a recipe is deleted, it also disappears from the favourites.
- The benefit is to find the recipes they cook most without having to go through the whole recipe book.
- They will consider the feature good if, when they open the list with the favourites filter, they find their most-cooked recipes without scrolling through the whole recipe book.
- In scope: marking and unmarking favourites from the recipe page, and filtering the list to show only favourites. Out of scope: favourites influencing the weekly menu or the shopping list.
