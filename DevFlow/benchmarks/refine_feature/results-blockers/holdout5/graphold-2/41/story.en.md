# Import a recipe from a web page

**Work item:** #41
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to import a recipe by entering the address of a web page, so that the household no longer copies recipes from websites by hand.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. They use the app mostly on a phone, often while browsing cooking websites.

A recipe has a name, a number of servings, a list of ingredients and the preparation steps. Each ingredient has a name, an optional quantity and an optional unit. For example, a line like "sal al gusto" has no number.

Today the household copies recipes from websites by hand. The import is successful when that manual copying is no longer needed.

## Business rules
- Both the owner and their partner can import recipes. An imported recipe goes into the household's shared recipe book.
- The person pastes the address of a web page that contains a recipe. Each address imports exactly one recipe.
- The app creates a recipe from the page, taking its name, servings, ingredients and preparation steps.
- Ingredients keep their quantity and unit exactly as written on the page. Nothing is converted.
- Recipes are not translated into Spanish.
- Before saving, the person sees the imported recipe and can correct any field.
- Nothing is added to the recipe book until the person confirms.
- If the person leaves the import before confirming, everything imported is discarded and nothing is added to the recipe book.
- The original web address is saved with the recipe, so either person can open the source page later.
- If the recipe book already has a recipe with the same name, the person is warned and chooses between saving the import as a new recipe or cancelling. Existing recipes are never overwritten.

## Acceptance criteria
### Happy path
- Given a person has the address of a web page with a recognisable recipe, when they paste it to import, then the app shows a recipe with the name, servings, ingredients and preparation steps taken from the page.
- Given the imported recipe is shown, when the person reviews it, then ingredients show their quantity and unit exactly as written on the page, with nothing converted.
- Given the imported recipe is shown, when the person corrects any field and confirms, then the corrected recipe is added to the household's shared recipe book with the original web address.
- Given the owner or their partner has imported and saved a recipe, when the other person opens the recipe book, then they see the recipe and can open the source page from the saved address.
- Given the imported recipe is shown but not yet confirmed, when the person has not confirmed, then nothing has been added to the recipe book.

### Errors
- Given the page has no recognisable recipe, when the person tries to import it, then the app shows a message that no recipe was found, the person can create the recipe by hand, and nothing is saved.
- Given the address is wrong, the page was removed, or there is no connection, when the person tries to import it, then the app shows a message that the page could not be accessed and nothing is saved.

### Edge cases
- Given a recipe with the same name already exists in the recipe book, when the person tries to confirm the import, then the app warns them and lets them choose between saving it as a new recipe or cancelling, and the existing recipe is not overwritten.
- Given the page is not in Spanish, when the recipe is imported, then its content is kept in the original language and is not translated.
- Given an ingredient line has no quantity or unit (for example "sal al gusto"), when the recipe is imported, then the ingredient is kept without a quantity or unit.
- Given the page's recipe is missing some data (for example servings or steps), when the imported recipe is shown, then the person can correct any field before confirming.
- Given the person cancels or closes the app before confirming, when they come back, then nothing imported was added to the recipe book.
- Given a recipe was saved from a page, when that page later changes or disappears, then the saved recipe stays as it was and keeps the original address.

## Out of scope
- Importing photos and videos from the page.
- Importing from photos, PDFs or social media posts.
- Editing or deleting a saved recipe (belongs to the sibling story #42).
- Deciding whether any fields (name, servings, ingredients, steps) are mandatory before confirming when the page's recipe is incomplete, or whether it can be saved with empty or unreadable fields.
- Deciding which recipe to import when a page contains several recipes.

## Confirmed decisions
- Who can import a recipe: both the owner and their partner can import recipes, and the imported recipe goes into the household's shared recipe book.
- How the person imports: they give the address of a web page with a recipe, and the app creates a recipe with name, servings, ingredients and steps taken from that page.
- Expected benefit: the household no longer copies recipes from websites by hand.
- How to know the import worked: the name, servings, ingredients and preparation steps are taken from the page. Ingredients keep their quantity and unit exactly as written, and nothing is converted.
- Review before saving: the user sees the imported recipe and can correct any field. Nothing is added to the recipe book until the user confirms.
- Out of scope: photos and videos from the page are not imported in this story. Importing from photos, PDFs or social media posts is out of scope. Editing or deleting a saved recipe belongs to the sibling story #42.
- Which pages work: the import is done by pasting a web page address, and each address imports exactly one recipe. If the page has no recognisable recipe, a message says that no recipe was found and the person can create the recipe by hand. Recipes are not translated into Spanish.
- Source link: the original web address is saved with the recipe so either person can open the source page later.
- Page cannot be opened: if the page cannot be opened (wrong address, removed page or no connection), a message says that the page could not be accessed and nothing is saved.
- Duplicate name: if a recipe with the same name already exists in the recipe book, the person is warned and chooses between saving it as a new recipe or cancelling. Existing recipes are never overwritten.
- Incomplete recipe: before saving, the person sees the imported recipe and can correct any field. Nothing is added to the recipe book until the person confirms.
- Abandoning the import: if the person leaves the import before confirming, everything imported is discarded and nothing is added to the recipe book.
- Saved recipe and source page: the saved recipe keeps the name, servings, ingredients and steps taken from the page, and the original web address is kept with it so either person can open the source page later.
