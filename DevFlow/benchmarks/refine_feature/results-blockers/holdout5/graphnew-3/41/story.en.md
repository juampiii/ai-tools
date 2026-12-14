# Import a recipe from a web page

**Work item:** #41
**Status:** Ready for technical planning

## User story
As a member of the household (either of the two people who share it), I want to import a recipe by pasting the address of a web page, so that I can save in the recipe book a recipe I find while browsing a cooking website, without having to type it by hand.

## Context and problem
The household is two people (the owner and their partner) who share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The app is used mostly on a phone, often while browsing cooking websites. A recipe has a name, a number of servings, a list of ingredients and the preparation steps. Each ingredient has a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number.

Today, a recipe found on a cooking website has to be typed in by hand to get it into the recipe book. This story lets the person import it from the page's address instead.

## Business rules
- Either of the two people in the household can import a recipe.
- The imported recipe goes into the shared recipe book, which both people see.
- The name, servings, ingredients and steps are taken from the page.
- Ingredients keep the quantity and unit as they appear on the page, with no conversion.
- An ingredient with no number on the page is imported without a quantity.
- To import, the person pastes the address of a web page.
- One address imports exactly one recipe.
- The original web address is saved with the recipe, so either person can open the source page later.
- Before saving, the person sees the imported recipe and can correct any field.
- Nothing is added to the recipe book until the person confirms.

## Acceptance criteria
### Happy path
- Given a household member has pasted the address of a page with a recognizable recipe, when they start the import, then they see the recipe with the name, servings, ingredients and steps taken from the page, and the quantities and units as they appear there, without conversion.
- Given the person is viewing the imported recipe before saving, when they correct any field and confirm, then the recipe is saved in the shared recipe book with their corrections and with the original web address.
- Given the person is viewing the imported recipe and has not confirmed yet, when they look at the recipe book, then the recipe has not been added.
- Given a recipe has been imported and saved, when the other person of the household opens the recipe book, then they see the recipe and can open the original page from its saved address.

### Errors
- Given the pasted address leads to a page with no recognizable recipe, when the person starts the import, then they see a message saying that no recipe was found, and they can create the recipe by hand.
- Given the page cannot be opened (incorrect address, deleted page or no connection), when the person starts the import, then they see a message saying that the page could not be accessed, and nothing is saved.

### Edge cases
- Given the page lists an ingredient with no number (for example, "sal al gusto"), when the recipe is imported, then that ingredient appears without a quantity.

## Out of scope
- Importing photos or videos from the page.
- Translating recipes into Spanish.
- Importing from photos, PDFs or social media posts.
- Editing or deleting a saved recipe (covered by sibling story #42).

## Confirmed decisions
- Who can import a recipe from a web page? Both people in the household can import recipes.
- What does the person get when importing? Either person in the household can import a recipe, and the imported recipe goes to the shared recipe book that both see. The name, servings, ingredients and steps are taken from the page. Ingredients keep the quantity and unit as they appear, without conversion. Before saving, the person sees the imported recipe and can correct any field; nothing is added to the recipe book until they confirm. An ingredient without a number on the page (for example, "sal al gusto") is imported without a quantity.
- Can the person review and correct the recipe before saving it? The person can review and correct any field of the recipe before saving it. Nothing is added to the recipe book until they confirm.
- What concrete benefit does the person seek? To save in the recipe book a recipe they find while browsing a cooking website, without having to type it by hand.
- How will users know the import worked? An import is considered correct when the name, servings, ingredients and steps have been taken from the page, with quantities and units as they appear, without conversion. Before saving, the person sees the recipe and confirms it. If the page has no recognizable recipe, the person sees a message saying that no recipe was found and can create it by hand. If the page cannot be opened (incorrect address, deleted page or no connection), the person sees a message saying that the page could not be accessed, and nothing is saved.
- What is the scope of the import? To import, the person pastes the address of a web page; one address imports exactly one recipe. The original web address is saved with the recipe, so either person can open the source page later. If the page has no recognizable recipe, a message says that no recipe was found and the person can create it by hand. Out of scope in this story: importing photos or videos from the page, translating recipes into Spanish, and importing from photos, PDFs or social media posts. Editing or deleting a saved recipe belongs to sibling story #42.

## Open questions
These questions do not block the work.
- If the person abandons the import without confirming, or imports a page that was already imported before (same address), what should happen? Is it discarded without saving anything, and is the duplicate recipe allowed or flagged with a warning?
- If the page has incomplete recipes (for example, without servings or without steps) or several recipes, what should the person see? Is whatever is available imported, and the rest left empty to complete before saving?
