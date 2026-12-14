# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people to the household by email and manage who belongs to it, so that the people who live together work on the same recipes, the same menu and the same shopping list.

## Context and problem
- Parent epic #33, "Shared household meal planning and shopping": the people who live together should work on the same recipes, menu and shopping list.
- Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone.
- Success is: a new person can join with one link, and the household can change without losing recipes.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A person can belong to only one household at a time.
- An invitation for an address that already belongs to another household is rejected with a clear message.
- A household can have at most 6 people, owner included.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.
- A removed or departed person loses access to everything immediately.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I send an invitation to an email address that belongs to no household, then an invitation with a link is sent to that address.
- Given a person has a valid invitation link, when they open it and accept, then they join the household as a member and see the same recipes, menu and shopping list as the owner.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation can no longer be used.
- Given I am the owner, when I remove a member, then that person immediately loses access to everything in the household.
- Given I am a member, when I leave the household, then I immediately lose access to everything, and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I hand the ownership to another member, then I can leave the household.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am a member, when I try to invite someone or remove a member, then the action is not allowed.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I am not allowed to leave.
- Given an invitation was sent more than 7 days ago, when the person opens the link, then the invitation cannot be accepted.

### Edge cases
- Given a member who created recipes leaves or is removed, when the household's recipes are viewed, then those recipes are still there.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- Whether pending invitations (sent and not yet accepted or expired) count toward the limit of 6 people.
- What a person sees when opening an expired, cancelled or already used invitation link, or when the household already has 6 people, and what the owner sees when trying to invite with a full household.
- What happens when the same email address is invited twice, or when someone opens the link with an email address different from the invited one.
- What happens to the household and its recipes, menu and shopping list when the owner is the only person in the household and wants to leave.
- Whether, in the current two-person household, the existing partner becomes a member and the creator becomes the owner without a new invitation.

## Open questions
- When the owner removes a member, do the recipes that person created stay in the household?

## Confirmed decisions
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- A person can belong to only one household at a time.
- Invitations for an address that already belongs to another household are rejected with a clear message.
- Notifications, audit history and roles beyond owner and member are out of scope for now.
- The owner can cancel an invitation that was not accepted yet.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.
- A removed or departed person loses access to everything immediately.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- The benefit sought: the people who live together in the household work on the same recipes, the same menu and the same shopping list.
- Success is: a new person can join with one link and the household can change without losing recipes.
- A household can have at most 6 people, owner included.
