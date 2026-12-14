# Send a recipe to someone outside the household

**Work item:** #52 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a member of a household, I want to send a recipe to someone outside the household, so that we can share it with family or friends without copying it out by hand.

## Context and problem

- From the work item #52: only the title, "Send a recipe to someone outside the household". There is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone. A recipe has a title, a list of ingredients (name, optional quantity, optional unit), preparation steps and an optional photo.
- Sibling items, by title only: "Shared recipe book"; "Plan the weekly menu"; #40 "Manage the household shopping list"; "Invite a partner to the household".
- Expected result: a household member can pass one of their recipes to a person who is not part of the household, who can see it without an account or the app. Success is that the household can share a recipe with family or friends without copying it out by hand.

## Business rules

- Either member of the household can send any recipe of the household. The recipient is someone outside the household.
- The recipe is sent as a link. The member who sends it chooses how to share that link (for example a messaging app or email).
- The person who receives the link does not need an account or the app to see the recipe.
- The receiver sees a read-only copy with the title, ingredients, steps and photo. They cannot edit it and cannot see anything else from the household.
- Private notes that the household added to the recipe are never included in what is sent.
- The sending is a one-time copy of the recipe as it is at the moment of sending. Later changes to the recipe are not reflected on the recipient's side. The recipient gets no access to the household, its other recipes, its menu or its shopping list.
- A link stops working 30 days after it was sent. The receiver then sees a message saying the recipe is no longer available.
- If the recipe is deleted from the household's book, the links already sent for it stop working too.

## Acceptance criteria

### Happy path

- Given a household member viewing a recipe of the household, when they choose to send it outside the household, then they get a link that they can share through the channel of their choice.
- Given a person outside the household with no account and without the app, when they open the link within 30 days of its sending, then they see the title, ingredients, steps and photo of the recipe, read-only.
- Given the receiver has opened the link, then they cannot edit the recipe and cannot see any other recipe, menu, shopping list or data of the household.
- Given the recipe was changed after the link was sent, when the receiver opens the link, then they see the recipe as it was when it was sent.

### Errors

- Given a link sent more than 30 days ago, when someone opens it, then they see a message saying the recipe is no longer available, and not the recipe.
- Given the recipe was deleted from the household's book, when someone opens a link sent for it, then the link does not show the recipe.

### Edge cases

- Given the recipe has private household notes, when the receiver opens the link, then the notes are not shown.

## Out of scope

- The receiver importing a received recipe into another household's book.
- Sending a whole weekly menu or a shopping list to outsiders.
- The receiver editing the recipe (follows from the read-only rule).
- Sending several recipes at once.
- Knowing whether or when the receiver opened the link.
- Specific rules for sending the same recipe repeatedly ("out of scope for now").
- Specific rules for recipes with missing optional data, such as no photo or an ingredient without quantity or unit ("out of scope for now").

## Confirmed decisions

- Either household member can send any recipe of the household (round 1).
- Sending is by a link that the sender shares as they choose; no account or app needed to see it (round 1).
- The receiver sees a read-only copy of title, ingredients, steps and photo; private notes never included (round 1).
- It is a one-time copy at the moment of sending, with no access to the household (round 1).
- Out of scope: importing into another household's book; sending a weekly menu or shopping list (round 1).
- Links expire 30 days after they were sent, and the receiver then sees a "no longer available" message. Deleting the recipe also stops its links (round 2, question 1). This replaces my earlier proposal of links without expiry.
- Success is that the household can share a recipe with family or friends without copying it out by hand (round 2, question 5).
- Out of scope for now: sending several recipes at once, knowing whether the link was opened, repeated-sending rules and missing-optional-data rules (round 2, questions 3, 4 and 6).

## Pending proposals

Round 3 (all pending confirmation; none is a rule yet):

1. **Who can open the link.** Anyone who has the link can see the copy, including people the receiver forwards it to. The sender decides who gets the link. (Carried over: your reply to round 2 question 2 repeated the link rule and did not address this.)
2. **Message for deleted recipes.** A link whose recipe was deleted shows the same "no longer available" message as an expired link.
3. **Stopping a link early.** The sender cannot stop a link before the 30 days, except by deleting the recipe. A manual "stop sharing" is not part of this story.
## Open questions

Both of these block closing the story, because each one can change who can see the recipe or the acceptable result.

1. Is it acceptable that anyone holding the link can see the copy, including people the receiver forwards it to? (proposal 1)
2. Same message for expired and deleted? Can the sender stop a link before 30 days? (proposals 2 and 3)

Non-blocking, for technical planning:

- Repeated sending of the same recipe is out of scope for now (answered twice as "out of scope for now"). The story sets no rule for it; the team decides during planning what happens if it occurs.
- the epic does not list private notes as part of a recipe. Where the household writes them is outside this story; here the only rule is that they are never sent.
