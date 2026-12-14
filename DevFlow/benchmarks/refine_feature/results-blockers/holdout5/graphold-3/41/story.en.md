# Import a recipe from a web page

**Work item:** #41
**Status:** Needs refinement

## User story
As a member of the household (the owner or their partner), I want to import a recipe by pasting the address of a web page, so that I can save a recipe I found while browsing in the recipe book without rewriting it by hand.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is used mostly on a phone, often while browsing cooking websites.

A recipe has a name, a number of servings, a list of ingredients and the preparation steps. Each ingredient has a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number.

Today the household copies recipes from websites by hand. The import succeeds when the household no longer does this.

## Business rules
- Both the owner and their partner can import recipes.
- An imported recipe is saved in the household's shared recipe book.
- To import, the user pastes the address of a web page. One address imports exactly one recipe.
- The import brings the name, the number of servings, the list of ingredients (with quantity and unit when they exist) and the preparation steps.
- Before saving, the user sees the imported recipe and can correct any field.
- Nothing is added to the recipe book until the user confirms.
- Recipes are not translated into Spanish.
- Existing recipes are never overwritten.

## Acceptance criteria
### Happy path
- Given the owner or their partner is in the app, when they paste the address of a web page that contains a recipe, then they see the imported recipe with its name, number of servings, ingredients (with quantity and unit when they exist) and preparation steps.
- Given the user is viewing an imported recipe, when they correct any field, then the corrected value is shown before saving.
- Given the user is viewing an imported recipe, when they confirm, then the recipe is added to the household's shared recipe book.
- Given the user is viewing an imported recipe and has not confirmed, then nothing has been added to the recipe book.
- Given a recipe imported by one member of the household, when the other member opens the recipe book, then the recipe is there.

### Errors
- Given the user pastes the address of a page with no recognisable recipe, when the import runs, then they see a message saying no recipe was found, and they can create the recipe by hand instead.

### Edge cases
- Given the recipe book already has a recipe with the same name as the imported one, when the user is about to save, then they are warned and can choose to save it as a new recipe or cancel.
- Given the user chooses to save it as a new recipe, then the existing recipe stays unchanged and the imported one is added alongside it.
- Given the user chooses to cancel, then nothing is added to the recipe book.

## Out of scope
- Handling of pages with incomplete data (for example, no number of servings or no preparation steps), and which fields would have to be completed before confirming.
- Importing photos and videos from the page.
- Translating recipes into Spanish.
- Importing from photos, PDFs or social media posts.
- Editing or deleting a saved recipe (covered by sibling story #42).

## Confirmed decisions
- Who can import: both the owner and their partner can import recipes, and the imported recipe goes to the household's shared recipe book.
- How the import works: the user pastes the address of a web page, and one address imports exactly one recipe. Before saving, the user sees the imported recipe and can correct any field. Nothing is added to the recipe book until the user confirms.
- Imported data: the import brings the name, the number of servings, the list of ingredients (with quantity and unit when they exist) and the preparation steps.
- Benefit: saving a recipe found while browsing in the recipe book, without rewriting it by hand.
- Success: the household no longer copies recipes from websites by hand.
- Review before saving: the user sees the imported recipe and can correct any field, and nothing is added until they confirm. Importing from photos, PDFs or social media posts is out of scope. Editing or deleting a saved recipe belongs to sibling story #42.
- Pages in scope: if the page has no recognisable recipe, the user sees a message saying no recipe was found and can create the recipe by hand instead. Photos and videos from the page are not imported in this story. Recipes are not translated into Spanish.
- Duplicates: if a recipe with the same name already exists in the recipe book, the user is warned and chooses between saving it as a new recipe or cancelling. Existing recipes are never overwritten.

## Open questions
- Does the saved recipe keep the link to the original page? If that page later changes or disappears, does the recipe saved in the recipe book stay the same?
- What should the user see if the pasted address is not valid or the page cannot be opened (for example, no connection or the site is down)?
- If a page contains several recipes, what should happen: is the main one imported, does the user choose one, or is the user told that it cannot be imported?
