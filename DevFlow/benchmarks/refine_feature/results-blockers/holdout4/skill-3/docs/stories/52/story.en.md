# Send a recipe to someone outside the household

**Work item:** #52 (parent epic #33, "Shared household meal planning and shopping")
**Status:** Needs refinement

## User story

As a household member, I want to send one of our recipes to someone outside the household as a link, so that they can read it without an account or the app, and without me having to retype or describe it.

## Context and problem

- From the epic #33: two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone.
- From the epic #33: a recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo.
- From the work item #52: only the title, "Send a recipe to someone outside the household". There is no description.
- From the user: the recipe leaves the household as a link that the sender shares by the channel they choose (for example a messaging app or email). The receiver needs no account and no app.
- Sibling items, by title only: "Shared recipe book", "Plan the weekly menu", #40 "Manage the household shopping list", "Invite a partner to the household". This story is about people outside the household, so it does not cover inviting a partner.

## Business rules

1. Either member of the household can send any recipe of the household.
2. A recipe is sent as a link. The sender chooses how to share it (for example by messaging app or email).
3. The receiver does not need an account or the app to see the recipe.
4. The receiver sees a read-only copy with the title, ingredients, steps and photo. They cannot edit it and cannot see anything else from the household.
5. Private notes the household added to a recipe are never included in what is sent.
6. What the receiver sees is the recipe as it was when it was sent. Later changes by the household do not reach it. To send the new version, the household sends it again.
7. A link stops working 30 days after it was sent. The receiver then sees a message saying the recipe is no longer available.
8. If the recipe is deleted from the household's recipe book, the links already sent for it stop working too.

## Acceptance criteria

### Happy path

- Given a recipe in the household's book, when a household member sends it, then they get a link that they can share by the channel they choose.
- Given a valid link, when someone outside the household opens it without an account or the app, then they see the title, ingredients, steps and photo of the recipe, and nothing else from the household.
- Given a recipe with private notes, when it is sent, then the receiver does not see the notes.
- Given a recipe that was sent, when the household changes it afterwards, then the link still shows the recipe as it was when it was sent.

### Errors

- Given a link sent more than 30 days ago, when someone opens it, then they see a message saying the recipe is no longer available, and not the recipe.
- Given a link of a recipe that was deleted from the household's book, when someone opens it, then they see the same message.

### Edge cases

- Given a recipe without a photo, or with ingredients without quantity or unit, when it is sent, then the receiver sees it with only the data it has.
- Given a read-only copy, when the receiver tries to change it, then they cannot.

## Out of scope

- Sending a whole weekly menu or a shopping list to people outside the household.
- Importing a received recipe into another household's recipe book.
- Editing the recipe by the receiver.
- Choosing or translating the language in which the receiver sees the recipe (round 2, question 4: "out of scope for now").
- Cancelling a sent link by hand before the 30 days (round 4: "out of scope for now").

## Confirmed decisions

- Round 1, proposal 1: either member of the household can send a recipe.
- Round 1, proposal 4: the receiver gets a copy as it was when sent, not a live view.
- Round 1, proposals 2, 3 and 5 were answered by the user with the rules above (link, no account, read-only, what is shown, private notes excluded, 30-day expiry, deletion stops the links, import and menu or shopping list out of scope).

- Round 2: the user answered questions 1 to 3 by restating rules already confirmed (expiry after 30 days, deletion, no account, snapshot). That does not settle the points asked, so they stay pending in round 3.
- Round 2 and round 3, question 4: language handling is out of scope for now. The user said so twice, so it is no longer a blocking question. The wording and language of the texts around the recipe is left for technical planning, and the story does not define it.
- Round 4: cancelling a link by hand is out of scope for now. A link ends only by the 30-day expiry or because the recipe is deleted.
- Rounds 3 to 5: the user answered the questions about who can open the link and about sending again by restating confirmed rules, so those two points are still pending. The story is paused here with these two blockers.

## Pending proposals

Round 3 (all **pending confirmation**; an "ok" confirms only these). Plain yes/no points:

1. **Who can open it (blocking).** Anyone who has the link can open it, including people it was forwarded to, any number of times until it expires.
2. **Sending again (blocking).** Each time a recipe is sent, a new link is made, showing the recipe as it is at that moment and with its own 30 days. Earlier links stay as they were until they expire.

## Open questions

Both blocking, because each one can change who can do what or the acceptable result. Each has a proposal above.

1. Is it acceptable that anyone with the link, including people it was forwarded to, can open it as often as they want? (round 3, proposal 1)
2. What happens when the same recipe is sent more than once? (round 3, proposal 2)

Not blocking: the language and exact wording of the texts around the recipe, such as the "no longer available" message. The user put language out of scope, so it is solved during technical planning.

## Dependencies

None known.
