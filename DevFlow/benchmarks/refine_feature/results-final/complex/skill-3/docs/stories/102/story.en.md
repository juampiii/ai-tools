# Invite people to the household and manage their access

**Work item:** #102 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a household owner, I want to invite people to my household and manage their access, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem

- From the tracker, work item #102: the description holds only the title.
- From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The goal of the epic is that the people who live together work on the same recipes, menu and list.
- From the epic: today the household has exactly two people and the app has no way to add or remove anyone.
- Sibling items, by title only: "Shared recipe book", "Plan the weekly menu", "Generate a shopping list from the weekly menu", "Manage the household shopping list". This story covers who belongs to the household and what access they have. What members do with recipes, menu and list belongs to the siblings.

## Business rules

1. Only the household owner can invite people and remove members.
2. Every member has the same access to the shared recipes, menu and shopping list. The only roles are "owner" and "member".
3. A member can leave the household whenever they want.
4. The owner cannot leave while the household has other members. They must first hand the ownership to another member.
5. A person who is removed or who leaves loses access to everything in the household immediately. The recipes they created stay in the household.
6. A person belongs to only one household at a time.
7. A household has at most 6 people, owner included.
8. An invitation is sent to an email address and contains a link. The person joins by accepting it. It expires after 7 days.
9. The owner can cancel an invitation that has not been accepted yet.
10. An invitation for an email address that already belongs to another household is rejected with a clear message.

## Acceptance criteria

### Happy path

- Given I am the owner and the household has fewer than 6 people, when I invite an email address that does not belong to a household, then an invitation with a link is sent to that address and the person does not yet have access.
- Given a person has a valid invitation and does not belong to another household, when they accept it through the link, then they become a member with the same access to recipes, menu and list as the other members.
- Given I am the owner and an invitation has not been accepted, when I cancel it, then it can no longer be accepted.
- Given I am the owner, when I remove a member, then that person immediately loses access to everything in the household and the recipes they created remain.
- Given I am a member, when I leave the household, then I immediately lose access to everything in it and the recipes I created remain.
- Given I am the owner and the household has other members, when I hand the ownership to one of them, then that member becomes the owner and I can then leave.

### Errors

- Given I am a member and not the owner, when I try to invite or remove someone, then I cannot do it.
- Given an email address already belongs to another household, when the owner invites it, then the invitation is rejected with a clear message.
- Given the household already has 6 people, when the owner tries to invite another person, then the invitation is not created.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I cannot leave.
- Given an invitation was cancelled or is older than 7 days, when someone opens its link, then they do not join.

### Edge cases

- Pending: what happens when an invitation is accepted but the household became full or the person joined another household in the meantime (proposal 13).

## Out of scope

- Notifications, audit history and roles beyond owner and member.
- Several households per person and switching between households (follows from rule 6).
- Whether and how an owner who is alone in the household can leave.
- What happens to the menu entries and shopping list items created by someone who leaves or is removed. It is not decided here and nobody owns it yet.

## Confirmed decisions

- Round 1, confirmed by "ok": only the owner invites and removes, the invitation is accepted by the invitee, and every member has the same access.
- Round 1, answered: a member can leave at any time, the departing member's recipes stay, access is lost immediately; one household per person; at most 6 people.
- Round 2, answered: the owner cannot leave while there are other members and must hand over the ownership first; invitations go to an email address with a link, expire after 7 days and can be cancelled; invitations for an address in another household are rejected with a clear message; notifications, audit history and extra roles are out of scope.

- Round 3, answered: the fate of menu entries and list items of a departed member is out of scope for now. The replies to the other three questions repeated rules already confirmed and did not answer the proposals, so those stay pending.
- Round 4, answered: how a sole owner can leave is out of scope for now. The replies to the other two questions repeated rules already confirmed and did not answer the proposals, so they stay pending.

## Pending proposals

Still pending from round 3 (proposals 14 and 15 were resolved as out of scope):

13. If an invitation is accepted when the household already has 6 people, or the person joined another household after being invited, the person does not join and is told why. Only people who have joined count towards the limit of 6, not pending invitations.
16. An invitation link only works for the invited email address, and each invitation can be accepted once.

## Open questions

All block closing the story, because they change the rules or the acceptable result:

1. What happens when an invitation can no longer be accepted because the household is full or the person is in another household? (proposal 13)
2. Does the link work only for the invited address? (proposal 16)

## Dependencies

- The sibling items depend on this story for knowing who is in the household. The fate of menu entries and list items of departed members is out of scope here and should be decided by whichever item covers them.
