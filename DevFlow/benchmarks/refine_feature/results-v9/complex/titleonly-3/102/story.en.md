# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people with a link and manage their access, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem
A household is shared by several people who see the same recipes, menu and shopping list. Until now there has been no way to bring new people into the household or to manage who has access. The household needs to be able to change (people joining, leaving or being removed, ownership changing) without losing its recipes.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- The owner can cancel an invitation that has not been accepted yet.
- An invitation is sent to an email address and contains a link. The invited person joins the household using that link.
- An invitation expires after 7 days.
- A person can belong to only one household at a time.
- A household can have at most 6 people, including the owner.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- A member can leave the household whenever they want.
- Recipes created by a member who leaves or is removed stay in the household.
- A person who is removed or who leaves loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member by choosing that member as the new owner.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I invite an email address, then an invitation containing a link is sent to that address.
- Given I received a valid invitation (not expired, not cancelled), when I open the link and join, then I become a member of the household.
- Given I am a member of a household, when I open the recipes, the menu and the shopping list, then I see the same content as the owner.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation is cancelled.
- Given I am the owner and the household has members, when I remove a member, then that person immediately loses access to everything.
- Given I am a member, when I leave the household, then I immediately lose access to everything and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I choose another member as the new owner, then I can leave the household.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I cannot leave until I choose another member as the new owner.

### Edge cases
- Given a member created recipes, when that member leaves or is removed, then those recipes remain in the household.
- Given a person is removed or leaves, when they try to access the household's content, then they have no access to anything.
- Given an invitation was sent more than 7 days ago, when it has not been accepted, then it is expired.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- Whether the invitation link is tied to the email it was sent to, so that only that address can use it, or anyone with the link can join, and what happens when a person with another address opens it.
- Whether the invitation link is for one person and one use, or can be used several times within the 7 days.
- Whether the invited person must already have an account to join, or can create one when opening the link.
- Whether the owner can resend or renew an expired invitation, or must create a new one.
- Whether the owner can delete the household when they are the only member and want to leave, and what happens to the recipes, menu and shopping list in that case.
- Whether pending invitations count toward the limit of 6 people, and what the owner sees when trying to invite with a full household.
- What happens when the owner invites an address that is already a member of the same household.

## Open questions
- What should the invited person see if they open an expired or cancelled invitation link?
- What does a member who is not the owner see if they try to invite or remove someone?

## Confirmed decisions
- The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members.
- The owner can cancel an invitation that was not accepted yet.
- The owner cannot leave while the household has other members; they must first hand the ownership to another member.
- Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content.
- Success is: a new person can join with one link and the household can change without losing recipes.
- Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now.
- The owner generates an invitation link and the invited person joins the household using that single link.
- The invitation is sent to an email address and contains a link; it expires after 7 days.
- A person can belong to only one household at a time.
- A household can have at most 6 people, including the owner.
- To hand over the ownership, the owner chooses another member as the new owner before being able to leave the household.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- The person who is removed or who leaves loses access to everything immediately.
- Invitations to an address that already belongs to another household are rejected with a clear message.
