# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people by email and remove members, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem
Parent epic #33, "Shared household meal planning and shopping", aims for the people who live together to work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- The owner can cancel an invitation that was not accepted yet.
- An invitation is sent to an email address and contains a link. The invitation expires after 7 days.
- Everyone in the household, owner and members alike, works on the same recipes, the same menu and the same shopping list. The owner has no extra powers over the content.
- A household can have at most 6 people, counting the owner.
- A person can belong to only one household at a time.
- Invitations to an address that already belongs to another household are rejected with a clear message.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner of a household with fewer than 6 people, when I invite an email address that does not belong to any household, then an invitation with a link is sent to that address.
- Given a person received a valid invitation, when they open the link and accept it, then they join the household as a member.
- Given a person is a member of the household, when they open the recipes, the menu and the shopping list, then they see the same ones as the owner.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner, when I remove a member, then that person immediately loses access to everything in the household.
- Given I am a member, when I leave the household, then I immediately lose access to everything, and the recipes I created stay in the household.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am a member and not the owner, when I try to invite someone or remove a member, then the action is not allowed.
- Given I am the owner and the household has other members, when I try to leave, then I cannot leave until I hand the ownership to another member.

### Edge cases
- Given an invitation was sent more than 7 days ago, when the invited person opens the link, then the invitation can no longer be accepted.
- Given the household has 6 people, counting the owner, when the household is at its maximum, then it does not exceed 6 people.
- Given a member created recipes and then leaves or is removed, when the household opens its recipes, then those recipes are still there.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- Which types of people can be invited (only people living in the household, or also relatives or occasional guests).
- What the invited person sees if the link has expired, was already used or was cancelled by the owner, and what the owner sees if the invitation cannot be sent (for example, because of a wrong email address).
- Whether a person who was removed or who left the household can be invited again later.
- Whether the owner can leave the household if they are the only person left, and what happens then to the household and its recipes, menu and shopping list.
- Whether pending invitations count towards the maximum of 6 people, and whether an address that already has a pending invitation or is already a member can be invited again.
- What happens if someone opens the invitation link with an account or email address different from the invited one, and whether they can still accept the invitation.

## Confirmed decisions
- The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now.
- Every person in the household works on the same recipes, the same menu and the same list.
- A member can leave the household whenever they want, and the recipes they created stay in the household. Success is: a new person can join with one link and the household can change without losing recipes.
- An invitation is sent to an email address and contains a link. It expires after 7 days. A removed or departed person loses access to everything immediately.
- The owner can cancel an invitation that was not accepted yet. The owner cannot leave while the household has other members. They must first hand the ownership to another member.
- A household can have at most 6 people, counting the owner.
- A person can belong to only one household at a time. Invitations to an address that already belongs to another household are rejected with a clear message.

## Open questions
- How is the ownership of the household handed over? Can the owner hand it over to any member, does the member have to accept it, and does the former owner become a member?
