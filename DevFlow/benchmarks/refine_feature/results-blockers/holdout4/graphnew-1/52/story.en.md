# Send a recipe to someone outside the household

**Work item:** #52
**Status:** Ready for technical planning

## User story
As a member of the household, I want to send a recipe from the shared recipe book to a family member or friend outside the household as a link, so that I can share it without having to copy it by hand.

## Context and problem
Two people (the owner and their partner) share one household, speak Spanish and mostly use the app on a phone. They keep recipes in a shared recipe book. A recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo. Today, sharing a recipe with someone outside the household means copying it by hand. This story lets the household share a recipe with relatives or friends without that.

## Business rules
- Any person in the household, including the partner, can send any recipe from the shared recipe book.
- The recipe is sent as a link. The sender shares the link however they prefer, for example by messaging or email.
- The person who receives the link does not need an account or the app to view the recipe.
- The recipient sees a read-only copy with the title, the ingredients, the steps and the photo. They cannot edit it and cannot see anything else from the household.
- Private notes that the household has added to the recipe are never included.
- The link shows the recipe as it was when it was sent. Later changes to the recipe in the household's recipe book are not reflected.
- The link stops working 30 days after it is sent.
- If the recipe is deleted from the household's recipe book, its sent links also stop working.
- A recipe that does not have ingredients or steps cannot be sent.

## Acceptance criteria
### Happy path
- Given a recipe in the shared recipe book that has ingredients and steps, when any person in the household sends it, then a link is produced that the sender can share however they prefer.
- Given a valid link, when the recipient opens it without an account or the app, then they see a read-only copy with the title, the ingredients, the steps and the photo.
- Given a recipe with private notes, when the recipient opens the link, then the private notes are not shown.
- Given a recipe that was sent and then modified in the household's recipe book, when the recipient opens the link, then they see the recipe as it was when it was sent.

### Errors
- Given a recipe that does not have ingredients or steps, when a household member tries to send it, then it is not sent and they see a message asking them to complete the recipe first.
- Given a link sent more than 30 days ago, when the recipient opens it, then they see a message saying the recipe is no longer available.
- Given a recipe that was deleted from the household's recipe book, when the recipient opens a link that was sent for it, then the link no longer works.

### Edge cases
- Given the owner's partner, when they send a recipe that the owner added, then it can be sent, because any household member can send any recipe in the shared recipe book.
- Given a recipe without a photo, when the recipient opens the link, then they see the title, the ingredients and the steps.
- Given a recipient who opens the link, when they look for ways to edit the recipe or see other household content, then none are available.

## Out of scope
- Importing a received recipe into another household's recipe book.
- Sending a full weekly menu or a shopping list to external people.
- Sending several recipes at once, or the entire recipe book.
- Showing the sender a confirmation or other signal that the function worked, for example that the recipient can read the full recipe.

## Open questions
These questions do not block the work.
- Can the sender cancel a link before the 30 days are over so that it stops working?
- What should the user see if the link cannot be generated or shared (for example, when offline)?

## Confirmed decisions
- Any person in the household, including the partner, can send any recipe from the shared recipe book.
- The person who receives the link does not need an account or the app to view the recipe. The recipe is sent as a link that the sender shares however they prefer (for example, by messaging or email).
- The recipient sees a read-only copy with the title, the ingredients, the steps and the photo. They cannot edit it or see anything else from the household. The household's private notes on the recipe are never included.
- Success means the household can share a recipe with relatives or friends without having to copy it by hand.
- Out of scope: importing a received recipe into another household's recipe book, and sending a full weekly menu or a shopping list to external people. Sending several recipes at once or the entire recipe book is not addressed.
- The link shows the recipe as it was when it was sent, and later changes in the household's recipe book are not reflected. The link stops working 30 days after it is sent, and the recipient then sees a message saying the recipe is no longer available. If the recipe is deleted from the household's recipe book, its sent links also stop working.
- A recipe that does not have ingredients or steps cannot be sent, and the user sees a message asking them to complete it first. What happens if sending fails, for example when offline or with a photo that is too large, is not addressed.
