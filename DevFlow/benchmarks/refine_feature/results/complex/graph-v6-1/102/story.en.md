# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people by email and manage their access, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Today the household has exactly two people, the owner and their partner, and the app has no way to add or remove anyone. The people who live together should work on the same recipes, menu and shopping list.

## Business rules
- There are two roles: owner and member. The person who created the household is the owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- The owner can cancel an invitation that has not been accepted yet.
- Each invitation is sent to an email address and contains a link. It expires after 7 days.
- A household can have at most 6 people, owner included.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- A person can belong to only one household at a time. An invitation to an address that already belongs to another household is rejected with a clear message.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- A person who is removed or who leaves loses access to everything immediately.
- The owner cannot leave while the household has other members. The owner must first transfer ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address, then an invitation with a link is sent to that address and it expires after 7 days.
- Given an invited person has a valid invitation, when they open the link and accept, then they join the household as a member and see the same recipes, menu and shopping list as the owner.
- Given an invitation has not been accepted yet, when I as the owner cancel it, then the invitation is cancelled.
- Given I am the owner and a member is in the household, when I remove that member, then they lose access to everything immediately.
- Given I am a member, when I leave the household, then I lose access to everything immediately and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I transfer ownership to another member and then leave, then I leave the household.

### Errors
- Given I am a member and not the owner, when I try to invite someone or remove a member, then the action is not allowed.
- Given an email address already belongs to another household, when the owner invites it, then the invitation is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership, then I cannot leave and must first transfer ownership to another member.

### Edge cases
- Given the household already has 6 people, including the owner, then it cannot have more people.
- Given an invitation was sent more than 7 days ago and not accepted, then it has expired.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- Defining whether pending invitations count toward the 6-person limit.
- Defining what happens when the same email is invited twice while the first invitation is pending, or when the email belongs to someone who is already a member.
- Defining whether the invited person needs an existing account or one is created on acceptance.
- Defining the messages shown when a link is expired, cancelled, already used or the household is full, and the messages shown to the owner for a full household or an invalid email.
- Defining what happens when the link is opened with a different email address or forwarded to someone else.
- Defining whether a person who was removed or who left can be invited again later.
- Defining what happens to the household and its content when the owner is the only person and wants to leave.

## Confirmed decisions
- Only the household owner can invite people and manage their access.
- Only the owner can invite people and remove members. The owner can cancel an invitation that has not been accepted yet.
- There are two roles: owner and member. The person who created the household is the owner and everyone else is a member. Members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content.
- Success means a new person can join with one link and the household can change without losing recipes.
- Included: a household can have at most 6 people, owner included, and members and the owner see the same recipes, menu and shopping list. Not included for now: notifications, audit history, and roles beyond owner and member.
- The invitation is sent to an email address and contains a link. It expires after 7 days.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first transfer ownership to another member.
- A person can belong to only one household at a time. Invitations to an address that already belongs to another household are rejected with a clear message.

## Open questions
- Cuando una persona sale del hogar o es quitada, ¿qué pasa con los elementos que añadió al menú y a la lista de la compra: se quedan en el hogar igual que sus recetas, o desaparecen?
