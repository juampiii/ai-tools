# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As a household owner, I want to invite people to my household and remove them or cancel their invitations, so that everyone who lives together works on the same recipes, menu and shopping list, and the household can change without losing recipes.

## Context and problem
Epic #33, "Shared household meal planning and shopping", aims for the people who live together to work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), who speak Spanish. The app has no way to add or remove anyone. A new person should be able to join with a single link, and the household should be able to change without losing recipes.

## Business rules
- Only the household owner can invite people and remove members.
- The owner can cancel an invitation that has not been accepted yet.
- An invitation is sent to an email address and contains a link.
- An invitation expires after 7 days.
- A person who accepts an invitation becomes a member of the household.
- Owner and members see the same recipes, the same menu and the same shopping list. The owner has no extra powers over the content.
- A household can have at most 6 people, owner included. The owner cannot invite when the household already has 6 people.
- A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message.
- A member can leave the household whenever they want. Their recipes stay in the household.
- A person who is removed or who leaves the household loses access to everything immediately.
- The owner cannot leave while there are other members. They must first transfer ownership to another member.
- After transferring ownership, the previous owner remains a member of the household.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address, then an invitation with a link is sent to that address.
- Given a person has received a valid invitation and does not belong to any household, when they open the link and accept, then they become a member of the household with a single link.
- Given owner and members are in the same household, when any of them views recipes, the menu or the shopping list, then all of them see the same recipes, the same menu and the same shopping list.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner, when I remove a member, then that person immediately loses access to everything in the household.
- Given I am a member, when I leave the household, then I immediately lose access to everything and the recipes I created stay in the household.
- Given I am the owner and there are other members, when I transfer ownership to another member, then that member becomes the owner and I remain a member.

### Errors
- Given the household already has 6 people, when the owner tries to invite someone, then the invitation is not allowed.
- Given an invitation is addressed to an email that already belongs to another household, when it is used, then it is rejected with a clear message.
- Given I am the owner and there are other members, when I try to leave without transferring ownership first, then I am not allowed to leave.
- Given I am a member, when I try to invite or remove people or cancel an invitation, then I am not allowed to, because only the owner can.

### Edge cases
- Given an invitation was sent more than 7 days ago and not accepted, when the link is used, then the invitation is expired and cannot be accepted.
- Given I am the previous owner who transferred ownership, when the transfer completes, then I stay in the household as a member and keep access.
- Given a member leaves or is removed, when the household content is viewed, then the recipes that person created are still in the household.

## Out of scope
- Whether pending (not yet accepted) invitations count toward the maximum of 6 people.
- What happens to the household and its recipes, menu and list when the owner is the only person and wants to leave.
- Which of the two current people becomes owner and which becomes member when the owner and member model is introduced.
- What a person sees when opening an invitation link that is cancelled, expired or already used, or that belongs to a household that already has 6 people.
- Whether a person who does not use the email the invitation was sent to can still accept it.
- Whether inviting an email that already belongs to a member of the household is blocked or allowed.
- Notifications.
- Audit history.
- Roles other than owner and member.

## Confirmed decisions
- The household owner invites other people, and whoever accepts becomes a member of the household.
- Only the owner can invite and remove members, and can cancel an invitation that has not been accepted yet.
- Owner and members see the same recipes, the same menu and the same shopping list. The owner has no extra powers over the content.
- Success: a new person can join with a single link, and the household can change without losing recipes.
- A removed person, or one who leaves the household, loses access to everything immediately.
- A household can have at most 6 people, owner included.
- A member can leave the household whenever they want, and their recipes stay in the household.
- The owner cannot leave while there are other members, and must first transfer ownership to another member.
- Not included for now: notifications, audit history, and roles other than owner and member.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- A person can belong to only one household at a time.
- Invitations for an address that already belongs to another household are rejected with a clear message.
- After transferring ownership, the previous owner remains a member of the household.
- The owner cannot invite if the household already has 6 people, and cannot leave while there are other members without first transferring ownership to another member.
