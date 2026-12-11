# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the owner of a household, I want to invite people to the household and remove them, so that the household shares the same recipes, menu and shopping list and can change who belongs to it without losing recipes.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". The people who live together should work on the same recipes, menu and shopping list. Today the household has exactly two people and the app has no way to add or remove anyone.

The story is successful when a new person can join with a single link and the household can change members without losing any recipe.

## Business rules
- There are two types of person: the owner (who created the household) and members (everyone else).
- Only the owner can invite people and remove members.
- Owner and members see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- An invitation is sent to an email address and contains a link that expires after 7 days.
- A household has at most 6 people, including the owner.
- A person can belong to only one household at a time.
- The owner can cancel an invitation that has not yet been accepted.
- Any member can leave the household whenever they want.
- A person who leaves or is removed loses access immediately.
- The recipes created by a member who leaves or is removed stay in the household.
- The owner cannot leave while there are other members unless they first transfer ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I enter an email address and send the invitation, then an invitation with a link that expires in 7 days is sent to that email.
- Given a person has received a valid invitation, when they open the link, then they join the household with that single link and see the same recipes, menu and shopping list as the other people.
- Given I am the owner and an invitation has not yet been accepted, when I cancel it, then the invitation is cancelled.
- Given I am the owner and the household has a member, when I remove that member, then that person loses access immediately and the recipes they created stay in the household.
- Given I am a member, when I leave the household, then I lose access immediately and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I transfer ownership to another member, then I can leave the household.

### Errors
- Given the invited email already belongs to another household, when the owner sends the invitation, then it is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership, then I am not allowed to leave.
- Given I am a member and not the owner, when I try to invite or remove someone, then I am not allowed to do so.

### Edge cases
- Given the household already has 6 people including the owner, when the owner tries to add another person, then the household does not admit more than 6 people.
- Given a person already belongs to a household, when they would join another one, then they cannot belong to both at the same time.

## Out of scope
- Notifying anyone when the household composition changes (the removed person, or the owner when someone accepts an invitation or leaves).
- Whether the owner's partner counts as a member from the start or must be invited with the link like anyone else.
- What each type of person can add, modify or delete in recipes, menu and shopping list (the detail is not defined).
- Changing roles other than owner and member.
- Whether the invited person needs an account to accept.
- Whether pending invitations count toward the maximum of 6 people, and what happens to pending invitations if the household fills up.
- Resending invitations.
- What happens with expired or already used links.
- Whether a person who left or was removed can be invited again.
- What happens to menus and shopping lists when a member leaves or is removed, and whether the person takes a copy.
- Whether the old owner becomes a member after transferring ownership.
- What happens when the link is opened with an account or email different from the invited one.
- What happens when the owner is the only member and wants to leave.
- The exact text of the messages for expired or used link, full household, invalid email and person already a member.
- The language and the rest of the content of the invitation email.

## Confirmed decisions
- There are two types of person: the owner (who created the household) and members (the rest). Only the owner can invite and remove members.
- Owner and members see the same recipes, menu and shopping list. The owner has no more powers over the content. The detail of adding, modifying or deleting is not defined and is out of scope for now.
- People are invited by email with a link that expires after 7 days. The household admits at most 6 people, including the owner.
- The benefit sought is that the household shares the same recipes, menu and shopping list, and that who belongs to it can change without losing recipes.
- Success means a new person can join with a single link and the household can change members without losing any recipe.
- The scope includes inviting people and removing them from the household. A person who leaves or is removed loses access immediately. The owner can only leave after transferring ownership to another member. Changing roles other than owner and member is out of scope for now.
- The owner enters the email and an invitation with a link that expires after 7 days is sent. Only the owner can remove members, and any member can leave whenever they want. Out of scope for now: whether the person needs an account to accept.
- A person can belong to only one household at a time. Out of scope for now: whether pending invitations count toward the maximum of 6 people.
- The owner can cancel an invitation that has not yet been accepted. Out of scope for now: resending invitations, what happens with expired or used links, and whether someone who left or was removed can be invited again.
- The recipes created by a member who leaves stay in the household. Out of scope for now: whether the recipes of a removed member stay, what happens with menus and lists, whether a copy is taken, and whether the old owner becomes a member when transferring ownership.
- If the invited email already belongs to another household, the invitation is rejected with a clear message. Out of scope for now: an email different from the invited one, pending invitations if the household fills up, and a sole owner who wants to leave.
- Only this is defined: the owner cannot leave while there are other members without first transferring ownership. Out of scope for now: the exact text of the messages for expired or used link, full household, invalid email and person already a member.
- The invitation is sent to an email address and contains a link that expires after 7 days. The language and the rest of the email content are out of scope for now.
- The recipes created by a member removed by the owner stay in the household, and that person loses access immediately.
