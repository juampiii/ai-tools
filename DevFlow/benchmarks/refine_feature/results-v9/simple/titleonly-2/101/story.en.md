# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of the household, I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
The household's recipe book can be long, and the recipes cooked most often are hard to find without scrolling the whole book. Favourites are shared by the household: if one person marks a recipe, both people see it as a favourite.

## Business rules
- Favourites belong to the household, not to an individual person.
- Either person in the household can mark or unmark a recipe as a favourite from the recipe page, with one tap.
- If either person unmarks a recipe, it stops being a favourite for the whole household.
- There is no limit to the number of favourites.
- The recipe list can be filtered to show only favourites.
- If a recipe is deleted, it disappears from the favourites too.
- Favourites do not change the weekly menu or the shopping list.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as a favourite and both people see it as a favourite.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite for the whole household.
- Given the household has favourite recipes, when a person filters the recipe list by favourites, then only the favourite recipes are shown.
- Given a household with any number of favourites, when a person marks another recipe as a favourite, then it is marked without any limit being applied.
- Given a recipe is a favourite, when it is marked or unmarked, then the weekly menu and the shopping list stay unchanged.

### Edge cases
- Given a recipe is a favourite, when the recipe is deleted, then it disappears from the favourites too.

## Out of scope
- What happens when a person tries to mark as a favourite a recipe that already is one, or when the action fails, including any message or behaviour shown.
- What happens to the household's favourites when a person leaves the household or loses access, including whether they are kept for the other person.
- Whether a favourite recipe stays a favourite when it is edited (for example, renamed).
- The result, and what each person sees, when both people mark or unmark the same recipe at almost the same time.
- What is shown when someone filters by favourites and there are none yet.

## Confirmed decisions
- Favourites belong to the household: if one person marks a recipe, both see it as a favourite.
- Either person can mark and unmark a recipe from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Success is: they find the recipes they cook most without scrolling the whole book.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.
- If either person unmarks a recipe, it stops being a favourite for the whole household.
