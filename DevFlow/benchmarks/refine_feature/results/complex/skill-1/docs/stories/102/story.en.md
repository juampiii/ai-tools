# Invite people to the household and manage their access

**Work item:** #102 (no link available; tracker not accessible in this run)
**Status:** Needs refinement

## User story

As a household owner, I want to invite people to my household and manage who has access, so that **[benefit pending: not confirmed]**.

Members can also leave the household on their own.

> The benefit is not confirmed. The epic goal (the people who live together work on the same recipes, menu and list) is only context, not a confirmed benefit. What is confirmed is the success criterion: a new person can join with a single link, and the household can change without losing recipes.

## Context and problem

- From the work item #102: only the title is available; there is no description.
- From epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The goal of the epic is that the people who live together work on the same recipes, menu and list.
  - Today the household has exactly two people and the app has no way to add or remove anyone.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu"; "Generate a shopping list from the weekly menu"; "Manage the household shopping list". Those cover what members do with the shared content; this story covers who is in the household and what access they have.

## Business rules

1. There are two roles in a household: owner and member.
2. Only the owner invites people, cancels invitations and removes members.
3. A member has full access to recipes, menu and shopping list, but cannot invite or remove anyone. The owner has no extra powers over the content. Everyone in the household sees the same recipes, menu and list.
4. The owner invites a person by email. The invitation contains a link and expires after 7 days. The owner can cancel an invitation that has not been accepted.
5. A household has at most 6 people, owner included.
6. A person can belong to only one household at a time.
7. The owner can remove a member. A member can leave whenever they want. A person who is removed or leaves loses access immediately.
8. The recipes created by a person who is removed or leaves stay in the household.
9. The owner cannot leave while there are other members. Before leaving, the owner must transfer ownership to another member.
10. If the invited person already belongs to another household, the invitation is rejected with a clear message.

## Acceptance criteria

### Happy path

- Given I am the owner and the household has fewer than 6 people, when I invite a person by email, then the person receives an invitation with a link that is valid for 7 days.
- Given a person who has been invited and is not in another household, when they use the invitation link within 7 days, then they join the household with only that link.
- Given people join, are removed or leave, when the household changes, then the household's recipes are not lost.
- Given an invitation that has not been accepted, when the owner cancels it, then it can no longer be accepted.
- Given I am the owner, when I remove a member, then that person loses access immediately and the recipes they created remain in the household.
- Given I am a member, when I leave the household, then I lose access immediately and the recipes I created remain in the household.
- Given I am the owner and the household has other members, when I transfer ownership to another member, then I can leave the household.

### Errors

- Given I am a member, when I try to invite or remove someone, then it is not allowed.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership, then I cannot leave.
- Given an invitation older than 7 days, when the person opens its link, then they cannot join.

### Edge cases

- A household never has more than 6 people, owner included.
- Given a person who already belongs to another household, when the owner invites them, then the invitation is rejected with a clear message.

## Out of scope

Confirmed:

- What a person can see or do before accepting an invitation (no data for now).
- Removing the owner (no data for now).
- The state of the current two-person household and how it moves to this model (no data for now).
- The details of the ownership transfer: whether the chosen member must accept, whether it is immediate, and what happens to the former owner.
- An owner who is the only person in the household wanting to leave.
- Notifying the owner when the invited person already belongs to another household, and a person who joins another household after receiving an invitation.
- How pending invitations affect the limit of 6, what happens if the household is full when someone accepts, resending an expired or cancelled invitation, and inviting again someone who left or was removed.
- The menu entries and shopping list items created by a person who leaves or is removed.
- What happens when the owner invites a person and the household already has 6 people.
- What happens when the owner invites someone who is already a member of the same household.

## Confirmed decisions

- Round 1: roles, who manages access, invitation by email with a 7-day link, limit of 6 people, one household per person, removal and leaving, and mandatory ownership transfer before the owner leaves (business rules 1 to 9).
- Ownership transfer is in scope only as a requirement for the owner to be able to leave.
- Round 2: an invitation to a person who already belongs to another household is rejected with a clear message (business rule 10). The recipes of a person who leaves or is removed stay in the household. The remaining round 2 points were moved to out of scope by the user.
- Round 3: inviting when the household has 6 people and inviting someone who is already in the same household were moved to out of scope by the user. The limit of 6 people stays as a rule (business rule 5).
- Round 4: success criterion: a new person can join with a single link, and the household can change without losing recipes.
- Round 4: the epic benefit is not confirmed and is left pending ("out of scope for now").
- Round 5: the user deferred both open questions again ("out of scope for now"). Nothing new is confirmed; the story is paused as "Needs refinement".

## Pending proposals

None. The two proposals of round 3 were not confirmed and are now open questions.

## Open questions

Both block closing the story: the first affects the benefit, the second the scope. The user has said that, with the data available, neither can be answered now.

1. What is the business benefit of this story? The epic goal is context only and has not been confirmed as the benefit.
2. Is the content of recipes, menu and shopping list (beyond the access rule in business rule 3) outside this story, or does the story include any part of it? Not confirmed.

## Dependencies

None known. The shared recipe book, weekly menu and shopping list items rely on the household having more than one member.
