# Import a recipe from a web page

**Work item:** #41
**Status:** Ready for technical planning

## User story
As a member of the household (the owner or their partner), I want to import a recipe by pasting the address of a web page, so that we no longer have to copy recipes from websites by hand.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The app is used mostly on a phone, often while they browse cooking websites. A recipe has a name, a number of servings, a list of ingredients and the preparation steps. Each ingredient has a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number. Today the household copies recipes from websites by hand. This story is part of epic #33, "Shared household meal planning and shopping".

## Business rules
- Both people in the household can import recipes.
- To import, the user pastes the address of a web page.
- One address imports exactly one recipe.
- The import brings the name, the number of servings, the list of ingredients (with quantity and unit when they exist) and the preparation steps.
- Before saving, the user sees the imported recipe and can correct any field.
- Nothing is added to the recipe book until the user confirms.
- Recipes are not translated into Spanish.

## Acceptance criteria
### Happy path
- Given a household member who has the address of a web page with a recipe, when they paste the address to import, then they see the imported recipe with its name, number of servings, ingredients and preparation steps.
- Given an imported recipe shown for review, when the user corrects any field, then the corrected value is the one kept for saving.
- Given an imported recipe shown for review, when the user confirms, then the recipe is added to the recipe book.
- Given an imported recipe shown for review, when the user has not confirmed, then nothing has been added to the recipe book.
- Given that either the owner or their partner is using the app, when they import a recipe from a web page, then the import is available to them.

### Errors
- Given a web page with no recognizable recipe, when the user imports it, then they see a message saying that no recipe was found, and they can create the recipe by hand.
- Given an address that cannot be opened (wrong address, deleted page or no connection), when the user imports it, then they see a message saying that the page could not be accessed, and nothing is saved.

### Edge cases
- Given a recipe ingredient with no quantity or unit (such as "sal al gusto"), when the recipe is imported, then the ingredient is shown with its name and without a quantity or unit.
- Given a recipe page in a language other than Spanish, when the user imports it, then the recipe is shown in its original language, not translated.
- Given a web page address, when the user imports it, then exactly one recipe is imported from it.

## Out of scope
- Importing photos and videos from the page.
- Translating recipes into Spanish.
- Importing from photos, PDFs or social media posts.
- Editing or deleting a saved recipe (belongs to sibling story #42).
- Rules about saving an incomplete recipe when the page lacks data (for example, no servings), including which fields (name, ingredients, steps) must be complete before confirming.

## Confirmed decisions
- Both people in the household can import recipes.
- To import, the user pastes the address of a web page. One address imports exactly one recipe.
- The import brings the name, the number of servings, the list of ingredients (with quantity and unit when they exist) and the preparation steps.
- Before saving, the user sees the imported recipe and can correct any field. Nothing is added to the recipe book until the user confirms.
- Success is that the household no longer copies recipes from websites by hand.
- Photos and videos from the page are not imported in this story. Recipes are not translated into Spanish. Importing from photos, PDFs or social media posts is out of scope. Editing or deleting a saved recipe belongs to sibling story #42.
- If the page has no recognizable recipe, the user sees a message saying that no recipe was found, and can create the recipe by hand.
- If the page cannot be opened (wrong address, deleted page or no connection), the user sees a message saying that the page could not be accessed, and nothing is saved.

## Open questions
These questions do not block the work.
- Should the imported recipe keep a link to the source page so it can be consulted later, and should the saved recipe be visible to both people in the household?
- What should happen if the page contains several recipes, or if the recipe already exists in the recipe book (show a warning, or allow duplicating it)?
