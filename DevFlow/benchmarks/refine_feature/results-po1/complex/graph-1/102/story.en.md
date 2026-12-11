# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner (the person who created the household), I want to invite people to the household, remove members and cancel pending invitations, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". In that epic, the people who live together keep recipes, plan the week's menu and obtain a shopping list from it, all shared in one household.

Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. This story adds the ability to invite people by email, to remove members and to cancel pending invitations, within a household of at most 6 people.

## Business rules
- Only the owner (the person who created the household) can invite people, remove members and cancel pending invitations. Other members cannot, and that includes the partner unless the partner created the household.
- Managing access means inviting, removing members and cancelling pending invitations that have not been accepted.
- Only two roles exist: owner and member.
- The owner and the members see and manage the same recipes, menu and shopping list. The owner has no additional power over the content.
- The household admits at most 6 people, including the owner.
- An invitation is sent by email and includes a link.
- An invitation expires after 7 days.
- An invitation that is not accepted stays pending until it expires or the owner cancels it.
- A person can belong to only one household at a time.
- When a person is removed from the household or leaves it, they lose access immediately.
- Recipes created by a person who is removed or leaves stay in the household.
- The owner cannot leave the household while there are other members. The owner must first hand ownership over to another member.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address that does not belong to another household, then an invitation with a link is sent to that address by email and stays pending.
- Given an invitation is pending and has not expired, when the invited person accepts it and does not belong to another household, then they become a member of the household.
- Given an invitation is pending, when I, as the owner, cancel it, then it is no longer pending.
- Given a person is a member of the household, when I, as the owner, remove them, then they lose access to the household immediately.
- Given a member has created recipes, when they are removed or leave the household, then those recipes stay in the household.
- Given I am a member who is not the owner, when I try to invite people, remove members or cancel invitations, then I cannot do it.
- Given a pending invitation has not been accepted, when 7 days have passed, then the invitation expires.

### Errors
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given a person received an invitation and then joined another household, when they try to accept it, then the acceptance is rejected with a clear message.

### Edge cases
- Given I am the owner and there are other members, when I try to leave the household, then I cannot until I hand ownership over to another member.
- Given a member leaves the household, when they leave, then they lose access immediately and the recipes they created stay in the household.

## Out of scope
- Whether pending invitations count toward the maximum of 6 people, what the owner sees when inviting with a full household, and what a person sees when accepting after the household filled up between sending and acceptance.
- Whether a person without an account can accept an invitation or must create one first, and what happens if they accept with an account whose email does not match the invited address.
- Changing permissions per person.
- View-only versus edit levels.
- The kind of people to invite and the purpose of inviting them.
- What happens to the menu and the shopping list contributed by a person who is removed or leaves.
- Whether the owner can be removed by someone else.
- The ownership handover process (who starts it, whether the other member must accept it, and which permissions the previous owner keeps).
- The case of an owner who is the only member.
- Inviting a current member, an address that already has a pending invitation, or the owner themselves.
- What a person sees when opening an expired, cancelled or already used invitation link.

## Confirmed decisions
- Only the owner (the person who created the household) can invite and remove members. Other members cannot, so the partner cannot either, unless they created the household.
- Managing access includes inviting, removing members and cancelling pending invitations that have not been accepted. Changing permissions per person is out of scope for now, because only the owner and member roles exist.
- The owner and the members see and manage the same recipes, menu and shopping list, and the owner has no additional power over the content. View-only versus edit levels are out of scope for now.
- The household admits at most 6 people, including the owner. The kind of people to invite and the purpose are out of scope for now.
- The invitation is sent by email and includes a link. It expires after 7 days. If not accepted, it stays pending until it expires or the owner cancels it.
- If the address already belongs to another household, the invitation is rejected with a clear message. A person can belong to only one household at a time.
- When a person is removed or leaves the household, they lose access immediately. The recipes they created stay in the household. What happens to the menu and the shopping list they contributed is out of scope for now.
- The owner cannot leave while there are other members and must first hand ownership over to another member. Whether the owner can be removed by someone else is out of scope for now.
- If the person already belongs to another household when accepting, the acceptance is rejected with a clear message, as when sending the invitation.
- The ownership handover process and the case of an owner who is the only member are out of scope for now.
- Inviting a current member, an address with a pending invitation, or the owner themselves is out of scope for now.
- The owner can cancel an invitation that has not been accepted yet. What a person sees when opening an expired, cancelled or already used link is out of scope for now.
