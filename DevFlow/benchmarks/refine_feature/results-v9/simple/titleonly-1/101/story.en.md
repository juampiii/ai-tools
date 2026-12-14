# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a household member, I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
Work item #101 (Issue) has only a title and no description. Household members have to scroll the whole recipe book to find the recipes they cook most. Favourites are shared by the household, and the recipe list can be filtered to show only them.

## Business rules
- Favourites belong to the household. If one person marks a recipe as a favourite, both people see it as a favourite.
- Either person can mark and unmark a recipe as a favourite from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit to the number of favourites.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either household member taps the favourite control on the recipe page, then the recipe is marked as a favourite and both household members see it as a favourite.
- Given a recipe that is a favourite, when either household member taps the favourite control on the recipe page, then the recipe is no longer a favourite and neither household member sees it as a favourite.
- Given a household with favourite recipes, when a household member filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given a household with any number of favourites, when a household member marks another recipe as a favourite, then it is marked, because there is no limit.
- Given a recipe that is marked as a favourite, when it is marked, then the weekly menu and the shopping list stay unchanged.

### Edge cases
- Given a favourite recipe, when the recipe is deleted, then it disappears from the favourites too, including the favourites-only filter of the recipe list.

## Out of scope
- What happens to the household's favourites when one of the two people leaves the household or loses access.
- What the user sees when marking or unmarking a recipe fails (for example, for lack of connection).
- What happens when the other person changes the state of the same recipe at the same time, or when both mark or unmark it at the same time.
- What the user sees when filtering the recipe list by favourites while there are none yet.
- Whether a favourite recipe stays a favourite after it is edited.
- Whether a favourite recipe stays a favourite after it is archived, and whether it appears in the favourites filter.

## Confirmed decisions
- Who are the users who can mark recipes as favourites, and what role does each have (for example, registered user, visitor, administrator)? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. Either person can mark and unmark a recipe from the recipe page, with one tap.
- What exactly can each user do with their favourites: only mark a recipe, or also unmark it, see the list of favourites and consult it later? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites.
- What benefit does the user seek by marking a recipe as a favourite (for example, finding it quickly later, keeping the ones they like most, preparing a menu)? -> Success is: they find the recipes they cook most without scrolling the whole book.
- How will the user know the action worked, and what result is considered acceptable (for example, seeing the recipe flagged as a favourite and finding it in a list of favourites)? -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites.
- What does this story include and not include? For example, does it cover the list of favourites, sorting or sharing favourites, or notifications about them, or only marking and unmarking? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list.
- Is there a maximum number of favourite recipes in the household? Can the same recipe be marked as a favourite only once in the household? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. There is no limit to the number of favourites.
- What happens to a favourite recipe if the recipe is edited, archived or deleted? Does it remain a favourite after being edited, and does it disappear from the favourites if it is deleted or archived? -> If a recipe is deleted, it disappears from the favourites too.
