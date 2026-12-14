# Import a recipe from a web page

**Work item:** #41 (no link available)
**Status:** Ready for technical planning

## User story

As a member of the household (the owner or their partner), I want to import a recipe from a cooking web page, so that I do not have to type it in by hand.

## Context and problem

- From the tracker (work item #41): only the title, "Import a recipe from a web page". There is no description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The app is used mostly on a phone, often while browsing cooking websites.
  - A recipe has a name, a number of servings, a list of ingredients and the preparation steps.
  - An ingredient has a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu"; #39 "Generate a shopping list from the weekly menu"; #42 "Edit and delete recipes".

## Business rules

- To import, the user pastes the address of a web page. One address imports exactly one recipe.
- The recipe's name, servings, ingredients and preparation steps are taken from the page. Whatever the page does not provide stays empty for the user to fill in.
- Ingredients keep their quantity and unit exactly as written on the page. Nothing is converted. An ingredient line without a number, such as "sal al gusto", is imported with no quantity.
- Recipes are imported in the language of the page. They are not translated into Spanish.
- Before saving, the user sees the imported recipe and can correct any field. Nothing is added to the recipe book until the user confirms.
- The original web address is kept with the recipe, so either person can open the source page later.
- If the page has no recognisable recipe, the user is told that no recipe was found and can create the recipe by hand instead.
- If the page cannot be opened (wrong address, page removed or no connection), the user is told that the page could not be reached. Nothing is saved.
- If a recipe with the same name already exists in the recipe book, the user is warned and chooses between saving the import as a new recipe or cancelling. Existing recipes are never overwritten.

## Acceptance criteria

### Happy path

- Given a pasted address of a page that contains a recipe, when the user imports it, then they see the recipe with the name, servings, ingredients and preparation steps of the page, and can correct any field.
- Given the imported recipe on screen, when the user confirms, then it is added to the recipe book together with the original web address, and either person can open the source page from it.
- Given the imported recipe on screen, when the user does not confirm, then nothing is added to the recipe book.
- Given a page with the ingredient "2 cucharadas de aceite", when it is imported, then the ingredient shows the quantity and unit as written, with no conversion.
- Given a page with an ingredient line without a number, such as "sal al gusto", when it is imported, then that ingredient has no quantity.
- Given a page in a language other than Spanish, when it is imported, then the recipe keeps the language of the page.

### Errors

- Given a page with no recognisable recipe, when the user imports it, then they see a message saying no recipe was found and can create the recipe by hand. Nothing is saved.
- Given an address that cannot be opened, when the user imports it, then they see a message saying the page could not be reached. Nothing is saved.

### Edge cases

- Given a recipe with the same name already in the recipe book, when the user imports another one with that name, then they are warned and can save it as a new recipe or cancel. The existing recipe stays unchanged.
- Given a page with photos or videos, when it is imported, then they are not imported.
- Given one pasted address, when it is imported, then at most one recipe results.
- Given a page that does not provide some of the data (for example, the servings), when it is imported, then that field is empty for the user to fill in.

## Out of scope

- Importing photos or videos from the page.
- Translating imported recipes into Spanish.
- Importing from photos, PDFs or social media posts.
- Importing several recipes from one address, or several addresses at once.
- Editing or deleting a saved recipe (sibling story #42).
- Deciding, in this story, which name the duplicate warning compares (the one on the page or the one after the user's corrections), and whether a recipe without servings may be saved. The user left both out of scope for now.

## Confirmed decisions

- Role and benefit: either household member imports a recipe from a web page to avoid retyping it, and the recipe ends up in the shared recipe book.
- Input is a pasted address, one address for one recipe.
- Content of the import, no conversion, no translation, photos and videos out of scope.
- Missing data stays empty to be filled in. Lines without a number are imported with no quantity.
- Review and correction before saving, with nothing added until the user confirms.
- The original web address is kept with the recipe.
- Behaviour when there is no recipe, when the page cannot be reached and when the name already exists.
- The exclusions listed above, including the two details the user left out of scope for now.

## Pending proposals

None.

## Open questions

None that block. Non-blocking, to be raised during technical planning if needed: which name the duplicate warning compares, and whether a recipe without servings may be saved. The user left both out of scope for now.

## Dependencies

- The shared recipe book (sibling item) is where the imported recipe ends up.
- #42 "Edit and delete recipes" covers changes after saving. This story only covers the review before saving.
- #39 "Generate a shopping list from the weekly menu" may depend on the servings of a recipe. The rule on servings left out of scope here may need to be settled there.
