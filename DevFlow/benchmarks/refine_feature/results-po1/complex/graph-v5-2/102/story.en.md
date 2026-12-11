# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner, I want to invite people by email, cancel pending invitations and remove members, so that everyone in the household works on the same recipes, menu and shopping list, and the household can change members without losing recipes.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. The goal is for all people in the household to work on the same recipes, menu and shopping list. The household must also be able to change its members without losing recipes. The benefit is not limited to people who live together, because that is not a requirement.

"Managing access" means inviting, cancelling invitations that have not been accepted, and removing members. Members can also leave the household themselves.

## Business rules
- Only two roles exist: owner and member.
- Only the owner can invite people and remove members. Members cannot.
- Invitations are sent by email and contain a link. A single invitation link is enough to join.
- An invitation link expires after 7 days.
- Any email address can be invited, unless it already belongs to another household.
- A household can have at most 6 people, including the owner. The previous limit of two people no longer applies.
- All members see and do the same with the recipes, the menu and the shopping list. The owner has no extra powers over the content.
- The owner cannot leave the household while it has other members. The owner must first hand over ownership to another member.
- When a member leaves or is removed, they lose access immediately. The recipes they created stay in the household.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address that does not belong to another household, then an invitation with a single link that expires in 7 days is sent to that address.
- Given a person received an invitation link that has not expired, when they accept it and do not belong to another household, then they join the household and can see its shared recipes, menu and shopping list.
- Given I am the owner and there is an invitation that has not been accepted, when I cancel it, then the invitation is cancelled.
- Given I am the owner and the household has other members, when I remove a member, then that person loses access to the household immediately and the recipes they created remain in the household.
- Given I am a member, when I leave the household, then I lose access immediately and the recipes I created remain in the household.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given a person opens an invitation link and already belongs to another household, when they try to accept it, then it is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave, then I am prevented from leaving until I hand over ownership to another member.
- Given I am a member and not the owner, when I try to invite someone or remove a member, then I cannot do it.

### Edge cases
- Given an invitation link was created, when 7 days have passed, then the link has expired.
- Given a member created recipes and then leaves or is removed, when the other members open the recipes, then those recipes are still in the household.
- Given I am the owner, when I work with recipes, the menu or the shopping list, then I have the same access to the content as any other member.

## Out of scope
- Changing access levels or permissions.
- Notifications.
- History.
- How ownership is assigned or handed over.
- What the invited person must do to join: whether they need to create an account or already have one, and whether they must use the same email the invitation was sent to.
- Whether the owner can resend an invitation that has expired or that they cancelled to the same email.
- Whether pending invitations count toward the limit of 6 people, or only members who have already joined.
- What the user sees when an invitation link is expired, cancelled or already used, when the household already has 6 people, or when the email is already a member or already has a pending invitation.

## Confirmed decisions
- Only the owner can invite people and remove members. Members cannot.
- Managing access means inviting, cancelling invitations that have not been accepted, and removing members. Changing permissions is out of scope. Only the owner and member roles exist, and all members see and do the same with recipes, menu and shopping list. The owner has no extra powers over the content.
- The benefit is that all people in the household work on the same recipes, menu and shopping list, and that the household can change members without losing recipes. It is not limited to people who live together.
- It will be checked that a new person can join with a single invitation link (which expires after 7 days) and see the household's shared content. It will also be checked that a member who leaves or is removed loses access immediately and their recipes stay in the household.
- In scope: inviting by email with a link, accepting the invitation, cancelling pending invitations, removing members and leaving the household. Out of scope: changing access levels, notifications and history. Any email address can be invited unless it already belongs to another household, in which case it is rejected with a clear message. The limit is 6 people, including the owner, not two.
- If the person already belongs to another household when accepting, it is rejected with a clear message, the same as when inviting.
- The owner cannot leave the household while there are other members. They must first hand over ownership to another member. How ownership is assigned or handed over is out of scope for now.
- If the email belongs to another household, the invitation is rejected with a clear message. The other cases (expired, cancelled, already used, household with 6 people, email already a member or with a pending invitation) are out of scope for now.
