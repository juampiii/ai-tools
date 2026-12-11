# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner, I want to invite people to the household and manage their access, so that the people who live together work on the same recipes, the same menu and the same shopping list.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". In that epic, the people who live together keep recipes, plan the week's menu and obtain a shopping list from it. Everyone is Spanish-speaking.

Today the household has exactly two people: the owner and their partner. The app has no way to add or remove anyone. This story lets the household admit more than two people. Invited people access the household's recipes, weekly menu and shopping list.

## Business rules
- Only the household owner can invite people to the household.
- There are only two roles: owner and member.
- Owners and members see the same recipes, weekly menu and shopping list. The owner has no extra powers over the content, so both can do the same things with it.
- An invitation is sent by email to one address. It contains a link that expires after 7 days.
- If the invited address already belongs to another household, the invitation is rejected with a clear message.
- The owner can invite people, remove members, and cancel invitations that have not yet been accepted.
- Any member can leave the household on their own.
- A person who is removed or who leaves loses access to the household's recipes, menu and shopping list immediately.
- Recipes created by a person who leaves or is removed stay in the household.
- The household has a maximum of 6 people, including the owner.
- The owner cannot leave the household while other members remain. They must first transfer ownership to another member.
- Recipes created by the owner stay in the household if the owner leaves.

## Acceptance criteria
### Happy path
- Given I am the household owner, when I invite someone by email, then an invitation with a link that expires after 7 days is sent to that address.
- Given I invited someone and they have joined the household, when they open the recipes, the weekly menu and the shopping list, then they see the same recipes, menu and shopping list as the rest of the household.
- Given a household with more than two people, when the members work on the household content, then all of them have access to the same recipes, menu and shopping list.
- Given I am the owner and a member is in the household, when I remove that member, then they lose access to the household's recipes, menu and shopping list immediately.
- Given I am a member of a household, when I leave it, then I lose access to the household's recipes, menu and shopping list immediately.
- Given a person who created recipes has been removed or has left, when the household views its recipes, then those recipes are still in the household.
- Given I am the owner and an invitation has not yet been accepted, when I cancel it, then the invitation is cancelled.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.

### Edge cases
- Given I am the owner and other members remain in the household, when I try to leave it, then I cannot leave until I transfer ownership to another member.
- Given the household already has 6 people, including the owner, then it does not admit more than 6 people.
- Given a person who is not the owner, when they try to invite someone, then they cannot, because only the owner can invite.

## Out of scope
- What happens to what a person who leaves the household only edited in the weekly menu and the shopping list: whether it stays in the household or leaves with them.

## Confirmed decisions
- Only the household owner can invite other people to the household.
- The benefit sought is that the people who live together work on the same recipes, the same menu and the same shopping list.
- The household now admits more than two people, and invited people access the household's recipes, weekly menu and shopping list.
- Success is that the owner invites someone and, once that person joins, they see the same recipes, menu and shopping list as the rest of the household.
- Only two roles exist: owner and member. Both see the same recipes, menu and shopping list, and the owner has no extra powers over the content, so both can do the same things. Intermediate roles, such as "view only", are out of scope for now.
- The owner can invite people, remove members and cancel invitations that have not yet been accepted. Changing a person's permissions is out of scope for now.
- A person who stops being part of the household, whether removed or leaving, loses access immediately. The recipes they created stay in the household. What happens to what they only edited (menu or shopping list) is not defined yet and is out of scope for now.
- People are invited by email to one address, and the invitation contains a link that expires after 7 days. What the person must do when joining (create an account, etc.) is out of scope for now.
- Any member can leave the household on their own and loses access immediately.
- The household has a maximum of 6 people, including the owner. A limit on pending invitations is out of scope for now.
- The invitation expires after 7 days. Inviting the same person twice is out of scope for now. If the address already belongs to another household, the invitation is rejected with a clear message.
- A pending invitation that has not been accepted can be cancelled by the owner. What happens when an invitation is rejected or expires, and whether someone who was removed or who left can be invited again, is out of scope for now.
- The owner cannot leave the household while other members remain. They must first transfer ownership to another member. The recipes they created stay in the household.
- The only defined error message is that, if the address already belongs to another household, the invitation is rejected with a clear message. The rest is out of scope for now: messages for expired or cancelled invitations, the limit being reached, accepting a cancelled invitation, and removing someone while they are editing.
