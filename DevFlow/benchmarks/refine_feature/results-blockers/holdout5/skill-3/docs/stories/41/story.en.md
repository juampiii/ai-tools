# Import a recipe from a web page

**Work item:** #41 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of the household (owner or partner), I want to import a recipe from a cooking web page, so that I save the time of typing it by hand and it is available in our shared recipe book.

## Context and problem

- From the work item #41: only the title, "Import a recipe from a web page". No description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The app is used mostly on a phone, often while browsing cooking websites.
  - A recipe has a name, a number of servings, a list of ingredients and the preparation steps.
  - Ingredients have a name, an optional quantity and an optional unit.
- Sibling items, by title only: "Shared recipe book"; "Plan the weekly menu"; #39 "Generate a shopping list from the weekly menu"; #42 "Edit and delete recipes".

Expected result: the user brings a recipe from a web page into the household's recipe book without retyping it, after checking it.

## Business rules

1. Either member of the household can import a recipe. The saved recipe belongs to the shared household recipe book, so both people see it.
2. The user starts an import by pasting the address of a web page. One address imports exactly one recipe.
3. Before saving, the user sees the imported recipe and can correct any field. Nothing is added to the recipe book until the user confirms.
4. An ingredient line without a number on the page (such as "sal al gusto") is imported with no quantity.
5. The original web address is kept with the recipe, so either person can open the source page later.
6. If a recipe with the same name already exists in the recipe book, the user is warned and chooses between saving it as a new recipe or cancelling. Existing recipes are never overwritten.
7. Photos and videos from the page are not imported. Recipes are not translated into Spanish.

## Acceptance criteria

### Happy path

- Given the user pastes the address of a page that contains a recipe, when the import runs, then the user sees the recipe (name, servings, ingredients and steps) before anything is saved.
- Given the user sees the imported recipe, when they correct any field and confirm, then the recipe is added to the shared recipe book with the corrected data and the original web address, and both people can see it.
- Given the user is looking at the imported recipe, when they do not confirm, then nothing is added to the recipe book.

### Errors

- Given the page has no recognisable recipe, when the import runs, then the user sees a message saying no recipe was found and can create the recipe by hand instead; nothing is saved.
- Given the page cannot be opened (wrong address, page removed or no connection), when the import runs, then the user sees a message saying the page could not be reached; nothing is saved.

### Edge cases

- Given an ingredient line on the page has no number (for example "sal al gusto"), when the recipe is imported, then that ingredient appears with its name and no quantity.
- Given a recipe with the same name already exists, when the user confirms the import, then they are warned and can either save it as a new recipe or cancel; the existing recipe is unchanged in both cases.
- Given the page has photos or videos, when the recipe is imported, then they are not part of the saved recipe.
- Given the page is in another language, when the recipe is imported, then the text is kept as it is on the page.

## Out of scope

- Importing photos or videos from the page.
- Translating recipes into Spanish.
- Importing from photos, PDFs or social media posts.
- Importing several addresses at once.
- Sharing a link from the phone browser to the app (the import starts by pasting the address).
- A minimum of data required to save (name, ingredients, steps); no such rule is defined in this story.
- Comparing recipe names ignoring upper/lower case or accents when checking for duplicates; no such rule is defined in this story.
- Editing or deleting a saved recipe (sibling story #42).

## Confirmed decisions

- Who imports and the benefit (rule 1), and review and confirmation before saving (rule 3).
- Start by pasting an address, one address per recipe (rule 2). The user replaced the proposal to also share from the phone browser.
- Corrections before saving, no-number ingredients, and the "no recipe found" message with manual creation as the alternative (rules 3 and 4).
- Page that cannot be reached: message and nothing saved. The user did not ask for an alternative in this case.
- Source address kept; scope exclusions above (rules 5 and 7).
- Duplicate-name handling (rule 6).
- The user decided that a mandatory-data rule and name comparison ignoring case and accents are out of scope for now.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- "Shared recipe book": the imported recipe is stored there, and creating a recipe by hand (the alternative when no recipe is found) is assumed to exist there.
- #42 "Edit and delete recipes": changes after saving belong there.
