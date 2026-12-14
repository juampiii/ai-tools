# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a household, I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
Work item #101 (Issue) has only a title and no description. The household wants to find the recipes it cooks most without scrolling the whole recipe book. Favourites are shared by the household. The recipe list can be filtered to show only favourites.

## Business rules
- Favourites belong to the household. If one person marks a recipe as favourite, both people see it as favourite.
- Either person can mark and unmark a recipe as favourite from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- There is no limit on the number of favourites.
- Favourites do not change the weekly menu or the shopping list.
- If a recipe is deleted, it also disappears from the favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps to mark it as favourite on the recipe page, then the recipe is marked as favourite with that one tap.
- Given a recipe that one person has marked as favourite, when the other person views it, then they see it as favourite.
- Given a recipe that is a favourite, when either person taps to unmark it on the recipe page, then it is no longer a favourite for the household.
- Given a household that has favourite recipes, when a person filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given a household that already has favourite recipes, when a person marks another recipe as favourite, then it is marked, because there is no limit on favourites.
- Given a recipe that is a favourite, when the recipe is deleted, then it disappears from the favourites too.
- Given a recipe is marked or unmarked as favourite, when the weekly menu and the shopping list are viewed, then they are unchanged.

## Out of scope
- What the person sees when a recipe cannot be marked or unmarked (for example, because of a connection failure).
- The correct result when the other person has changed the same recipe at the same time, or when both do the same action at the same time.
- What the favourites filter shows when the household does not have any favourite recipe yet.

## Confirmed decisions
- Who are the users that can mark recipes as favourites, and which roles exist (for example, visitor without an account, registered user, recipe author)? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. Either person can mark and unmark a recipe from the recipe page, with one tap.
- What exactly should each role be able to do with favourites: mark and unmark a recipe, see their list of favourites, and mark their own or other people's recipes? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites.
- What benefit does the user seek by marking a recipe as favourite (for example, finding it quickly later)? -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites.
- How will the user know it works, and what result do we consider correct (for example, the recipe appears marked and is in their list of favourites)? -> Success is: they find the recipes they cook most without scrolling the whole book.
- What is inside and outside the scope of this story (for example, only marking and unmarking, or also sorting, filtering, sharing or seeing how many users marked it)? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list. Favourites belong to the household: if one person marks a recipe, both see it as favourite. If a recipe is deleted, it disappears from the favourites too.
- Is there a maximum number of favourite recipes per household? And can the same recipe be a favourite only once for the household? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. There is no limit on the number of favourites.
