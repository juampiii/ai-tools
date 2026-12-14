# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people by email and remove members, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". The people who live together should work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- There are two roles, owner and member.
- The owner and the members see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and includes a link.
- The link expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A household can have at most 6 people, owner included. Nobody can join a household that already has 6 people.
- A person can belong to only one household at a time.
- A member can leave the household whenever they want.
- The recipes a person created stay in the household when that person leaves or is removed.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. The owner must first hand ownership to another member.

## Acceptance criteria
### Happy path
- Given the owner of a household with fewer than 6 people, when the owner invites an email address that does not belong to any household, then an invitation with a link is sent to that address.
- Given a valid invitation that has not expired and has not been cancelled, when the invited person uses the link to join and the household has fewer than 6 people, then the person becomes a member and sees the same recipes, menu and shopping list as the owner.
- Given a pending invitation that has not been accepted, when the owner cancels it, then the invitation is cancelled.
- Given a household with members, when the owner removes a member, then that person loses access to everything immediately and the recipes they created stay in the household.
- Given a member of a household, when the member leaves, then they lose access to everything immediately and the recipes they created stay in the household.
- Given an owner of a household with other members, when the owner hands ownership to another member, then that member becomes the owner and the previous owner can then leave the household.

### Errors
- Given the owner, when they invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given a household that already has 6 people, when anyone tries to join it, then they cannot join.
- Given an owner of a household that has other members, when the owner tries to leave without handing over ownership, then they cannot leave.
- Given a person who is a member (not the owner), when they try to invite someone or remove a member, then the action is not allowed, because only the owner can do both.

### Edge cases
- Given an invitation link older than 7 days, when someone uses it, then the invitation has expired and cannot be used to join.
- Given an invitation that the owner has cancelled, when someone uses its link, then it cannot be used to join.

## Out of scope
- What the person sees when opening an expired, cancelled or already-used link, or when opening a link while the household already has 6 people, and what the owner sees when trying to invite with a full household.
- What the invited person has to do to join when opening the link (whether an existing account is needed or one can be created then), and how the current partner becomes a member of the existing household.
- What happens when the same address is invited twice, and what happens when a person who left or was removed wants to join again.
- What happens to the household and its recipes, menu and shopping list when the owner is the only person in the household and wants to leave.
- Notifications, audit history and any roles beyond owner and member.

## Confirmed decisions
- Only the owner can invite people and remove members. The person who created the household is its owner and everyone else is a member.
- There are two roles, owner and member. Members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content.
- Managing access includes inviting people and removing members, and only the owner can do both.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- The owner cannot leave while the household has other members and must first hand ownership to another member.
- A removed or departed person loses access to everything immediately.
- The main benefit and the success criterion are the same: a new person can join with one link and the household can change without losing recipes.
- A household can have at most 6 people, owner included. Nobody can join if the household already has 6 people.
- The invitation is sent to an email address and includes a link that expires after 7 days.
- A person can belong to only one household at a time.
- Invitations to an address that already belongs to another household are rejected with a clear message.
- The owner can cancel an invitation that has not been accepted yet.

## Open questions
- Cuando una persona se va o es quitada del hogar, ¿qué pasa con los elementos del menú y de la lista de la compra que añadió? ¿Se quedan en el hogar igual que las recetas, o se eliminan?
