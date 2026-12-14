# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people to it and manage their access, so that people who live together work on the same recipes, menu and shopping list, and the household can change without losing recipes.

## Context and problem
Epic #33, "Shared household meal planning and shopping", aims for the people who live together to work on the same recipes, weekly menu and shopping list. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. Access to the household gives access to the shared recipes, the weekly menu and the shopping list.

Success is that a new person can join the household with one link, and that the household can change (people joining or leaving) without losing recipes.

## Business rules
- The person who creates the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and contains a link that expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- Invited people become members.
- Members and the owner see the same recipes, menu and shopping list. They have the same content permissions, and the owner has no extra powers over the content.
- A person can belong to only one household at a time.
- A household can have at most 6 people, owner included.
- An invitation for an address that already belongs to another household is rejected with a clear message.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first transfer ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner of a household with fewer than 6 people, when I invite an email address that does not belong to another household, then an invitation with a link that expires after 7 days is sent to that address.
- Given a person has a valid invitation link, when they open it and accept, then they become a member and see the same recipes, menu and shopping list as the owner.
- Given an invitation has not been accepted yet, when the owner cancels it, then the invitation is cancelled.
- Given I am the owner and the household has a member, when I remove that member, then they lose access to the recipes, menu and shopping list immediately.
- Given I am a member, when I leave the household, then I lose access to everything immediately and the recipes I created stay in the household.

### Errors
- Given I am the owner, when I invite an address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am a member and not the owner, when I try to invite someone or remove a member, then the action is not allowed.

### Edge cases
- Given I am the owner and the household has other members, when I try to leave, then I cannot until I transfer ownership to another member.
- Given I am the owner and I have transferred ownership to another member, when I leave, then I lose access to the household immediately.
- Given the household already has 6 people, when the owner tries to add another person, then the household does not exceed 6 people.
- Given an invitation was sent more than 7 days ago, when the person opens the link, then the invitation has expired and cannot be used to join.

## Out of scope
- How the current two-person household is migrated to the new model (who becomes owner and who becomes member).
- The language in which invitations and messages are written.
- Whether pending invitations count toward the maximum of 6 people, whether a link is single-use or reusable, and how many pending invitations can exist at once.
- Which email address may be used to accept an invitation (the one it was sent to or another), and whether someone without an account can create one when joining.
- Whether a removed or departed person can be invited again, and whether an accepted invitation is closed and cannot be used again.
- The messages shown when opening an expired, used or cancelled link, and what the owner sees when trying to invite while the household has 6 people.
- Which invitation wins when two pending invitations compete for the last seat and what the other person sees, and what happens when someone accepts just as the owner cancels the invitation or removes them.
- What happens when the household is left with only one person, and whether it can continue to exist that way.
- What happens to the household and to its recipes, menu and shopping list when the owner is the only person and wants to leave or delete the household.

## Confirmed decisions
- The person who creates the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- A person can belong to only one household at a time.
- A household can have at most 6 people, owner included.
- Invitations for an address that already belongs to another household are rejected with a clear message.
- Notifications, audit history, and roles beyond owner and member are out of scope for now.
- The owner can cancel an invitation that has not been accepted yet.
- Invited people become members. Members and the owner see the same recipes, menu and shopping list, with the same content permissions. The owner has no extra powers over the content.
- Access to the household gives access to the shared recipes, the weekly menu and the shopping list.
- An invitation is sent to an email address and contains a link that expires after 7 days.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first transfer ownership to another member.
- Success is that a new person can join the household with one link, and that the household can change (people joining or leaving) without losing recipes.

## Open questions
- Cuando un miembro se va o es quitado, ¿qué pasa con el menú semanal y la lista de la compra que creó o editó: se quedan en el hogar igual que sus recetas?
