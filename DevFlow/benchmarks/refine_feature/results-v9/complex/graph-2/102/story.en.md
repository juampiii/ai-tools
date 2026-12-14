# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people by email and remove members, so that the people who live together work on the same recipes, menu and shopping list, and the household can change members without losing its recipes.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The goal of the epic is that the people who live together work on the same recipes, menu and list.

Today the household has exactly two people, and the app has no way to add or remove anyone. Success is that a new person can join with one link and the household can change without losing recipes.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- The owner can cancel an invitation that has not been accepted yet.
- The owner and the members see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- An invitation is sent to an email address and contains a link.
- An invitation expires after 7 days.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time.
- A member can leave the household whenever they want.
- The recipes a member created stay in the household when that member leaves or is removed.
- A person who is removed or who leaves loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand over the ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I send an invitation to an email address, then that address receives a message with a link that expires after 7 days.
- Given a person has received a valid invitation, when they use the link, then they join the household with one link and see the same recipes, menu and shopping list as the other people.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner and the household has other members, when I remove a member, then that person loses access to everything immediately and the recipes they created stay in the household.
- Given I am a member, when I leave the household, then I lose access to everything immediately and the recipes I created stay in the household.

### Errors
- Given the email address already belongs to another household, when the owner invites it, then the invitation is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I cannot leave.
- Given I am a member, when I try to invite people or remove members, then I cannot, because only the owner can.

### Edge cases
- Given a member is removed while they have an open session, when the removal is done, then their access to everything ends immediately.
- Given I am the owner and the household has other members, when I hand over the ownership to another member, then I can leave the household.

## Out of scope
- What a person sees when they use an expired, cancelled or already used link, or accept an invitation when the household already has 6 people.
- What the owner sees when they try to invite while the household is full.
- How the invited person identifies themselves when accepting the invitation, including whether they need an existing account or can create one when accepting.
- Notifications.
- Audit history.
- Roles beyond owner and member.

## Confirmed decisions
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- The owner can cancel an invitation that has not been accepted yet.
- Notifications, audit history and roles beyond owner and member are out of scope for now.
- Success is that a new person can join with one link and the household can change without losing recipes.
- A household can have at most 6 people, owner included.
- The benefit the household seeks is that the people who live together work on the same recipes, the same menu and the same shopping list, and that the household can change members without losing its recipes.
- The invitation is sent to an email address and contains a link. It expires after 7 days.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- The owner cannot leave while the household has other members. They must first hand over the ownership to another member.
- The recipes created by a member who leaves stay in the household. A person who is removed or who leaves loses access to everything immediately.
- A person can belong to only one household at a time. Invitations to an address that already belongs to another household are rejected with a clear message.

## Open questions
- Do pending invitations count toward the maximum of 6 people? Can the owner have several pending invitations at the same time, and can they send more than one to the same email address? Does the link work only for the person whose email address it was sent to, and only once?
- What happens if the owner is alone in the household and wants to leave? What happens to a person who was removed or who left (are they left without a household, or is a new one created for them), and can they be invited again? What happens if an invited person joins another household before accepting this invitation?
