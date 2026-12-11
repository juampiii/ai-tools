# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the owner of a household (the person who created it), I want to invite people by email, remove them and hand over ownership, so that a new person can join with a single link and the household can change its members without losing recipes.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". In that epic, the people who live together work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. This story lets the household grow from two people to more, up to 6 including the owner. It also lets the household change who is in it: invite, leave, remove someone and transfer ownership.

## Business rules
- There are two roles: owner and member. There are no other roles for now.
- The owner is the person who created the household.
- Only the owner can invite people, remove people and annul invitations.
- Only the owner can transfer ownership, and the owner must do so before leaving a household that has other members.
- The household can have up to 6 people, including the owner.
- An invitation is sent by email and contains a link.
- The owner cannot share the link on their own.
- An invitation expires 7 days after it is sent.
- The owner can annul an invitation as long as it has not been accepted.
- A person cannot belong to more than one household at a time.
- All people in the household have the same access to recipes, menu and shopping list. There are no levels such as view-only or edit.
- A member can leave the household whenever they want.
- The owner cannot leave while there are other members.
- A person who leaves or is removed loses access immediately.
- The recipes, menus and lists of a person who leaves or is removed stay in the household.
- After ownership is transferred, the previous owner becomes a member with the same access to content as everyone else.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite someone by email, then that person receives an email containing an invitation link.
- Given a person has received an invitation link that has not expired or been annulled, when they open it and accept, then they join the household and have the same access to recipes, menu and shopping list as the other people.
- Given I am the owner and an invitation has not been accepted, when I annul it, then the invitation is annulled.
- Given I am a member, when I leave the household, then I lose access immediately and the household keeps the recipes, menus and lists I created.
- Given I am the owner and the household has other members, when I remove a member, then that person loses access immediately and the household keeps the recipes, menus and lists they created.
- Given I am the owner, when I transfer ownership, then I become a member with the same access to content as the others.
- Given the household has changed its members, when the people who remain use the app, then all the household's recipes are still there.

### Errors
- Given I am the owner and I invite an email address that already belongs to another household, when I send the invitation, then it is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership, then I cannot leave.

### Edge cases
- Given a member has created recipes, menus or lists, when that member leaves or is removed, then those items remain in the household and the member can no longer access them.

## Out of scope
- What the person sees when the link is expired, already used or annulled, when the household already has 6 people, or when they attempt an action that is not theirs (for example, a member trying to invite).
- Changing what each role can do within the household.
- Notifications.
- Audit history.
- Whether the person needs a prior account to accept an invitation.
- Who accepts the transfer of ownership.
- To whom ownership can be transferred.
- What happens to the household if nobody else is left.
- Whether an invitation link can be used once or several times.
- Whether pending invitations count toward the maximum of 6.
- Renewing an invitation.
- Two people using the same link when only one place is free.
- Inviting someone who is already in the household.
- Removing someone while they are editing.

## Confirmed decisions
- Only the person who created the household (the owner) can invite people and manage their access. The roles are owner and member, and there are no other roles for now.
- Only the owner can invite and remove people. Changing what each role can do within the household is out of scope for now, because the owner has no more power over content than anyone else.
- The benefit sought is that a new person can join with a single link and that the household can change its members without losing recipes.
- The story is accepted when a new person joins with a link and the household changes its members without losing recipes. Notifications and audit history are out of scope for now.
- In scope: the household can grow from two people to more, up to a maximum of 6 including the owner, and can change who is in it: invite, leave, remove someone and transfer ownership.
- All people in the household have the same access to recipes, menu and shopping list. There are no levels such as view or edit, because the owner has no more power over content.
- Only the owner can invite and remove members. The invitation is sent by email and contains a link. A member can leave whenever they want. The owner cannot leave while there are other members and must transfer ownership first. Out of scope for now: whether the person needs a prior account and who accepts the transfer. The owner sharing the link on their own is not accepted.
- The link expires after 7 days. A person cannot belong to more than one household at a time. Out of scope for now: whether the link can be used once or several times, whether pending invitations count toward the maximum of 6, and whether they can be renewed.
- The owner can annul an invitation as long as it has not been accepted. The invitation expires after 7 days. Out of scope for now: renewing an invitation.
- If there are other members, the owner must transfer ownership before leaving. Out of scope for now: what happens to the household if nobody else is left, to whom ownership can be transferred, and whether that person must accept it.
- Recipes, menus and lists stay in the household, and the person loses access immediately. The previous owner becomes a member, with the same access to content as the others.
- Covered: the owner cannot leave without transferring ownership, and a removed person loses access immediately. If the invitation is for an address that already belongs to another household, it is rejected with a clear message. Out of scope for now: two people using the same link with only one place free, inviting someone who is already in the household, and removing someone while they are editing.
