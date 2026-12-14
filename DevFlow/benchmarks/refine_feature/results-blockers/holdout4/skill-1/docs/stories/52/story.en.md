# Send a recipe to someone outside the household

**Work item:** #52 (no link available; tracker not accessible in this run)
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to send a recipe to someone outside the household as a link, so that the household can share a recipe with family or friends without copying it out by hand.

## Context and problem

- From work item #52: only the title, "Send a recipe to someone outside the household". There is no description.
- From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish; they keep recipes, plan the week's menu and get a shopping list from it; the app is mostly used on a phone.
- From the epic: a recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo.
- Sibling items, by title only: "Shared recipe book"; "Plan the weekly menu"; #40 "Manage the household shopping list"; "Invite a partner to the household".

## Business rules

- The recipe is sent as a link. The sender chooses how to share it (for example by messaging app or email).
- The person who receives the link does not need an account or the app to see the recipe.
- The receiver sees a read-only copy with the title, ingredients, steps and photo. They cannot edit it and cannot see anything else from the household.
- Private notes that the household added to the recipe are never included.
- Either person in the household can send any recipe from the shared recipe book.
- A recipe that has no ingredients and no steps cannot be sent. The user sees a message asking them to complete it first.
- The link shows the recipe as it was when it was sent. Later changes to the household's recipe are not reflected.
- A link stops working 30 days after it was sent. The receiver then sees a message saying the recipe is no longer available.
- If the recipe is deleted from the household's recipe book, its sent links stop working too.

## Acceptance criteria

### Happy path

- Given a recipe in the shared recipe book with ingredients and steps, when either member sends it, then they get a link they can share by the means they choose.
- Given a link sent less than 30 days ago, when someone without an account or the app opens it, then they see the title, ingredients, steps and photo (when the recipe has one), read-only.
- Given a recipe with private household notes, when the link is opened, then the notes are not visible.
- Given a recipe edited after the link was sent, when the link is opened, then it shows the recipe as it was when sent.

### Errors

- Given a recipe with no ingredients and no steps, when a member tries to send it, then no link is created and a message asks them to complete the recipe first.
- Given a link sent 30 days ago or more, when it is opened, then the receiver sees a message saying the recipe is no longer available.
- Given a recipe deleted from the recipe book, when one of its sent links is opened, then the recipe is not shown.

### Edge cases

- Given a recipe without a photo, when the link is opened, then the receiver sees the rest of the recipe without a photo.

## Out of scope

- Importing a received recipe into another household's recipe book.
- Translating the recipe for the receiver (it is shown as written).
- Limits on how many links or how often a household can send.
- Choosing the language of the fixed messages the receiver sees (for example "no longer available").
- Withdrawing a link before it expires.
- Sending the same recipe again as a new link.
- Specifying what the receiver sees when a link stops working because the recipe was deleted (only that the recipe is not shown).

## Confirmed decisions

- The business rules above, confirmed by the user in rounds 1 and 2. The benefit and the use of a link instead of the phone's sharing options come from the user's own replies.
- The exclusions listed in "Out of scope", confirmed by the user as "out of scope for now".
- Sending the same recipe again is out of scope (user reply, round 5).
- For a deleted recipe, the user only confirmed that its links stop working. No message was defined, so it is left out of this story.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- Needs recipes in the household's shared recipe book (sibling "Shared recipe book"). Its content is not known, so the planning should check that it exists.
