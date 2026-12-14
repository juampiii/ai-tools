# Send a recipe to someone outside the household

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a household, I want to send a recipe to someone outside the household, so that I can share it with family or friends without copying it out by hand.

## Context and problem
- Two people (the owner and their partner) share one household, speak Spanish and keep recipes, plan the week's menu and obtain a shopping list from it.
- The app is mostly used on a phone.
- A recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo.
- Today, sharing a recipe with someone outside the household means copying it out by hand.
- The household member generates a link to the recipe and shares it with the person they choose. When opened on a phone, the receiver sees the title, ingredients, steps and photo in read-only mode.

## Business rules
- Either member of the household (the owner or their partner) can send a recipe.
- The receiver does not need an account or the app to see the recipe.
- The receiver sees a read-only copy with the title, ingredients, steps and photo. They cannot edit it or see anything else from the household.
- Private notes the household added to the recipe are never included in what is sent.
- The link shows the recipe as it was when it was sent. Later changes to the household's recipe are not reflected.
- A link stops working 30 days after it was sent. The receiver then sees a message saying the recipe is no longer available.
- If the recipe is deleted from the household's book, its sent links stop working too.
- If the household edits a recipe after sending it and sends it again, the new link shows the edited version. The previous link keeps showing the original version until it expires.

## Acceptance criteria
### Happy path
- Given a household member is viewing a recipe on their phone, when they generate a link and share it with a person of their choice, then the person can open the link.
- Given a person outside the household has a link and no account or app, when they open it on their phone, then they see the title, ingredients, steps and photo of the recipe in read-only mode.
- Given the owner's partner is viewing a recipe, when they send it, then they can do it just like the owner.
- Given a recipe has private household notes, when it is sent, then the receiver does not see those notes.
- Given the receiver has opened a link, when they look for editing options or other household information, then there are none.

### Errors
- Given a link was sent more than 30 days ago, when the receiver opens it, then they see a message saying the recipe is no longer available.
- Given a recipe was deleted from the household's book, when the receiver opens a link previously sent for it, then they see a message saying the recipe is no longer available.

### Edge cases
- Given the household edited a recipe after sending it, when the receiver opens the original link, then they see the recipe as it was when it was sent.
- Given the household edited a recipe and sent it again, when the receivers open the new and the previous links, then the new link shows the edited version and the previous link shows the original version until it expires.

## Out of scope
- Importing a received recipe into another household's book.
- Sending a whole weekly menu to outsiders.
- Sending a shopping list to outsiders.
- What happens to the links sent by a member who leaves the household.
- What the household member sees if sending fails, for example due to no connection or because the recipe is no longer available.
- What the receiver sees if the recipe has no photo.
- Any limit on how many times the same recipe can be sent or on the number of active links at once for the same recipe.
- Letting the household stop sharing a link before the 30 days have passed.

## Confirmed decisions
- Either member of the household can send a recipe.
- The person who receives the link does not need an account or the app to see the recipe.
- The receiver sees a read-only copy with the title, ingredients, steps and photo; they cannot edit it or see anything else from the household. Private notes the household added to the recipe are never included in what is sent.
- Success is: the household can share a recipe with family or friends without copying it out by hand.
- Importing a received recipe into another household's book is out of scope for this story. Sending a whole weekly menu or a shopping list to outsiders is out of scope.
- The link shows the recipe as it was when it was sent; later changes in the household's recipe are not reflected. A link stops working 30 days after it was sent, and the receiver then sees a message saying the recipe is no longer available. If the recipe is deleted from the household's book, its sent links stop working too.
- The household member generates a link to the recipe and shares it with the person they choose. When opened on a phone, the person sees the title, ingredients, steps and photo in read-only mode.
- The new link shows the edited version and the previous link keeps showing the original version until it expires.

## Open questions
- Can anyone who has the link open it and forward it to other people, or does the household want to limit who can see it?
- If the household sends a recipe again, is a new link always generated with its own 30-day period, without affecting the period of the previous link?
