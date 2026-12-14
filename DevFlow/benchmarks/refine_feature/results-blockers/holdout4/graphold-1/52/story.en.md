# Send a recipe to someone outside the household

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a household, I want to send a recipe from our shared recipe book to someone outside the household, so that we can share a recipe with family or friends without copying it out by hand.

## Context and problem
The household (two people, the owner and their partner) keeps recipes in a shared recipe book. Each recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo. The app is mostly used on a phone. Today there is no way to share a recipe with someone outside the household without copying it out by hand.

## Business rules
- Either person in the household can send any recipe from the shared recipe book.
- A recipe is sent as a link. The sender chooses how to share it (for example by messaging app or email).
- The person who receives the link does not need an account or the app to see the recipe.
- The receiver sees a read-only copy with the title, ingredients, steps and photo. They cannot edit it or see anything else from the household.
- Private notes the household added to the recipe are never included in what is sent.
- Anyone who has the link can see the recipe, read-only, until the 30 days have passed.
- A link stops working 30 days after it was sent. After that, the receiver sees a message saying the recipe is no longer available.
- A recipe that has no ingredients and no steps cannot be sent. The user sees a message asking to complete it first.
- The link shows the recipe as it was when it was sent. Later changes to the household's recipe are not reflected.
- If the recipe is deleted from the household's book, its sent links stop working too.

## Acceptance criteria
### Happy path
- Given a recipe in the shared recipe book with ingredients or steps, when either person in the household sends it, then a link is produced that they can share by the means they choose.
- Given a valid link less than 30 days old, when someone without an account or the app opens it, then they see a read-only copy with the title, ingredients, steps and photo.
- Given a recipe with private household notes, when the link is opened, then the notes are not shown.
- Given a recipe edited after it was sent, when the link is opened, then it shows the recipe as it was when it was sent.

### Errors
- Given a recipe with no ingredients and no steps, when a user tries to send it, then they see a message asking them to complete it first and no link is produced.
- Given a link sent more than 30 days ago, when someone opens it, then they see a message saying the recipe is no longer available.
- Given a recipe deleted from the household's book, when someone opens a link previously sent for it, then the recipe is not shown.

### Edge cases
- Given a link that was forwarded to other people, when any of them opens it within 30 days, then they see the read-only recipe.
- Given a receiver viewing the recipe, when they look for anything else from the household, then nothing else is accessible and they cannot edit the recipe.

## Out of scope
- How the sender knows the sending worked, and how the receiver knows they can see the recipe.
- Sending anything other than what was decided (for example the weekly menu or the shopping list), and whether the receiver can save the recipe in their own recipe book.
- Letting the sender withdraw access to a link before the 30 days have passed.
- What happens to links already sent if the partner leaves the household or the household is dissolved.

## Open questions
- If the same recipe is sent several times, does each send generate a new link with its own 30 days, independent of the previous ones?

## Confirmed decisions
- Either person in the household can send any recipe from the shared recipe book.
- The person who receives the link does not need an account or the app to see the recipe.
- The recipe is sent as a link that the person chooses how to share (for example by messaging app or email).
- The receiver sees a read-only copy with the title, ingredients, steps and photo; they cannot edit it or see anything else from the household.
- Private notes the household added to the recipe are never included in what is sent.
- Success is: the household can share a recipe with family or friends without copying it out by hand.
- A link stops working 30 days after it was sent, and the receiver then sees a message saying the recipe is no longer available.
- A recipe that has no ingredients and no steps cannot be sent; the user sees a message asking to complete it first.
- The link shows the recipe as it was when it was sent; later changes in the household's recipe are not reflected.
- If the recipe is deleted from the household's book, its sent links stop working too.
- Anyone who has the link can see the recipe, read-only, until the 30 days have passed.
