# Send a recipe to someone outside the household

**Work item:** #52
**Status:** Ready for technical planning

## User story
As a person in the household, I want to send any recipe from the shared recipe book to someone outside the household, so that I can share a recipe with family or friends without having to copy it by hand.

## Context and problem
Work item #52 belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone. A recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo.

Today, sharing a recipe with family or friends means copying it by hand. The feature works if the household can share a recipe with family or friends without copying it by hand.

## Business rules
- Any person in the household (the household owner or their partner) can send any recipe from the shared recipe book.
- A recipe is sent as a link. The sender chooses how to share it (for example, through a messaging app or by email).
- The recipient does not need an account or the app to view the recipe.
- The recipient receives a read-only copy with the title, ingredients, steps and photo (if the recipe has one).
- The recipient cannot edit the recipe and cannot see anything else from the household.
- The household's private notes are never included in what is sent.
- The link shows the recipe as it was when it was sent. Later changes to the household's recipe are not reflected.
- The link stops working 30 days after it is sent.
- If the recipe is deleted from the household's recipe book, its sent links also stop working.

## Acceptance criteria
### Happy path
- Given a recipe in the shared recipe book, when any person in the household sends it, then a link is produced that the sender can share through the method of their choice (for example, a messaging app or email).
- Given a recipient who has no account and no app, when they open the link within 30 days of it being sent, then they see a read-only copy with the title, ingredients, steps and photo (if the recipe has one).
- Given a recipe with private household notes, when it is sent, then the recipient does not see those notes.
- Given a recipe that was edited after it was sent, when the recipient opens the link, then they see the recipe as it was when it was sent.

### Errors
- Given a link sent more than 30 days ago, when the recipient opens it, then they see a message saying the recipe is no longer available.
- Given a recipe that was deleted from the household's recipe book after being sent, when the recipient opens its link, then the link no longer works.

### Edge cases
- Given a recipe without a photo, when it is sent, then the recipient sees the title, ingredients and steps without a photo.
- Given a recipient viewing the shared recipe, when they look for ways to change it or to see other household content, then they find none.

## Out of scope
- Importing a received recipe into another household's recipe book.
- Sending a full weekly menu or a shopping list to people outside the household.
- Letting the household stop sharing an already sent recipe (deactivating the link), including who could do it.

## Confirmed decisions
- Any person in the household can send any recipe from the shared recipe book: the household owner or their partner.
- The recipe is sent as a link that the sender chooses how to share (for example, through a messaging app or by email). The recipient needs no account or app to view the recipe.
- The recipient receives a read-only copy with title, ingredients, steps and photo (if it has one). They cannot edit it or see anything else from the household. The household's private notes are never included in what is sent.
- The benefit for the sender is sharing a recipe with family or friends without having to copy it by hand.
- The feature works if the household can share a recipe with family or friends without copying it by hand: any person in the household can send any recipe from the shared recipe book through a link they choose how to share (for example, by messaging or email), and the recipient sees a read-only copy with title, ingredients, steps and photo, without being able to edit it or see anything else from the household.
- In scope: the recipient sees a read-only copy with title, ingredients, steps and photo, without being able to edit it or see anything else from the household. Out of scope: importing a received recipe into another household's recipe book, and sending a full weekly menu or a shopping list to external people.
- The link stops working 30 days after it is sent, and then the recipient sees a message saying the recipe is no longer available.
- The link shows the recipe as it was when it was sent; later changes to the household's recipe are not reflected.
- If the recipe is deleted from the household's recipe book, its sent links also stop working.

## Open questions
- What does the recipient see if they open a link to a recipe that has already been deleted, or if the link is not valid? And what does the sender see if they cannot share the link?
- What happens if the household sends the same recipe more than once (different links, each with its own 30 days), or if the recipient forwards the link to other people (anyone who has it can open it, with no limit on the number of times)?
