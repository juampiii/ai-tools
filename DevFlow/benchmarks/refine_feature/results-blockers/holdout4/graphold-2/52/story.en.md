# Send a recipe to someone outside the household

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of the household, I want to send a recipe from the shared recipe book to someone outside the household, so that we can share a recipe with family or friends without copying it out by hand.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone. A recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo.

Today there is no way to share a recipe with someone outside the household. The household would have to copy it out by hand. The work item (#52, part of epic #33, "Shared household meal planning and shopping") has only a title.

## Business rules
- Either person in the household can send any recipe from the shared recipe book.
- The sender chooses the recipe, gets a link and shares it by any means they like, such as messaging or copying the link.
- The person who receives the link does not need an account or the app to see the recipe.
- The receiver sees a read-only copy with the title, ingredients, steps and photo.
- The receiver cannot edit the recipe or see anything else from the household.
- Private notes the household added to the recipe are never included in what is sent.
- The link shows the recipe as it was when it was sent. Later changes to the household's recipe are not reflected.
- A link stops working 30 days after it was sent.
- If the recipe is deleted from the household's book, its sent links stop working too.

## Acceptance criteria
### Happy path
- Given a recipe in the shared recipe book, when either person in the household chooses it and asks to send it, then they get a link they can share by any means, such as messaging or copying the link.
- Given a valid link, when someone without an account or the app opens it, then they see a read-only copy of the recipe with its title, ingredients, steps and photo.
- Given a valid link, when the receiver views the recipe, then they cannot edit it and cannot see anything else from the household.

### Errors
- Given a link sent more than 30 days ago, when someone opens it, then they see a message saying the recipe is no longer available.
- Given a recipe that was deleted from the household's book, when someone opens a link sent for it, then the link does not work.

### Edge cases
- Given a recipe with private household notes, when it is sent, then the notes are not included in what the receiver sees.
- Given a recipe that was edited in the household after the link was sent, when the receiver opens the link within 30 days, then they see the recipe as it was when it was sent.

## Out of scope
- Importing a received recipe into another household's recipe book.
- Sending a whole weekly menu or a shopping list to outsiders.
- Telling the sender that the send worked, such as a notice that it was sent or confirmation that the other person received or opened it.
- Cancelling a sent link before the 30 days are over.
- Letting the household see which recipes it has sent and which are still active.
- What the receiver sees when the recipe has no photo.
- What happens to links already sent if the household ceases to exist.

## Confirmed decisions
- Either person in the household can send any recipe from the shared recipe book.
- The person who receives the link does not need an account or the app to see the recipe. Importing a received recipe into another household's book is out of scope for this story.
- The receiver sees a read-only copy with the title, ingredients, steps and photo. They cannot edit it or see anything else from the household. Private notes the household added to the recipe are never included in what is sent.
- Success is that the household can share a recipe with family or friends without copying it out by hand.
- Importing a received recipe into another household's book is out of scope for this story. Sending a whole weekly menu or a shopping list to outsiders is out of scope.
- The link shows the recipe as it was when it was sent. Later changes to the household's recipe are not reflected.
- A link stops working 30 days after it was sent, and the receiver then sees a message saying the recipe is no longer available.
- If the recipe is deleted from the household's book, its sent links stop working too.
- The sender chooses the recipe, gets a link and shares it by any means they like, such as messaging or copying the link.

## Open questions
- Can the same recipe be sent several times or to several people? If it is sent again, is a new link created with its own 30 days that reflects the current version of the recipe?
- If the person who receives the link forwards it to other people, is it acceptable that anyone who has the link can see the recipe during the 30 days?
