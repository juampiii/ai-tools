# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people by email, cancel pending invitations and remove members, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". The people in a household share recipes, the weekly menu and the shopping list. Today the household has exactly two people and the app has no way to add or remove anyone.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- Only the owner can cancel an invitation that has not been accepted yet.
- An invitation is sent to an email address and contains a link.
- The link expires after 7 days.
- The link stops working when it expires or when the owner cancels the invitation.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time.
- The owner and the members see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- A member can leave the household whenever they want.
- The recipes a member created stay in the household when that member leaves or is removed.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address, then an invitation with a link that expires after 7 days is sent to that address.
- Given a person received a valid invitation, when they open the link and join, then they become a member and see the same recipes, menu and shopping list as the other people in the household.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then its link stops working.
- Given I am the owner, when I remove a member, then that person loses access to everything immediately and the recipes they created stay in the household.
- Given I am a member, when I leave the household, then I lose access to everything immediately and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I hand ownership to another member, then I can leave the household.

### Errors
- Given an invitation link has passed 7 days or was cancelled, when someone opens it, then it no longer works.
- Given an email address already belongs to another household, when the owner invites it, then the invitation is rejected with a clear message.
- Given I am a member who is not the owner, when I try to invite or remove someone, then I cannot, because only the owner can do this.
- Given the household has 6 people, when someone tries to join, then the household cannot exceed 6 people.
- Given I am the owner and the household has other members, when I try to leave without handing over ownership, then I cannot leave.

### Edge cases
- Given a member is editing the menu or the shopping list, when the owner removes them, then they lose access immediately.

## Out of scope
- How the current couple, who today are two people without access management, becomes owner and member, and who the initial owner is.
- Whether an invitation link can be used by one person or several, and whether pending invitations count toward the maximum of 6 people.
- Whether the invited person needs an existing account or can create one on opening the link, and whether they must use the email address the invitation was sent to.
- Resending or renewing an expired or pending invitation, whether the previous link stops working if the owner does so, and inviting the same email address twice.
- Inviting an email address that is already a member of the same household.

## Confirmed decisions
- Only the owner of the household invites people and manages the access of the other members.
- The person who created the household is its owner. Everyone else is a member.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- Only the owner can invite people and remove members.
- The owner can cancel an invitation that was not accepted yet.
- Notifications, audit history and roles beyond owner and member are out of scope for now.
- A household can have at most 6 people, owner included.
- An invitation is sent to an email address and contains a link that expires after 7 days.
- The link stops working when it expires after 7 days or when the owner cancels the invitation.
- A person can belong to only one household at a time.
- Invitations for an email address that already belongs to another household are rejected with a clear message.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand ownership to another member.
- Success is: a new person can join with one link and the household can change without losing recipes.

## Open questions
- How does the owner hand ownership to another member, step by step? Must the member accept it, and who stops being the owner when it completes? What does the invited person see when they finish joining the household?
- What message should be shown to someone who opens an expired, cancelled or already used link, to someone who tries to join when the household already has 6 people, and to a non-owner member who tries to invite or remove someone?
- If an invitation is accepted just as the household reaches 6 people, is the acceptance rejected and the person left outside? What should happen if the owner tries to leave the household or remove someone in that situation?
- The user set out of scope how the current couple becomes owner and member and who the initial owner is. Without this, the story cannot be applied to the existing household, so which other story will cover it? This does not make the story meaningless in itself, but it is a dependency to confirm.
- Does the invited person need an existing account, and must they use the invited email address? This is out of scope, but the join flow depends on it, so which story covers it?
