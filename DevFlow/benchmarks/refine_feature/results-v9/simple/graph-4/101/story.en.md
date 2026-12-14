# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a person in a shared household, I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. This work item belongs to epic #33, "Shared household meal planning and shopping". Today there is no way to single out the recipes they cook most, so they have to scroll the whole recipe book to find them.

## Business rules
- Each of the two people in the household can mark and unmark recipes as favourites.
- Favourites are shared by the household.
- A recipe is marked or unmarked from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as a favourite for the household.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite for the household.
- Given one person has marked a recipe as a favourite, when their partner views that recipe, then it appears as a favourite.
- Given the household has favourite recipes, when a person filters the recipe list by favourites, then only the favourite recipes are shown.
- Given a recipe is marked or unmarked as a favourite, when the person looks at the weekly menu and the shopping list, then neither has changed.

### Edge cases
- Given a recipe is a favourite, when it is deleted, then it no longer appears among the favourites.
- Given the household already has many favourites, when a person marks another recipe, then it is marked, because there is no limit.

## Out of scope
- What happens to the household's favourite recipes when one of the two people leaves the household (whether they are kept for the person who stays, and whether the person who leaves keeps or loses access to them).
- What the person sees and how the recipe is left when a recipe cannot be marked or unmarked as a favourite (for example, because of a failure).
- What the person sees when filtering the list by favourites and there are none.
- Which state remains, and what each person sees, when both people mark and unmark the same recipe at almost the same time.

## Confirmed decisions
- Who can mark a recipe as a favourite: only the owner, or also their partner? Are favourites per person or shared by the whole household? -> Each of the two people in the household can mark and unmark recipes as favourites, and favourites are shared by the household.
- What exactly do people want to be able to do with favourites besides marking and unmarking them (for example, see only their favourites, find them sooner when planning the menu)? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list.
- What benefit do people seek when marking a recipe as a favourite? -> Success is: they find the recipes they cook most without scrolling the whole book.
- How will they know the feature works correctly? What should the person be able to see or do to accept the story? -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites.
- What is in and out of this story? For example: only marking and unmarking, or also a list of favourites, ordering or use in menu planning? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list.
- Is there any limit to the number of favourite recipes? -> There is no limit to the number of favourites.
- What happens to a favourite recipe if the recipe is deleted or if one of the two people leaves the household? -> If a recipe is deleted, it disappears from the favourites too.
