# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner, I want to invite people to the household and manage their access, so that the people who live together work on the same recipes, the same menu and the same shopping list.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". In that epic, people who live together keep recipes, plan the week's menu and get a shopping list from it. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. This story lets the owner invite people by email, cancel pending invitations and remove members. It also lets members leave the household, and the owner transfer ownership before leaving.

## Business rules
- Only the owner can invite people to the household, remove members and cancel invitations that have not been accepted yet. Other members cannot do any of these things.
- The owner has no extra powers over content. The owner sees the same recipes, menu and shopping list as every other member.
- A household can have up to 6 people, including the owner.
- Invitations are sent to an email address and include a link.
- Invitations expire after 7 days.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- The owner cannot leave while other members remain. The owner must first transfer ownership to another member.
- A person who leaves or is removed loses access immediately.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address, then an invitation with a link is sent to that address.
- Given I am the owner and an invitation has not been accepted, when I cancel it, then the invitation is cancelled.
- Given I am the owner and the household has other members, when I remove a member, then that member loses access to the household immediately.
- Given I am a member who is not the owner, when I choose to leave the household, then I leave and lose access immediately.
- Given a member who created recipes leaves or is removed, when they are no longer in the household, then their recipes remain in the household.
- Given I am the owner and other members remain, when I transfer ownership to another member, then I can leave the household.

### Errors
- Given I am a member who is not the owner, when I try to invite someone, remove a member or cancel an invitation, then the action is not allowed.
- Given I am the owner and other members remain, when I try to leave without transferring ownership first, then I cannot leave and must transfer ownership to another member first.

### Edge cases
- Given an invitation was sent 7 days ago and has not been accepted, when the 7 days have passed, then the invitation has expired.
- Given the owner has not removed or cancelled anything, when a member sees the recipes, menu and shopping list, then they see the same content as the owner.

## Out of scope
- What happens when the owner enters an invalid or malformed email address while inviting.
- What happens when the owner invites an email address that already belongs to a member of the household.
- How the invited person accepts or rejects an invitation.
- What happens when the invited person rejects an invitation, or tries to accept one that is cancelled or expired.
- How much pending invitations count toward the 6-person limit, and what happens when the household is already full.
- Whether the new owner must accept the transfer of ownership, and what happens to the previous owner's powers.
- What happens to the menu and shopping list items contributed by someone who leaves or is removed.
- Limiting what each member can do.

## Confirmed decisions
- The benefit is that the people who live together work on the same recipes, the same menu and the same shopping list.
- Only the owner can invite people to the household and remove members. Other members cannot.
- The owner can also cancel invitations that have not been accepted yet. The owner has no extra powers over content and sees the same recipes, menu and shopping list as the rest.
- The household can have up to 6 people, including the owner.
- Leaving and removing members are in scope. A member can leave whenever they want, and their recipes stay in the household.
- The owner cannot leave while other members remain, so they must first transfer ownership to another member.
- A person who leaves or is removed loses access immediately.
- Invitations are sent to an email address and include a link.
- Invitations expire after 7 days.
