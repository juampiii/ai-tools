# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner, I want to invite people to the household and manage their access, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". In that epic, the people who live together keep recipes, plan the week's menu and obtain a shopping list from it. The goal is that they all work on the same recipes, menu and list.

Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. This story adds inviting people, removing members, leaving the household and handing over ownership.

## Business rules
- Only the owner can invite people to the household and remove members.
- All members see the same recipes, menu and shopping list. The owner has no extra permissions over the content.
- The household has a maximum of 6 people, including the owner.
- An invitation is sent to an email address and contains a link.
- An invitation expires after 7 days.
- The owner can cancel an invitation while it has not been accepted.
- A person can belong to only one household at a time. If the invited address already belongs to another household, the invitation is rejected with a clear message.
- A member can leave the household whenever they want.
- When a member is removed or leaves, they lose access to everything immediately.
- Recipes created by a member who is removed or leaves stay in the household.
- The owner cannot leave while other members remain. The owner must first hand over ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address that does not belong to another household, then an invitation with a link is sent to that address.
- Given I am a member, when I open the recipes, menu and shopping list, then I see the same content as every other member.
- Given I am the owner, when I remove a member, then that person loses access to everything immediately.
- Given I am a member who is not the owner, when I leave the household, then I lose access to everything immediately.
- Given a member who created recipes leaves or is removed, when the remaining members open the recipe book, then those recipes are still in the household.
- Given I am the owner and an invitation has not been accepted, when I cancel it, then the invitation is cancelled.
- Given I am the owner and other members remain, when I hand over ownership to another member and then leave, then I leave the household.

### Errors
- Given I am the owner, when I invite an address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am the owner and other members remain, when I try to leave without handing over ownership, then I cannot leave.
- Given I am a member who is not the owner, when I try to invite someone or remove a member, then the action is not allowed.

### Edge cases
- Given an invitation was sent 7 days ago and has not been accepted, when the 7 days have passed, then the invitation has expired.
- Given an invitation has already been accepted, when the owner tries to cancel it, then it cannot be cancelled as an invitation.

## Out of scope
- Whether a person who does not yet have an account can accept an invitation, and what they must do to join. Whether accepting with an account whose email differs from the invited one is allowed or rejected.
- Whether pending invitations count toward the maximum of 6 people. What happens, and which message is shown, when trying to invite or to accept an invitation while the household is already full.

## Confirmed decisions
- Only the owner can invite people and remove members.
- All members see the same recipes, menu and shopping list, and the owner has no extra permissions over the content. Roles other than owner and member are out of scope for now, including the difference between view-only and edit.
- The household has a maximum of 6 people, including the owner.
- A member can leave whenever they want, and the recipes they created stay in the household. When removed or when leaving, the person loses access to everything immediately. The owner cannot leave while other members remain and must first hand over ownership to another member. What happens to the menu and list created by that person, and whether the owner can be removed, are out of scope for now.
- The invitation is sent to an email address and contains a link. It expires after 7 days, and the owner can cancel it while it has not been accepted. If the address already belongs to another household, the invitation is rejected with a clear message, because a person can be in only one household at a time.
- The owner cannot leave the household while there are other members and must first hand over ownership to another member. Who confirms the handover, whether the receiving person must accept it, and what permissions the previous owner keeps are out of scope for now.
- If the invited address already belongs to another household, the invitation is rejected with a clear message. When this is checked and to whom the message is shown are out of scope for now.
- Invitations expire after 7 days and the owner can cancel an unaccepted invitation. What the person sees when opening an expired or cancelled link, and what happens when inviting an address with a pending invitation or one that is already a member, are out of scope for now.
