# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner, I want to invite people to the household and manage their access, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". The people who live together should work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone.

## Business rules
- The person who created the household is its owner. Everyone else is a member. There are only these two roles.
- The owner and the members have the same permissions over the content. They see the same recipes, menu and shopping list, and the owner has no extra powers over the content.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time. An invitation to an address that already belongs to another household is rejected with a clear message.
- A member can leave the household at any time. The recipes they created stay in the household.
- The owner cannot leave while the household has other members. They must first hand over ownership to another member.
- A removed or departed person loses access to everything immediately.

## Acceptance criteria
### Happy path
- Given I am the owner, when I invite an email address, then an invitation with a link is sent to that address.
- Given a person has a valid invitation link, when they accept it, then they join the household as a member and see the same recipes, menu and shopping list as the owner.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then it can no longer be used.
- Given I am the owner, when I remove a member, then that person loses access to everything immediately and the recipes they created stay in the household.
- Given I am a member, when I leave the household, then I lose access to everything immediately and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I hand over ownership to another member and then leave, then I leave the household and the other member is the owner.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without handing over ownership, then I see a message saying that I cannot leave while there are other members and that I must first hand over ownership to another member.
- Given I am a member, when I try to invite someone or remove a member, then I cannot do it, because only the owner can.

### Edge cases
- Given an invitation was sent more than 7 days ago and not accepted, when someone opens its link, then it cannot be used to join the household.
- Given an invitation was cancelled, when someone opens its link, then it cannot be used to join the household.
- Given the household already has 6 people, when the owner tries to add another person, then the household does not exceed 6 people.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- Whether pending (not yet accepted) invitations count toward the maximum of 6 people.
- What happens when a person who was removed or left is invited again, and whether they recover anything they had before.
- What happens when two people try to take the last free place in the household at the same time.
- What happens to what a person added to the menu and the shopping list when they leave or are removed.
- Which message is shown when someone opens an expired, cancelled or already used invitation link, or when the household already has 6 people, and whether each case has a different message.
- Whether a person who signs in with an email different from the invited one can accept the invitation.
- What happens when the owner is the only person in the household and wants to leave.
- What happens when the owner invites an email that is already a member of the household or already has a pending invitation (reject, resend or renew).

## Confirmed decisions
- The person who created the household is its owner; everyone else is a member. Only the owner can invite people and remove members.
- Managing access means only the owner can invite people and remove members. The owner can cancel an invitation that has not been accepted yet. A member can leave the household at any time, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand over ownership to another member. A removed or departed person loses access to everything immediately.
- There are only two roles: owner (the creator) and member. Members and the owner have the same permissions over the content: they see the same recipes, menu and shopping list, and the owner has no extra powers over the content.
- Success is: a new person can join with one link and the household can change without losing recipes.
- A household can have at most 6 people, owner included. Access covers the shared content (recipes, menu and shopping list).
- Notifications, audit history, and roles beyond owner and member are out of scope for now.
- An invitation is sent to an email address and contains a link; it expires after 7 days.
- A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message.
- The owner sees a message saying that they cannot leave while there are other members and that they must first hand over ownership to another member.
