# Import a recipe from a web page

**Work item:** #41 (no link available; tracker not accessible in this run)
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to import a recipe from a web page, so that I do not have to type it by hand when I find it while browsing cooking websites.

## Context and problem

- From the tracker: work item #41 has only a title, no description.
- From parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The app is used mostly on a phone, often while browsing cooking websites.
  - A recipe has a name, a number of servings, a list of ingredients and the preparation steps.
  - An ingredient has a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu"; #39 "Generate a shopping list from the weekly menu"; #42 "Edit and delete recipes".

## Business rules

- Either member of the household can import a recipe. It is saved in the household's shared recipe book, visible to both.
- The user provides the address (URL) of the page, for example by pasting it.
- After the page is read, the user sees the recipe found (name, servings, ingredients, steps) and confirms before it is saved. Nothing is saved without that confirmation.
- The imported data is the name, servings, ingredients and preparation steps. An ingredient has a quantity and unit only when the page gives them; a line without a number keeps only its name.
- The address of the original page is kept with the recipe as a reference.
- Text is imported as written, without translation, even if the page is not in Spanish.
- If the page has no recognisable recipe, the user is told that no recipe was found and can create the recipe by hand instead.
- If the page cannot be opened (wrong address, page removed or no connection), the user is told that the page could not be reached, and nothing is saved.
- If a recipe with the same name already exists in the recipe book, the user is warned and chooses between saving it as a new recipe or cancelling. Existing recipes are never overwritten.

## Acceptance criteria

### Happy path

- Given a page with a recognisable recipe, when the user provides its address, then the user sees the recipe found with name, servings, ingredients and steps, before anything is saved.
- Given the recipe is shown for review, when the user confirms, then it is saved in the shared recipe book and both household members can see it.
- Given a saved imported recipe, then it keeps the address of the original page as a reference.
- Given the page lists "sal al gusto" without a number, when the recipe is shown, then that ingredient appears with its name only, without quantity or unit.

### Errors

- Given a page with no recognisable recipe, when the user provides its address, then the user sees a message saying no recipe was found, nothing is saved, and the user can create the recipe by hand instead.
- Given an address that cannot be opened (wrong address, page removed or no connection), then the user sees a message saying the page could not be reached, and nothing is saved.

### Edge cases

- Given a recipe with the same name already exists in the recipe book, when the user confirms the import, then the user is warned and can save it as a new recipe or cancel; the existing recipe is unchanged in either case.
- Given a page in a language other than Spanish, when the recipe is shown, then its text appears as written on the page, untranslated.
- Given the user does not confirm the recipe shown, then nothing is saved.

## Out of scope

- Changing or deleting recipes that are already saved (#42).
- Sharing a page directly from the phone browser to the app.
- Translating imported text.
- Specific handling of recipes found with missing data (for example no servings or no steps): this story defines no rule for them.
- Defining which names count as "the same" beyond the plain meaning (for example, treatment of capital letters or accents).
- Building the creation of a recipe by hand: this story only relies on it being available (see dependencies).

## Confirmed decisions

- Who imports and where it is saved; the user provides the address; review before saving; what is imported, including the source address and no translation.
- Failure cases: no recipe found (user can create by hand) and page not reachable (nothing saved).
- Duplicate by name: warn, then save as new or cancel; never overwrite.
- Incomplete recipes, sharing from the phone browser, name matching details and building manual creation are out of scope for now, by the user's decision.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- "Shared recipe book": defines where saved recipes live and are shown, and is relied on to offer creating a recipe by hand.
- #42 "Edit and delete recipes": corrections after saving belong there.
