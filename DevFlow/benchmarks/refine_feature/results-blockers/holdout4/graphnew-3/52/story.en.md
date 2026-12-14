# Send a recipe to someone outside the household

**Work item:** #52
**Status:** Ready for technical planning

## User story
As a member of the household, I want to send a recipe from the shared recipe book to someone outside the household as a link, so that I can share it with family or friends without having to copy it by hand.

## Context and problem
Two people (the owner and their partner) share one household and use the app mostly on a phone. They keep recipes, plan the week's menu and get a shopping list from it. A recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo. Today there is no way to share a recipe with someone outside the household without copying it by hand.

## Business rules
- Any person in the household can send any recipe from the shared recipe book. This includes both the owner and their partner.
- The recipe is sent as a link. The sender chooses how to share it, for example through a messaging app or by email.
- The person who receives the link does not need an account or the app to see the recipe.
- The recipient sees a read-only copy with the title, ingredients, steps and photo.
- The recipient cannot edit the recipe and cannot see anything else from the household.
- The household's private notes on a recipe are never included in what is sent.
- The link shows the recipe as it was when it was sent. Later changes to the household's recipe are not reflected.
- The link stops working 30 days after it is sent. After that, the recipient sees a message saying the recipe is no longer available.
- If the recipe is deleted from the household's recipe book, the links already sent for it also stop working.

## Acceptance criteria
### Happy path
- Given a recipe in the shared recipe book, when any person in the household sends it, then a link is produced that the sender can share through the channel they choose, such as a messaging app or email.
- Given a recipient who has no account and does not have the app, when they open a valid link, then they see a read-only copy of the recipe with its title, ingredients, steps and photo.
- Given a recipient who opened a valid link, when they look at the page, then they cannot edit the recipe and cannot see anything else from the household.
- Given a recipe that has private household notes, when it is sent, then the recipient does not see those notes.

### Errors
- Given a link that was sent more than 30 days ago, when someone opens it, then they see a message saying the recipe is no longer available.
- Given a recipe that was deleted from the household's recipe book, when someone opens a link that was sent for it, then the link no longer works.

### Edge cases
- Given a recipe that was edited after it was sent, when the recipient opens the link, then they see the recipe as it was when it was sent, without the later changes.

## Out of scope
- Importing a received recipe into another household's recipe book.
- Sending a full weekly menu to external people.
- Sending a shopping list to external people.
- Letting the sender stop sharing a recipe so that the link stops working, and deciding whether any person in the household or only the sender can do it.
- Deciding whether links sent by a person who leaves the household keep working or stop working.

## Confirmed decisions
- Any person in the household can send any recipe from the shared recipe book, both the owner and their partner.
- The person who receives the link does not need an account or the app to see the recipe.
- The recipient sees a read-only copy with the title, ingredients, steps and photo. They cannot edit it or see anything else from the household.
- Importing a received recipe into another household's recipe book is out of scope for this story.
- A read-only copy with the title, ingredients, steps and photo is sent. The household's private notes on the recipe are never included.
- The goal is that the household can share a recipe with family or friends without having to copy it by hand.
- Success means the household can share a recipe with family or friends without copying it by hand. The recipient sees a read-only copy with the title, ingredients, steps and photo, and cannot edit it or see anything else from the household.
- The recipe is sent as a link that the sender chooses how to share, for example through a messaging app or by email.
- Out of scope: importing a received recipe into another household's recipe book, and sending external people a full weekly menu or a shopping list.
- The link stops working 30 days after it is sent. The recipient then sees a message saying the recipe is no longer available. They need no account or app to see it.
- The link shows the recipe as it was when it was sent. Later changes to the household's recipe are not reflected.
- If the recipe is deleted from the household's recipe book, the links sent for it also stop working.

## Open questions
These questions do not block the work.
- If someone opens a link for a recipe that was already deleted from the recipe book, should they see the same "recipe not available" message as with an expired link?
- If the same recipe is sent several times, does each link expire 30 days after its own sending?
