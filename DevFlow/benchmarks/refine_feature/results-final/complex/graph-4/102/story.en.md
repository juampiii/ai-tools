# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people to the household and manage their access, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". In the epic, two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Today the household has exactly two people, and the app has no way to add or remove anyone.

The story is successful when a new person can join with a single link and the household can change its members without losing any recipes.

## Business rules
- The person who creates the household is its owner. Everyone else is a member.
- Only the owner can invite people, remove members and cancel invitations that have not been accepted yet.
- Invitations are sent to an email address with a link that expires after 7 days.
- A person can belong to only one household at a time.
- An invitation for an address that already belongs to another household is rejected with a clear message.
- A household can have at most 6 people, including the owner.
- The owner and members have the same access. They see the same recipes, menu and shopping list, and the owner has no extra powers over the content.
- Managing access covers removing people and changing their access.
- A member can leave the household at any time. The recipes they created stay in the household.
- The owner cannot leave while other members remain. The owner must first transfer ownership to another member.
- A removed or departed person loses access immediately.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I send an invitation to an email address that does not belong to any household, then an invitation with a link that expires after 7 days is sent to that address.
- Given a person received a valid invitation, when they open the link and accept it, then they join the household as a member with a single link.
- Given a person is a member, when they open the recipes, the menu and the shopping list, then they see the same content as the owner.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner, when I remove a member, then that person loses access to the household immediately.
- Given I am a member, when I leave the household, then I lose access immediately and the recipes I created stay in the household.
- Given I am the owner and other members remain, when I transfer ownership to another member, then that member becomes the owner.
- Given the household changes its members, when people are removed or leave, then no recipes are lost.

### Errors
- Given I am the owner, when I invite an address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am the owner and other members remain, when I try to leave the household without transferring ownership, then I cannot leave and I must first hand ownership to another member.
- Given I am a member and not the owner, when I try to invite people, remove members or cancel invitations, then I cannot, because only the owner can.

### Edge cases
- Given an invitation was sent more than 7 days ago, when the link is opened, then the invitation can no longer be used to join.
- Given the household has 6 people including the owner, then it never has more than 6 people.
- Given I am the owner and I have transferred ownership to another member, when I leave, then I leave the household and the recipes I created stay in the household.

## Out of scope
- Defining the benefit sought by household people from inviting others and managing their access.
- What a person can do after leaving or being removed (no household, creating a new one, or accepting another invitation).
- Whether pending invitations (sent and not yet accepted or expired) count toward the maximum of 6 people.
- Re-inviting an address whose invitation expired or was cancelled, or a person who was removed earlier, and what happens when a second invitation is sent to an address that already has a pending one.
- How the current two-person household moves to this model (whether the existing partner becomes a member automatically, without an invitation, and who is listed as owner).
- What happens to the menu and shopping list items added by a person who leaves or is removed (whether they stay or are deleted).
- The message shown when an invitation cannot be accepted because the link expired, the invitation was cancelled or the household already has 6 people, and whether each case needs a different message.
- What happens when the invitation link is opened or accepted by a person with a different email address than the invited one, and when the household reaches 6 people between sending and accepting the invitation.

## Confirmed decisions
- The person who creates the household is its owner. Everyone else is a member. Only the owner can invite people and remove members.
- Invitations are sent to an email address with a link that expires after 7 days.
- A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message.
- Roles beyond owner and member, notifications and audit history are out of scope for now.
- Owner and members have the same access. They see the same recipes, menu and shopping list, and the owner has no extra powers over the content.
- Managing access covers removing people and changing their access. Only the owner can invite people, remove members and cancel invitations that have not been accepted yet.
- A member can leave the household at any time, and the recipes they created stay in the household.
- The owner cannot leave while other members remain and must first transfer ownership to another member.
- A removed or departed person loses access immediately.
- The story is successful when a new person can join with a single link and the household can change its members without losing any recipes.
- A household can have at most 6 people, including the owner.

## Open questions
- The existing two-person household was left out of scope, but the story depends on it. Only the owner can invite and remove people, and today's household has no defined owner. Who is the owner of the current household, and does the partner become a member automatically? Without this, nobody can use the feature on day one.
- The decisions don't say what a person who left or was removed can do afterwards: have no household, create a new one, or accept another invitation. This was left out of scope. It affects whether the person can still use the app. Can we confirm it doesn't leave them stuck?
