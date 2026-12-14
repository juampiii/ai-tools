# Import a recipe from a web page

**Work item:** #41
**Status:** Ready for technical planning

## User story
As a member of a household, I want to import a recipe by pasting the address of a web page, so that I save the work of writing by hand the recipes I find while browsing cooking websites.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. They use the app mostly on a phone, often while browsing cooking websites. Today they have to copy the recipes they find on those websites by hand. A recipe has a name, a number of servings, a list of ingredients and the preparation steps. Each ingredient has a name, an optional quantity and an optional unit.

## Business rules
- Either person in the household (the owner or their partner) can import a recipe.
- An imported recipe is available to both people in the household.
- To import, the user pastes the address of a web page.
- One address imports exactly one recipe.
- The import brings in the name, the number of servings, the list of ingredients (name, plus quantity and unit when they exist) and the preparation steps.
- Before saving, the user sees the imported recipe and can correct any field.
- Nothing is added to the recipe book until the user confirms.

## Acceptance criteria
### Happy path
- Given a user in the household who has the address of a web page with a recipe, when they paste the address to import it, then they see the imported recipe with its name, number of servings, ingredients and preparation steps.
- Given the user is viewing an imported recipe that is not yet saved, when they correct any of its fields, then the corrected values are kept for saving.
- Given the user is viewing an imported recipe that is not yet saved, when they confirm, then the recipe is added to the recipe book and is available to both people in the household.
- Given the user is viewing an imported recipe that is not yet saved, when they leave without confirming, then nothing is added to the recipe book.

### Errors
- Given a pasted address whose page has no recognisable recipe, when the user tries to import it, then they see a message saying that no recipe was found and they can create the recipe by hand instead.

### Edge cases
- Given a page whose recipe includes an ingredient with no quantity or unit (for example, "sal al gusto"), when the user imports it, then that ingredient appears with its name and without a quantity or unit.
- Given one pasted address, when the user imports it, then exactly one recipe is imported.

## Out of scope
- Importing photos and videos from the page.
- Translating imported recipes into Spanish.
- Importing from photos, PDFs or social media posts.
- Editing or deleting a saved recipe (belongs to the sibling story #42).

## Confirmed decisions
- Either person in the household can import a recipe, and it becomes available to both.
- To import, the user pastes the address of a web page; one address imports exactly one recipe.
- The import brings in the name, the number of servings, the list of ingredients (name, and quantity and unit when they exist) and the preparation steps.
- The expected benefit is to save the work of writing by hand the recipes they find while browsing cooking websites.
- Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. Success is that the household no longer copies recipes from websites by hand.
- If the page has no recognisable recipe, the user sees a message saying that no recipe was found and can create the recipe by hand instead.
- Photos and videos from the page are not imported in this story, and recipes are not translated into Spanish.
- Importing from photos, PDFs or social media posts is out of scope; editing or deleting a saved recipe belongs to the sibling story #42.

## Open questions
These questions do not block the story.
- If the imported recipe already exists in the household's recipe book (for example, the same address imported before), should the person be warned, should the import be prevented, or should it simply be allowed?
- If the address is not valid or the page cannot be opened, what should the person see and what can they do next?
- If the page only provides part of the data (for example, no number of servings or no steps), can the incomplete recipe be saved, or must those fields be completed before confirming?
