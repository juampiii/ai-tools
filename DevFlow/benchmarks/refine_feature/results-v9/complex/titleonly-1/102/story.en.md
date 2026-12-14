# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the owner of a household, I want to invite people by email and remove members, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem
The work item (#102, type: Issue) has only a title and no description. A household needs a way to add people, and to let people leave or be removed, without losing the recipes that were created. Access is managed with two roles only: owner and member.

## Business rules
- The person who created the household is its owner. Everyone else is a member.
- Only the owner can invite people and remove members.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- The owner can cancel an invitation that was not accepted yet.
- A member can leave the household whenever they want.
- The recipes a person created stay in the household when they leave or are removed.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.
- The owner and the members see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- A person can belong to only one household at a time.
- A household can have at most 6 people, owner included.
- Invitations for an address that already belongs to another household are rejected with a clear message.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I invite an email address, then an invitation with a link is sent to that address.
- Given a person has received a valid invitation, when they use the link, then they join the household with that one link.
- Given a person is a member, when they open the household, then they see the same recipes, menu and shopping list as the owner.
- Given an invitation was sent and not accepted yet, when the owner cancels it, then the invitation is cancelled.
- Given I am the owner, when I remove a member, then that person immediately loses access to everything in the household.
- Given I am a member, when I leave the household, then I immediately lose access to everything in it.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without handing the ownership to another member first, then I cannot leave.
- Given I am a member, when I try to invite people or remove members, then I cannot, because only the owner can.

### Edge cases
- Given a member created recipes, when they leave the household or are removed, then those recipes stay in the household.
- Given an invitation was sent more than 7 days ago, when it is still not accepted, then it has expired.

## Out of scope
- Notifications.
- Audit history.
- Roles beyond owner and member.
- The expected business benefit of this feature for the person who invites and the person who is invited.
- Whether members, and not only the owner, can see who belongs to the household and which invitations are pending.
- The steps the invited person follows: whether they need an account already or can sign up when opening the link, and what they do after opening it until they are inside the household.
- Whether the owner can resend or renew an expired or cancelled invitation, whether the link can be used only once, and what happens if someone opens it with an account whose email differs from the invited one.
- How exactly the transfer of ownership works: whether the new owner must accept it, and whether the previous owner becomes a member.
- The behavior in these edge cases: two people accepting at the same time, the owner being the only person in the household and wanting to leave, and a member being removed while editing content.
- Whether the same email can be invited twice while an invitation is pending, and whether pending invitations count toward the maximum of 6 people or only people who already joined.
- What a person sees when opening an expired, already used or cancelled invitation link, and what the owner sees when entering an invalid email or the email of someone who is already a member of this household.

## Confirmed decisions
- Question: Who are the actors involved and what role does each one have (for example, who invites, the invited person and who manages access)? Decision: The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days.
- Question: What exactly can each role do? For example: invite people, see who is part of the household, change someone's access level or remove their access. Decision: The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. The owner can cancel an invitation that was not accepted yet. A member can leave the household whenever they want, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand the ownership to another member. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now.
- Question: How will users know the feature works correctly (observable success criterion)? Decision: Success is: a new person can join with one link and the household can change without losing recipes.
- Question: What is inside and outside the scope of this story? For example: only inviting and removing access, or also defining different access levels? Decision: Only the owner can invite people and remove members. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now.
- Question: Is there a maximum number of members per household or of pending invitations? Can the same email be invited twice while an invitation is pending? Can a person belong to more than one household at the same time (and what happens if the invited person is already in another household)? Decision: A person can belong to only one household at a time. A household can have at most 6 people, owner included. Invitations for an address that already belongs to another household are rejected with a clear message.
- Question: When the owner removes a member, what happens to the recipes they created and to their access to the menu and the shopping list? If they are invited again later, do they recover anything? Decision: A member can leave the household whenever they want, and the recipes they created stay in the household. A removed or departed person loses access to everything immediately.
- Question: What should the user see when the link is expired, already used or cancelled, when the email is invalid or already a member, or when the owner tries to leave while there are other members? Decision: The owner cannot leave while the household has other members; they must first hand the ownership to another member. Invitations for an address that already belongs to another household are rejected with a clear message.
