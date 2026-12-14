# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As a household owner, I want to invite people by email and remove members, so that a new person can join with a single link and the household can change without losing recipes.

## Context and problem
This work item is part of epic #33, "Shared household meal planning and shopping". In that epic, the people who live together work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), who speak Spanish. The app has no way to add or remove anyone.

## Business rules
- There are two roles: owner and member. The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- The owner and the members see the same recipes, the same menu and the same shopping list. The owner has no extra permissions over the content.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time.
- An invitation is sent to an email address and contains a link. The link expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A member can leave the household whenever they want.
- A person who is removed or who leaves loses access to the recipes, the menu and the shopping list immediately.
- The recipes created by a person who is removed or who leaves stay in the household.
- The owner cannot leave the household while there are other members. They must first transfer ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I send an invitation to an email address, then that address receives an email with a link that expires after 7 days.
- Given a person has received a valid invitation, when they open the link, then they join the household with that single link.
- Given a person has joined the household, when they open the recipes, the menu or the shopping list, then they see the same ones as the owner.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner, when I remove a member, then that person loses access to the recipes, the menu and the shopping list immediately, and the recipes they created stay in the household.
- Given I am a member, when I leave the household, then I lose access to the recipes, the menu and the shopping list immediately, and the recipes I created stay in the household.
- Given I am the owner and there are other members, when I transfer ownership to another member, then I can leave the household.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am the owner and there are other members in the household, when I try to leave without transferring ownership, then I cannot leave.

### Edge cases
- Given a member is editing the menu or the shopping list, when the owner removes them or they leave, then they lose access to everything immediately.
- Given a household already has 6 people, owner included, when a further person would join, then the household cannot exceed 6 people.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- Defining the main benefit sought from inviting people and managing their access.
- Defining how an invited person is identified when joining (whether they need an existing account or one is created when they open the link) and the language in which the invitation is shown.
- Defining what is shown to someone who opens an expired, already used or invalid link, or who tries to join a full household. Also what is shown to a member who tries to invite or remove someone without being the owner.
- Defining whether pending invitations count toward the maximum of 6 people.
- Defining whether the same email address can be invited twice while the first invitation is still pending, and what happens to the earlier invitation and its link.

## Confirmed decisions
- Only the owner can invite people and remove members. The person who created the household is its owner. The rest are members.
- There are two roles: owner and member. Both see the same recipes, the same menu and the same shopping list. The owner has no extra permissions over the content.
- Success means that a new person can join with a single link and that the household can change without losing recipes.
- This story covers only inviting and removing members, and only the owner can do both. A member can leave the household whenever they want, and the recipes they created stay in the household.
- A household can have at most 6 people, owner included.
- The invitation is sent to an email address and contains a link that expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A person who is removed or who leaves loses access to the recipes, the menu and the shopping list immediately. The recipes they created stay in the household.
- The owner cannot leave the household while there are other members. They must first transfer ownership to another member.
- Invitations to an address that already belongs to another household are rejected with a clear message. A person can belong to only one household at a time.
- A person who is removed or who leaves loses access to everything immediately, including while editing the menu or the shopping list.
