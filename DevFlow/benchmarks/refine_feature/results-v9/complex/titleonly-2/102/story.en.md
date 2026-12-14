# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As a household owner, I want to invite people to my household and manage their access, so that several people share the household's recipes, menu and shopping list, and the household can change without losing recipes.

## Context and problem
Several people need to share the recipes, menu and shopping list of one household, and the household's composition can change over time. Success is that a new person can join with one link and the household can change without losing recipes.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- A person can belong to only one household at a time.
- A household can have at most 6 people, including the owner.
- When a member is removed, the recipes they created stay in the household.
- A removed member, or a member who has left, loses access to everything immediately.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I invite a person by email address, then an invitation with a link is sent to that address and expires after 7 days.
- Given a person has received an invitation, when they use the link, then they can join the household with that one link.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner and a member belongs to my household, when I remove that member, then they immediately lose access to the menu, the shopping list and the recipes, and the recipes they created stay in the household.
- Given I am a member of a household, when I leave it, then I immediately lose access to everything in the household and the recipes I created stay in the household.
- Given I am a member or the owner, when I open the recipes, menu or shopping list, then I see the same content as everyone else in the household.

### Errors
- Given I am the owner, when I invite an address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am a member, when I try to invite people or remove members, then I am not allowed to, because only the owner can.
- Given I am the owner and the household has other members, when I try to leave, then I cannot leave until I have handed the ownership to another member.

### Edge cases
- Given the household already has 6 people, including the owner, when the owner tries to invite someone, then the household cannot exceed 6 people.
- Given a person already belongs to a household, when they are in that household, then they cannot belong to another household at the same time.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- How the invited person accepts the invitation, step by step: whether they need an existing account or can create one when opening the link, and whether they can decline the invitation.
- How the owner transfers the ownership to another member: whether it is instant or the member must accept it, and what happens to the previous owner's role.
- What happens with an expired invitation: whether the owner can resend or renew it, and whether a removed member can be invited again.
- What the person sees when opening an expired, cancelled or already used link, or when their account email does not match the invited one. What the owner sees when trying to leave while having other members, or when inviting someone who is already a member.
- Whether pending invitations count towards the maximum of 6 people, or only people who are already members.
- Whether the same email can be invited twice while an invitation is pending, and whether the link is single-use, that is, for one person only.
- What happens to the household and its recipes, menu and shopping list if the owner deletes their account, or if the last member does.
- What happens when there are fewer free places than invitations sent and several people accept: who joins, and what the person left out sees because the household is full.

## Open questions
- What message does the owner see when they try to invite and the household already has 6 people, or when the email address entered is not valid?

## Confirmed decisions
- The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days.
- The owner can cancel an invitation that was not accepted yet. A member can leave the household whenever they want, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand the ownership to another member. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content.
- Success is: a new person can join with one link and the household can change without losing recipes.
- Only the owner can invite people and remove members. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now.
- Several people share the household's recipes, menu and shopping list, and the household's composition can change without losing recipes.
- A person can belong to only one household at a time. A household can have at most 6 people, including the owner.
- When a member is removed, the recipes they created stay in the household and they immediately lose access to the menu, the shopping list and the recipes.
- A person can belong to only one household at a time. A removed person, or one who has left, immediately loses access to everything. Invitations to an address that already belongs to another household are rejected with a clear message.
- A household can have at most 6 people, owner included. Invitations to an address that already belongs to another household are rejected with a clear message.
