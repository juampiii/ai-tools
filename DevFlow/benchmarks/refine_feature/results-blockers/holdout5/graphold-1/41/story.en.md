# Import a recipe from a web page

**Work item:** #41
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to import a recipe by giving the address of a web page, so that the household no longer copies recipes from web pages by hand.

## Context and problem
- Two people (the owner and their partner) share one household and speak Spanish.
- They keep recipes, plan the week's menu and obtain a shopping list from it.
- The app is used mostly on a phone, often while browsing cooking websites.
- A recipe has a name, a number of servings, a list of ingredients and the preparation steps.
- Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Today the household copies recipes from web pages by hand.

## Business rules
- Both members of the household (the owner and their partner) can import recipes, with the same permissions.
- The user pastes the address of a web page, and each address imports exactly one recipe.
- The app creates a recipe with a name, a number of servings, a list of ingredients and the preparation steps.
- An ingredient line without a number on the page (such as "sal al gusto") is imported without a quantity.
- Before saving, the user sees the imported recipe and can correct any field. Nothing is added to the recipe book until the user confirms.
- If the user abandons the import without confirming, nothing is added to the recipe book.
- The imported recipe is saved in the household's shared recipe book, and both people see it.
- If a recipe with the same name already exists in the recipe book, the user is warned and chooses between saving it as a new recipe or cancelling. Existing recipes are never overwritten.
- The original web address is kept with the recipe, so that either person can open the source page later.
- The recipe is imported in the original language of the page, without translation.

## Acceptance criteria
### Happy path
- Given a member of the household and a web page that contains a recipe, when they paste the page address, then the app shows a recipe with name, number of servings, ingredients and preparation steps for review.
- Given the imported recipe is shown for review, when the user corrects any field and confirms, then the recipe is saved in the shared recipe book with the corrected values and both people can see it.
- Given a saved imported recipe, when either person looks for the source, then they can open the original web address kept with the recipe.
- Given a page with an ingredient line without a number, such as "sal al gusto", when the recipe is imported, then that ingredient appears without a quantity.
- Given a page in a language other than Spanish, when the recipe is imported, then it is shown in the original language of the page, untranslated.

### Errors
- Given an address whose page cannot be opened (wrong address, deleted page or no connection), when the user tries to import it, then a message says the page could not be accessed and nothing is saved.
- Given a page without a recognizable recipe, when the user tries to import it, then a message says that no recipe was found and the user can create the recipe by hand.

### Edge cases
- Given a recipe with the same name already exists in the recipe book, when the user confirms the import, then the app warns the user and lets them choose between saving it as a new recipe or cancelling, and the existing recipe is not overwritten.
- Given the user abandons the import without confirming, when they leave the flow, then nothing is added to the recipe book.
- Given a page that contains several recipes, when its address is pasted, then exactly one recipe is imported for that address.

## Out of scope
- Importing photos and videos from the page.
- Importing from photos, PDFs or social media posts.
- Translating recipes into Spanish.
- Editing or deleting a saved recipe (covered by sibling story #42).
- Defining which data is mandatory to save the imported recipe (name, servings, ingredients, steps) and whether it can be saved with empty servings or steps.
- Defining what happens when the user pastes an address that was already imported before, even if the recipe was renamed.

## Confirmed decisions
- Both members of the household (the owner and their partner) can import recipes, with the same permissions.
- The user gives the address of a web page with a recipe, and the app creates a recipe with name, number of servings, list of ingredients and preparation steps.
- The desired benefit is that the household no longer copies recipes from web pages by hand.
- The story is considered achieved when the household no longer copies recipes from web pages by hand.
- Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms.
- The user pastes the address of a web page and each address imports exactly one recipe. If the page has no recognizable recipe, a message says that no recipe was found and the user can create it by hand. Out of scope in this story: importing photos and videos from the page, importing from photos, PDFs or social media posts, and translating recipes into Spanish. Editing or deleting a saved recipe belongs to sibling story #42.
- The imported recipe is saved in the household's shared recipe book and both people see it.
- If a recipe with the same name already exists in the recipe book, the user is warned and chooses between saving it as a new recipe or cancelling; existing recipes are never overwritten.
- The original web address is kept with the recipe so that either person can open the source page later.
- If the page cannot be opened (wrong address, deleted page or no connection), a message says that the page could not be accessed and nothing is saved. If the page has no recognizable recipe, a message says that no recipe was found and the user can create it by hand.
- An ingredient line without a number on the page (such as "sal al gusto") is imported without a quantity. Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms.
- The recipe is imported in the original language of the page, without translating it.
- If the user abandons the import without confirming, nothing is added to the recipe book.
