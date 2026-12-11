# Invite people to the household and manage their access

**Work item:** #102 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a household owner, I want to invite people to my household and remove them, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem

- From the epic #33, "Shared household meal planning and shopping": two people share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- From the epic: the goal is that the people who live together work on the same recipes, menu and list.
- From the epic: today the household has exactly two people and the app has no way to add or remove anyone.
- From the work item #102: only the title; there is no description.
- Sibling items, by title only: "Shared recipe book"; "Plan the weekly menu"; "Generate a shopping list from the weekly menu"; "Manage the household shopping list". This story covers who belongs to the household. What members do with recipes, menu and list belongs to those items.

## Business rules

1. Only the owner can invite people to the household and remove members. Members cannot.
2. There are two roles: owner and member. Both see the same recipes, the same menu and the same shopping list. The owner has no extra powers over the content.
3. An invitation is sent to an email address, contains a link and expires after 7 days. The owner can cancel an invitation that has not been used yet.
4. A person who is removed, or who leaves the household, loses access immediately. The recipes they created stay in the household.
5. A member can leave the household whenever they want.
6. The owner cannot leave while there are other members. Before leaving, they must hand over ownership to another member.
7. The household has at most 6 people, including the owner.
8. A person can belong to only one household at a time. If the invited address already belongs to another household, the invitation is rejected with a clear message.
9. A person who opens a valid invitation link joins the household. There is no separate acceptance step. A link is valid while the invitation has not expired and has not been cancelled.

## Acceptance criteria

### Happy path

- Given an owner of a household with fewer than 6 people, when they invite an email address that belongs to no household, then an email with an invitation link is sent to that address.
- Given a valid invitation link, when a person opens it, then they join the household and see the same recipes, menu and shopping list as the other members.
- Given a pending invitation, when the owner cancels it, then its link can no longer be used.
- Given a household with several members, when the owner removes a member, then that person loses access immediately and the recipes they created remain in the household.
- Given a member, when they leave the household, then they lose access immediately and the recipes they created remain in the household.
- Given an owner with other members, when they hand over ownership to another member and then leave, then they lose access and the other member is the owner.

### Errors

- Given an owner, when they invite an address that already belongs to another household, then the invitation is rejected with a clear message.
- Given a member who is not the owner, when they try to invite or remove someone, then they cannot.
- Given an owner with other members, when they try to leave without handing over ownership, then they cannot.

### Edge cases

- Given a household with 6 people, when the owner invites someone else, then the invitation is not allowed.
- Given an invitation sent more than 7 days ago, when the person opens its link, then the link no longer works and they do not join.
- Given a cancelled invitation, when the person opens its link, then they do not join.
- Given a household that already has 6 people, when someone opens a valid link, then they do not join, because of rule 7.
- Given a person who already belongs to another household, when they open a valid link, then they do not join, because of rule 8. When this is checked is out of scope.
- Given an owner who is the only person in the household, when they leave, then rule 6 does not stop them. What happens to the household afterwards is out of scope.

## Out of scope

All confirmed by the user as "out of scope for now":

- Changing a person's access or role, and roles other than owner and member.
- The explicit acceptance step of an invitation: opening a valid link is enough to join.
- How the handover of ownership works (immediate or needing acceptance).
- What happens to menu entries and shopping list items of a person who leaves. Only their recipes are defined.
- Whether pending invitations count toward the limit of 6.
- When it is checked that an address already belongs to another household.
- Who can use an invitation link (only the invited address or anyone who has it) and how many times a link can be used. The user rejected the proposal to tie a link to one person.
- Whether a new person must create an account or sign in to use the link.
- What happens to the data of a person's previous household.
- What happens to the household when the only owner leaves.

## Confirmed decisions

- Rules 1 to 8 above, as the user stated them across the two rounds.
- The handover of ownership is part of this story; only its mechanism is out of scope.
- Option A for joining: a person who opens a valid link joins the household (rule 9). The success criterion is that a new person can join with a single link.
- A lone owner is not blocked by rule 6, as a consequence of how the rule is written.

## Pending proposals

None.

## Open questions

None.

## Dependencies

The sibling items on shared recipes, menu and list depend on knowing who the household members are.
