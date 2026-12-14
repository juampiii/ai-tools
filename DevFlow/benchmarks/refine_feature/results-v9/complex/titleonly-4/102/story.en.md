# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As a household owner, I want to invite people to the household with a link and revoke their access, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem
A household needs a way to add new people and to change its membership over time. The person who created the household is its owner, and everyone else is a member. Invitations are sent to an email address and contain a link. Access is managed only by revoking it. Members can also leave on their own. Recipes created by people who leave or are removed must stay in the household.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A member can leave the household whenever they want.
- The recipes created by a member who leaves or is removed stay in the household.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- Managing access means revoking access only. The owner removes members.
- A removed or departed person loses access to everything immediately.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time.
- Invitations to an email address that already belongs to another household are rejected with a clear message.
- The owner cannot leave while the household has other members. Before leaving, the owner must transfer ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I invite an email address, then an invitation with a link is sent to that address and expires after 7 days.
- Given an invitation has not been accepted yet, when I (the owner) cancel it, then the invitation is cancelled.
- Given I am the owner and the household has members, when I remove a member, then that person immediately loses access to everything in the household.
- Given I am a member of the household, when I leave the household, then I immediately lose access to everything and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I transfer ownership to another member, then I can leave the household afterwards.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership, then I am not allowed to leave.
- Given I am a member and not the owner, when I try to invite people or remove members, then I am not allowed to do it.

### Edge cases
- Given a household already has 6 people, owner included, then it cannot have more than 6 people.
- Given a person already belongs to a household, then they cannot belong to a second household at the same time.

## Out of scope
- What the invited person sees when the link has expired, was cancelled or was already used, or when their account email does not match the invitation email.
- What the owner sees when the invitation cannot be sent or when the email address entered is not valid.
- What happens when the owner invites someone who is already a member, or invites again a person who was removed earlier or who left on their own.
- Whether the owner can have more than one pending invitation to the same email address at the same time, and whether the link can be used only once or several times until it expires.
- Notifications.
- Audit history.
- Roles beyond owner and member.

## Open questions
- What does the invited person do, step by step, to join the household with the link? Do they need to already have an account, or can they create one when accepting the invitation? What do they see when they enter the household?

## Confirmed decisions
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- Revoking access only: the owner removes members. A removed or departed person loses access to everything immediately.
- Success is: a new person can join with one link and the household can change without losing recipes.
- In scope: a member can leave the household whenever they want, and the recipes they created stay in the household.
- Out of scope for now: notifications, audit history, roles beyond owner and member.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time.
- The owner cannot leave while the household has other members. Before leaving, the owner must transfer ownership to another member.
- Invitations to an email address that already belongs to another household are rejected with a clear message.
