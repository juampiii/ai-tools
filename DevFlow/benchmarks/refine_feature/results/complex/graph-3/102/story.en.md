# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the owner of a household, I want to invite people to the household and manage their access, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. The goal of the epic is that the people who live together work on the same recipes, menu and list.

The feature succeeds if:
- A new person can join with a single link.
- The household can change without losing recipes.

## Business rules
- The person who created the household is its owner. Everyone else is a member. Invited people become members of the household.
- Only the owner can invite people, remove members and cancel pending invitations.
- An invitation is sent to an email address and contains a link.
- The invitation link expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time.
- An invitation to an email address that already belongs to a household, including the owner's own, is rejected with a clear message.
- The owner and all members work on the same recipes, the same menu and the same shopping list. The owner has no extra powers over the content.
- A member can leave the household whenever they want.
- A removed or departed person loses access to everything immediately.
- The recipes created by a person who is removed or leaves stay in the household.
- The owner cannot leave while the household has other members. They must first transfer ownership to another member.
- To transfer ownership, the current owner chooses another member of the household as the new owner. After the transfer, the former owner becomes a member and can leave the household.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address that does not belong to any household, then an invitation with a link is sent to that address.
- Given a person has received a valid invitation (not expired, not cancelled), when they use the link, then they join the household as a member.
- Given a person is a member, when they open the recipes, the menu and the shopping list, then they see the same ones as the owner and the other members.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner, when I remove a member, then that person immediately loses access to everything in the household.
- Given I am a member, when I leave the household, then I immediately lose access to everything, and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I choose another member as the new owner, then that member becomes the owner and I become a member.
- Given I am a former owner who is now a member, when I leave the household, then I leave and lose access immediately.

### Errors
- Given I am the owner, when I invite an email address that already belongs to a household (another one or my own), then the invitation is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership, then I cannot leave and must first transfer ownership to another member.
- Given I am a member, when I try to invite people, remove members or cancel invitations, then I cannot, because only the owner can.

### Edge cases
- Given an invitation was sent more than 7 days ago and not accepted, when the person uses the link, then the invitation is expired and cannot be used to join.
- Given the household has 6 people, owner included, then it cannot have more people than that.
- Given a member created recipes and is removed or leaves, then those recipes remain available to the household.

## Out of scope
- Notifications.
- Audit history.
- Roles other than owner and member.
- The message shown when someone opens an expired, cancelled or already used link, or when the household already has 6 people, and what the owner sees when inviting with a full household.
- Whether pending invitations count towards the maximum of 6 people.
- Whether each invitation link can be used only once and only by the person whose email it was sent to.
- What happens when the invited person declines the invitation.
- Whether a person who was removed or who left can be invited again.
- Whether the owner can delete the household, and what would happen to recipes, menu, list and member access.
- Who can see the list of household members and pending invitations (only the owner or also members).
- What the invited person must do after opening the link to join (for example, creating an account).
- What happens when the owner invites the same email address twice while an invitation is pending.

## Confirmed decisions
- The household owner is the only person who invites and manages access. Invited people become members of the household.
- All household members work on the same recipes, the same menu and the same shopping list.
- Only the owner can invite people and remove members.
- The owner can cancel an invitation that has not been accepted yet.
- Notifications, audit history and roles other than owner and member are out of scope for now.
- Success is that a new person can join with a single link and that the household can change without losing recipes.
- A household can have at most 6 people, owner included.
- An invitation is sent to an email address and contains a link. The link expires after 7 days.
- A person can belong to only one household at a time.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- Members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content.
- The owner cannot leave while the household has other members. They must first transfer ownership to another member.
- Invitations for an email address that already belongs to a household, including the owner's own, are rejected with a clear message.
- The person who created the household is its owner. Everyone else is a member.
- The current owner chooses another member of the household as the new owner. After the transfer, the former owner becomes a member and can leave the household.
