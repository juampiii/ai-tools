# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner, I want to invite people to my household and remove members, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". In that epic, the people who live together keep recipes, plan the menu and get a shopping list from it. Today the app has no way to add or remove anyone from the household. This story adds invitations and access management for household members.

## Business rules
- The household has one owner and any number of members. No other roles exist.
- Only the owner can invite people and remove members.
- A household can have at most 6 people, counting the owner.
- Invitations are sent by email and contain a link that expires after 7 days.
- An email address that already belongs to another household is not accepted.
- The owner can cancel an invitation that has not been accepted.
- Owner and members see the same recipes, the same menu and the same shopping list. The owner has no extra powers over that content.
- When a member is removed, they lose access to the household immediately. The recipes they created stay in the household.
- A member can leave the household whenever they want.
- The owner cannot leave while other members remain. They must first transfer ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address that does not belong to another household, then an invitation with a link that expires in 7 days is sent to that address.
- Given a person received a valid invitation, when they accept it, then they become a member and see the same recipes, menu and shopping list as the owner.
- Given I am the owner and an invitation has not been accepted, when I cancel it, then it is cancelled.
- Given I am the owner and the household has a member, when I remove that member, then they lose access to the household immediately and the recipes they created stay in the household.
- Given I am a member, when I choose to leave the household, then I leave it.
- Given I am the owner and the household has other members, when I transfer ownership to another member, then that member becomes the owner and I become a member.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then that address is not accepted.
- Given I am a member and not the owner, when I try to invite someone or remove a member, then I am not allowed to.
- Given I am the owner and the household has other members, when I try to leave without first transferring ownership, then I cannot leave.

### Edge cases
- Given the household has 6 people including the owner, when someone would join, then the household never exceeds 6 people.
- Given a member created recipes, when they are removed or leave, then those recipes stay in the household.
- Given I am the owner, when I look at the recipes, menu and shopping list, then I have no more powers over that content than any member.

## Out of scope
- The benefit sought by the person who invites someone to the household.
- What happens when a person opens an invitation link that has expired (more than 7 days) or has already been used.
- Roles beyond owner and member.
- Whether members can edit recipes, the menu and the shopping list.
- The situation of a person after being removed (whether they have no household or one of their own).
- Whether pending invitations count toward the limit of 6 people.
- Resending a pending invitation.

## Confirmed decisions
- The household owner is the one who can invite people and remove members.
- Only the owner can invite and remove members. There are no other access levels. Roles beyond owner and member are out of scope for now.
- Members see the same recipes, menu and shopping list as the owner.
- A household can have at most 6 people, including the owner. People are invited by email with a link that expires after 7 days. An address that already belongs to another household is not accepted.
- Members and the owner see the same recipes, the same menu and the same shopping list, and the owner has no more powers over that content. Whether members can edit it is out of scope for now.
- When the owner removes a member, that person loses access to the household immediately. The recipes they created stay in the household. Their situation afterwards (no household or one of their own) is out of scope for now.
- The maximum is 6 people, counting the owner. Whether pending invitations count toward that limit is out of scope for now. The owner can cancel an invitation that has not been accepted. Resending a pending invitation is out of scope for now.
- A member can leave the household whenever they want. The owner cannot leave while there are other members. They must first transfer ownership to another member.
