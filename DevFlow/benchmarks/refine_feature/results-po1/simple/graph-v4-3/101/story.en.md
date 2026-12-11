# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a shared household (the owner or their partner), I want to mark and unmark recipes as favourites and filter the recipe list to show only favourites, so that I can quickly find the recipes we cook most without going through the whole recipe book.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. Today they have to go through the whole recipe book to find the recipes they cook most often. Favourites give them a shortcut to those recipes.

## Business rules
- Both the owner and their partner can mark and unmark recipes as favourites.
- Favourites are one list shared by the household. What one person marks or unmarks, the other person also sees.
- A person marks or unmarks a recipe from the recipe's page with a single tap.
- There is no limit on the number of favourites.
- Either person can unmark a recipe that the other person marked. The recipe then stops being a favourite for both.
- If both people mark the same recipe at the same time, it is a favourite once.
- A deleted recipe stops being a favourite and disappears from the favourites list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps to mark it from its page, then the recipe appears as a favourite.
- Given a recipe that one person has marked as a favourite, when the other person views it, then it also appears as a favourite for them.
- Given a recipe that is a favourite, when either person taps to unmark it from its page, then it stops being a favourite for both people.
- Given a recipe list that contains both favourite and non-favourite recipes, when a person filters the list by favourites, then only the favourite recipes are shown.

### Edge cases
- Given a recipe that one person marked as a favourite, when the other person unmarks it, then it stops being a favourite for both.
- Given a recipe that is not a favourite, when both people mark it at the same time, then it is a favourite once.
- Given a person viewing the favourites list, when the other person deletes one of those recipes, then the recipe stops appearing as a favourite and disappears from the favourites list.

## Out of scope
- Changes to the weekly menu and to the shopping list, because favourites do not modify them.
- What happens to the favourite recipes if the household is dissolved or the partner stops sharing it, and who keeps or stops seeing them.
- What the person sees, and how they know the change was not saved, when a recipe cannot be marked or unmarked (for example because of a connection failure).
- What the person sees when they filter by favourites and none are marked yet.
- Whether a favourite recipe stays a favourite for both people after one of them edits it (for example its name or ingredients).
- The final state of a recipe when one person marks it as a favourite while the other unmarks it at the same time.

## Confirmed decisions
- Both the owner and their partner can mark and unmark recipes as favourites.
- A person can mark and unmark a recipe as a favourite from its page with one tap, and can filter the list to see only favourites. There is no limit on favourites.
- The benefit is finding quickly the recipes they cook most without going through the whole recipe book.
- After a recipe is marked, it must appear as a favourite, and the other person also sees it as a favourite. When the list is filtered, only favourites are shown.
- In scope: marking and unmarking, filtering by favourites, and a deleted recipe also disappearing from favourites. Out of scope: changes to the weekly menu and the shopping list, because favourites do not modify them.
- Favourites are a common household list: what one person marks or unmarks, the other also sees.
- Either person can unmark a recipe marked by the other, and the recipe stops being a favourite for both. If both mark it at the same time, it is a favourite only once.
- A deleted recipe stops appearing as a favourite and disappears from the favourites list.
