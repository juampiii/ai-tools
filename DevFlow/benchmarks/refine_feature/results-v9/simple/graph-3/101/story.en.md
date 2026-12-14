# Mark a recipe as favourite

**Work item:** #101
**Status:** Ready for technical planning

## User story
As a member of a shared household, I want to mark recipes as favourites and filter the recipe list to show only them, so that I can find the recipes we cook most without scrolling the whole book.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it (parent epic #33, "Shared household meal planning and shopping"). Today they have to scroll the whole recipe book to find the recipes they cook most.

## Business rules
- Both people in the household can mark and unmark recipes as favourites.
- Favourites are shared by the household. They are not personal to each person.
- A recipe is marked or unmarked from the recipe page, with one tap.
- The recipe list can be filtered to show only favourites.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit to the number of favourites.

## Acceptance criteria
### Happy path
- Given a recipe that is not a favourite, when either person taps the favourite control on the recipe page, then the recipe is marked as a favourite with that single tap.
- Given a recipe that is a favourite, when either person taps the favourite control on the recipe page, then the recipe is no longer a favourite.
- Given one person has marked a recipe as a favourite, when their partner views the household's recipes, then the recipe is also shown as a favourite.
- Given some recipes are favourites, when either person filters the recipe list to show only favourites, then only the favourite recipes are listed.
- Given a household with any number of favourites, when a person marks another recipe as a favourite, then it is accepted, because there is no limit.
- Given recipes are marked or unmarked as favourites, when the weekly menu and the shopping list are viewed, then they are unchanged.

### Edge cases
- Given a recipe is a favourite, when the recipe is deleted, then it disappears from the favourites too.

## Out of scope
- What happens to the favourite mark when someone modifies a recipe (for example, changes the name or the ingredients).
- What happens to the favourites when one of the two people stops sharing the household.
- What the person sees when a recipe cannot be marked or unmarked as a favourite (for example, because of a failure, or because their partner already deleted the recipe).
- What happens when both people mark or unmark the same recipe at almost the same time.
- What the person sees when the list is filtered by favourites and there are no favourite recipes.

## Confirmed decisions
- Who can mark a recipe as a favourite: only the owner, or also their partner? Does each person have their own favourites, or are favourites shared by the household? -> Both people in the household can mark and unmark recipes, and favourites are shared by the household.
- What exactly should the person be able to do with a favourite: only mark and unmark it, or also see a list of favourites, filter them or use them when planning the menu? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list.
- What benefit does the person look for when marking favourites? For example, quickly finding the recipes they cook most, or choosing them more easily when planning the week. -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list.
- How will the person know it works well? What should they see or be able to do after marking a recipe as a favourite? -> Success is: they find the recipes they cook most without scrolling the whole book. Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites.
- What is in scope of this story and what is left out? For example, is the favourites view and its use in the weekly menu included, or only the marking? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list.
- Is there any limit or rule about favourites, such as a maximum number of favourite recipes? -> There is no limit to the number of favourites.
- What happens to the favourite mark if the recipe is deleted or modified, or if one of the people stops sharing the household? -> If a recipe is deleted, it disappears from the favourites too.
