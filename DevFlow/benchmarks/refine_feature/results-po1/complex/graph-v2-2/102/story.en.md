# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner, I want to invite people by email, cancel pending invitations and remove members, so that a new person can join with a single link and the household can change members without losing its recipes.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". In that epic the people who live together work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), who speak Spanish. The app has no way to add or remove anyone. This story lets the household grow beyond two people and lets its members change over time.

## Business rules
- Only the household owner can invite people and manage the access of other members.
- "Managing access" means inviting by email, cancelling invitations that have not been accepted yet, and removing members.
- There are only two roles: owner and member.
- An invitation is sent by email and expires after 7 days.
- A household can have up to 6 members, including the owner.
- A person can belong to only one household at a time.
- An invitation to an address that already belongs to another household is rejected with a clear message.
- Only the owner can remove members.
- A removed person loses access immediately. Their recipes stay in the household.
- A member who is not the owner can leave the household whenever they want. Their recipes stay in the household.
- The owner cannot leave while other members remain. They must first transfer ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the household owner and the household has fewer than 6 members, when I invite an email address that does not belong to any household, then an invitation is sent to that address and it expires 7 days later.
- Given a person has received a valid invitation, when they open the invitation link and accept, then they join the household as a member with a single link.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then it can no longer be used to join the household.
- Given I am the owner and the household has other members, when I remove a member, then that person loses access immediately and their recipes remain in the household.
- Given I am a member who is not the owner, when I leave the household, then I lose access and my recipes remain in the household.
- Given I am the owner and the household has other members, when I transfer ownership to another member, then I can then leave the household.

### Errors
- Given I am the owner, when I invite an address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am a member who is not the owner, when I try to invite someone, cancel an invitation or remove a member, then the action is not allowed.
- Given I am the owner and other members remain, when I try to leave the household without transferring ownership, then I cannot leave.

### Edge cases
- Given an invitation was sent 7 days ago, when the 7 days have passed, then the invitation has expired.
- Given a member has been removed or has left, when the household recipes are viewed, then the recipes that person created are still there.
- Given the household has only the owner and no other members, when the owner wants to leave, then the rule that requires transferring ownership first does not apply, because no other members remain.

## Out of scope
- Different permissions for each member. For now only owner and member exist.
- Notifications.
- Audit history.
- Roles other than owner and member.
- Who starts an ownership transfer, whether the new owner must accept it, and what role the former owner has afterwards.
- Whether pending invitations count toward the 6-member maximum, and what happens when the owner invites or someone accepts while the household is already full.
- Whether an invited person without an account can create one and join the household in the same flow from the link, or must already have an account.
- What a person sees when opening an expired, cancelled or already used invitation link, and whether the owner can send a new invitation to the same email.

## Confirmed decisions
- Only the household owner can invite and manage the access of the other members.
- "Managing access" means inviting by email (the invitation expires after 7 days), cancelling invitations that have not been accepted, and removing members. Different permissions for each member are out of scope for now: only owner and member exist.
- The benefit sought is that a new person can join with a single link and the household can change members without losing recipes.
- The household can grow from two people to more, with a maximum of 6 members including the owner, and removing a person is in scope. The person who leaves loses access immediately, but their recipes stay in the household. The owner cannot leave while other members remain and must first transfer ownership to another member. A person can belong to only one household at a time, and invitations to addresses that already belong to another household are rejected with a clear message. Notifications, audit history and roles other than owner and member are out of scope.
- The owner must transfer ownership to another member before leaving the household. Out of scope for now: who starts the transfer, whether the new owner must accept it, and what role the former owner has afterwards.
- A member who is not the owner can leave the household whenever they want, and their recipes stay in the household. Only the owner can remove members.
