# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As a household owner, I want to invite people to the household by email and manage who has access, so that the people who live together work on the same recipes, menu and shopping list, and the household can change without losing recipes.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". The household has exactly two people today, and the app has no way to add or remove anyone. The goal is that the people who live together work on the same recipes, menu and shopping list. The owner needs to invite people to the household. An invited person needs to join with a single link and immediately get the same access as the rest of the household.

## Business rules
- Only the owner can invite people to the household, cancel pending invitations and remove members.
- An invitation is sent by email with a link that expires after 7 days.
- The owner can cancel invitations that have not been accepted yet.
- A household has at most 6 people, including the owner.
- A person can belong to only one household at a time.
- All household members see the same recipes, menu and shopping list. The owner has no more power over the content than other members.
- A member who is removed or who leaves the household loses access immediately.
- Recipes created by a member who leaves stay in the household.
- A member can leave the household.
- If the owner wants to leave and there are other members, the owner must first transfer ownership to any other member of the household. There are no further conditions on the transfer.
- An invitation to an email address that already belongs to another household is rejected.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I invite a person by email, then that person receives an email with a link that is valid for 7 days.
- Given a person has received a valid invitation and does not belong to another household, when they open the link, then they join the household with a single link and immediately access the same recipes, menu and shopping list as the rest of the household.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner, when I remove a member, then that member immediately loses access to the household's recipes, menu and shopping list.
- Given I am a member of a household, when I leave it, then I immediately lose access to the household's recipes, menu and shopping list.
- Given I am the owner and there are other members, when I transfer ownership to another member and then leave, then I leave the household and the member I chose is the owner.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected and I see a message saying so.
- Given I am the owner and there are other members in the household, when I try to leave without transferring ownership first, then I cannot leave until I transfer ownership.
- Given an invited person already belongs to another household, when they try to accept the invitation, then they cannot join, because a person can belong to only one household at a time.

### Edge cases
- Given a member who created recipes leaves or is removed, when the household is viewed afterwards, then the recipes that member created are still in the household.
- Given people join and leave the household over time, when the household changes, then no recipes are lost.
- Given a household has the owner and up to 5 other members, when it reaches 6 people, then that is the maximum allowed size.

## Out of scope
- Changing what each person can do within the household.
- Different access levels for members (for example view only or edit).
- Roles other than owner and member.
- Notifications.
- Audit history.
- The message shown when the household is already full.
- The exact text of the message shown when the owner tries to leave without transferring ownership.
- What happens when the invited person opens the link with an account whose email differs from the invited one.
- Whether pending invitations (sent and neither accepted nor expired) count toward the maximum of 6 people.
- Whether the same email can be invited twice while the first invitation is pending, and whether the owner can resend an invitation (including whether the previous link stops working and the 7-day period restarts).
- What the invited person sees when they open a link that has expired, has been cancelled, or when the household is already full.
- What happens to the household and its recipes, menu and shopping list when the owner is the only person in the household and wants to leave.

## Confirmed decisions
- Only the owner can invite people to the household and remove members.
- The owner can invite (the invitation arrives by email with a link that expires after 7 days), cancel invitations that have not been accepted yet, and remove members. Changing what each person can do is out of scope for now.
- All household members see the same recipes, menu and shopping list, and the owner has no more power over the content. Different access levels are out of scope for now.
- It must be possible to verify that a new person joins with a single link and that the household can change (people join or leave) without losing recipes. In addition, a person who is removed or who leaves the household loses access immediately.
- Included: a household of up to 6 people (owner included), invitations by email with a link, cancelling pending invitations, removing members, leaving the household (the owner must first transfer ownership if there are more members), and rejecting invitations to addresses that already belong to another household. A person can belong to only one household at a time. Out of scope for now: notifications, audit history, and roles other than owner and member.
- Owner benefit: can invite people to the household (maximum 6, including the owner) with a link sent by email, and the household can change without losing recipes, because the recipes created by a member who leaves stay in the household. Invitee benefit: joins with a single link (valid for 7 days) and immediately accesses the same recipes, menu and shopping list as the rest of the household.
- When the owner transfers ownership before leaving, they can transfer it to any other member of the household. No further conditions are defined.
- If the address already belongs to another household, the invitation is rejected and the owner sees a message saying so. The message for a full household is out of scope for now.
- The owner cannot leave while there are other members and must first transfer ownership. The exact text of the message is out of scope for now.
- If the person already belongs to another household, they cannot join, because a person can belong to only one household at a time. What happens if the email differs from the invited one is out of scope for now.
