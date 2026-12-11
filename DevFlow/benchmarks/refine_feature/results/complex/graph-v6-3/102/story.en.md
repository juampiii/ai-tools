# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people to the household and remove members, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This item belongs to epic #33, "Shared household meal planning and shopping". In the app, two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The goal of the epic is that the people who live together work on the same recipes, menu and list.

Today the household has exactly two people, and the app has no way to add or remove anyone.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- A household can have at most 6 people, owner included.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- A person can belong to only one household at a time. An invitation for an address that already belongs to another household is rejected with a clear message.
- The owner can cancel an invitation that has not been accepted yet.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member, and they can hand it to any other member.
- Everyone in the household, owner included, works on the same recipes, menu and shopping list. The owner has no extra powers over the content.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address that does not belong to any household, then an invitation with a link is sent to that address and it expires after 7 days.
- Given a new person has a valid, unexpired invitation link, when they use it, then they join the household and work on the same recipes, menu and shopping list as everyone else.
- Given I am the owner, when I remove a member, then that person immediately loses access to everything in the household.
- Given I am a member, when I leave the household, then I immediately lose access and the recipes I created stay in the household.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner and the household has other members, when I hand the ownership to another member, then I can leave the household afterwards.

### Errors
- Given I am the owner, when I invite an address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am a member but not the owner, when I try to invite someone or remove a member, then the action is not carried out.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I cannot leave.
- Given an invitation was sent more than 7 days ago, when the person opens its link, then they cannot join with it.

### Edge cases
- Given a member who created recipes is removed or leaves, when the household changes, then those recipes remain in the household.
- Given the household already has 6 people, when the owner tries to add another one, then the household does not exceed 6 people.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- Changing what members can do.
- The expected benefit of the story for the people in the household.
- Whether the invited person needs to create an account or log in before joining.
- Whether the invited person must explicitly accept the invitation or joins directly.
- What happens if the link is opened with an email different from the one invited.
- Whether the invitation link can be used once or several times.
- Whether several invitations can be pending at once, and whether they count toward the maximum of 6 people.
- Whether the owner can see who is part of the household.
- The step-by-step process for removing a member, and whether the owner must confirm it.
- Resending or regenerating a pending or expired invitation, and what happens to the link of a cancelled invitation.
- What happens if someone opens the link while already in that same household.
- What happens if the household reaches 6 people between sending and accepting an invitation, and the message shown.
- The message shown for an expired, already used, cancelled or invalid link.
- What a member who is not the owner sees when trying to invite or remove someone.
- What happens to the menus and shopping lists that a removed or departed member added or edited.
- Whether an owner who is the only person in the household can leave or delete it, and what happens to the content.

## Confirmed decisions
- Only the owner can invite people and remove members.
- The person who created the household is its owner. Everyone else is a member. Roles beyond owner and member are out of scope for now.
- Everyone in the household works on the same recipes, menu and shopping list. The owner has no extra powers over the content.
- Changing what members can do is out of scope for now.
- Success is: a new person can join with one link, and the household can change without losing recipes.
- In scope: only the owner inviting people and removing members. Out of scope for now: notifications, audit history, and roles beyond owner and member.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message.
- The owner can cancel an invitation that was not accepted yet.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.
- The owner can hand the ownership to any other member of the household.

## Open questions
- Warning: the success criterion says a new person can join with one link, but the user set out of scope how that join works. That covers whether the person needs an account or login, whether they must accept explicitly, what happens if they open the link with a different email, and whether the link is single-use. Without these the criterion can't be checked. Planning can go ahead only if the user accepts that this criterion can't be verified, or defines the join flow. Does the user accept that this criterion can't be verified, or will they define the join flow?
