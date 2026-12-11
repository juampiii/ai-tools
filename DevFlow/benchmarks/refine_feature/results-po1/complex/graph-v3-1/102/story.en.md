# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the owner of a household, I want to invite people by email, cancel pending invitations and remove members, so that more people who live together can share the same recipes, menu and shopping list.

## Context and problem
The epic #33, "Shared household meal planning and shopping", aims for the people who live together to work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone.

This story lets the household change its members, up to 6 people including the owner. It will be considered successful if:
- A new person can join the household with a single invitation link.
- The household can change members without losing any recipe.

## Business rules
- Only the owner (the person who created the household) can invite people, cancel pending invitations and remove members.
- There are two kinds of person in the household: owner and member.
- "Managing access" means inviting people, cancelling pending invitations and removing members.
- Invitations are sent by email and contain a link. The link expires after 7 days.
- Invitations that have not been accepted can be cancelled.
- A household has a maximum of 6 people, including the owner.
- Each person belongs to only one household.
- An invitation to an email address that already belongs to another household is rejected with a clear message.
- An invitation to an email address that is already a member of the owner's household, or is the owner's own, is rejected with a clear message saying that the person is already part of the household.
- A member can leave the household whenever they want.
- If the household has other members, the owner must transfer ownership before leaving.
- When a person leaves or is removed, they lose access to the recipes, menu and shopping list immediately.
- Everything that person created stays in the household, and they take no copy.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address that belongs to no household, then an invitation with a link is sent to that email address.
- Given a person has a valid invitation link (not expired, not cancelled and not used) and does not belong to any household, when they open it and join, then they become a member and can work on the household's recipes, menu and shopping list.
- Given I am the owner and an invitation has not been accepted, when I cancel it, then it is cancelled.
- Given I am the owner, when I remove a member, then that person loses access to the recipes, menu and shopping list immediately, and everything they created stays in the household.
- Given I am a member, when I leave the household, then I lose access immediately, everything I created stays in the household, and I take no copy.
- Given I am the owner and the household has other members, when I transfer ownership and then leave, then I leave the household.
- Given the household changes members, when a member is added, removed or leaves, then no recipe is lost.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am the owner, when I invite an email address that is already a member of my household, or is my own, then the invitation is rejected with a clear message saying that the person is already part of the household.
- Given I am a member and not the owner, when I try to invite people, cancel invitations or remove members, then I cannot do it, because only the owner can.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership first, then I cannot leave.
- Given the household already has 6 people, when I try to invite another person, then the household cannot exceed 6 people.

### Edge cases
- Given an invitation was sent more than 7 days ago, when the person opens the link, then they cannot join with it.
- Given an invitation was cancelled or has already been used, when the person opens the link, then they cannot join with it.
- Given a person already belongs to another household, when they try to join through an invitation, then the invitation is rejected with a clear message.
- Given a person was removed or left, when they try to access the household's recipes, menu or shopping list, then they have no access.

## Out of scope
- What an invited person can do with the recipes, weekly menu and shopping list once inside the household (view only or also modify).
- How the owner chooses the person who receives ownership in a transfer, and whether that person must accept before it takes effect.
- What happens to the household and its recipes, menu and shopping list if the owner wants to leave with no other members, or wants to delete the household.
- Whether pending invitations (sent and not yet accepted or expired) count toward the limit of 6 people.
- Whether a person who opens the invitation link with a different email from the invited one can join or is rejected.
- Whether the same email can be invited twice while an invitation is pending, and whether the owner can resend an invitation, for example when it has expired.
- The message shown when the household already has 6 people.
- What a person sees when opening an expired, cancelled or already used link.
- Notifications.
- Audit history.
- Roles other than owner and member, including changing what each person can do.

## Confirmed decisions
- Only the owner (the person who created the household) can invite people and remove members. For now there are only two kinds of person: owner and member.
- "Managing access" means inviting people, cancelling pending invitations and removing members. Changing what each person can do (additional roles) is out of scope. In addition, a member can leave the household whenever they want, and the owner must transfer ownership before being able to leave if there are other members.
- The benefit sought is that more people who live together can share the same recipes, menu and shopping list, with a maximum of 6 people including the owner.
- The business will know the story works if a new person can join the household with a single invitation link, and if the household can change members without losing any recipe.
- In scope: inviting by email with a link (expires after 7 days), cancelling unaccepted invitations, removing members, leaving the household, transferring ownership, the limit of 6 people, each person being in only one household, and rejecting invitations to addresses that already belong to another household. Out of scope: notifications, audit history and roles other than owner and member.
- When a person leaves or the owner removes them, the person loses access immediately, everything they created stays in the household, and they take no copy.
- If the email already belongs to another household, the invitation is rejected with a clear message. The message when the household already has 6 people is out of scope for now.
- If the invited email already belongs to another household, the invitation is rejected with a clear message. What the person sees when opening an expired, cancelled or already used link is out of scope for now.
- If the owner invites an email that is already a member of their own household, or is their own, the invitation is rejected with a clear message saying that the person is already part of the household.
