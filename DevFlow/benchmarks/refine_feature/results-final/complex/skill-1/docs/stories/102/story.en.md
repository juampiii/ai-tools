# Invite people to the household and manage their access

**Work item:** #102 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As the household owner, I want to invite people to my household and manage their access, so that everyone who lives with me works on the same recipes, menu and shopping list.

## Context and problem

- From the tracker, work item #102: only the title, no description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The goal is that the people who live together work on the same recipes, menu and list.
  - Today the household has exactly two people and the app has no way to add or remove anyone.
- Sibling items, by title only: "Shared recipe book"; "Plan the weekly menu"; "Generate a shopping list from the weekly menu"; "Manage the household shopping list". This story covers who is in the household and what access they have, not what they do with recipes, menu or list.

## Business rules

1. Only the owner can invite people and remove members.
2. An invitation is sent to an email address and contains a link. It expires 7 days after it is sent.
3. The owner can cancel an invitation that has not been accepted yet.
4. There are two access levels only: owner and member. A member has the same access as the owner to the household's recipes, menu and shopping list. Only the owner manages people.
5. A household has at most 6 people, owner included.
6. A person belongs to only one household at a time. An invitation to an address that already belongs to another household is rejected with a clear message.
7. A member can leave the household whenever they want.
8. The owner cannot leave while the household has other members. They must first hand the ownership to another member.
9. A person who is removed or who leaves loses access to everything immediately.
10. The recipes a person created stay in the household when they are removed or leave.
11. The person who created the household is its owner. Everyone else is a member.
12. Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.

## Acceptance criteria

### Happy path

- Given I am the owner and the household has fewer than 6 people, when I invite an email address that belongs to no household, then an invitation with a link is sent to that address and it appears as pending.
- Given a pending invitation that has not expired, when the invited person follows the link and accepts, then they become a member with access to the household's recipes, menu and shopping list.
- Given a pending invitation, when I cancel it, then the link stops working.
- Given I am the owner, when I remove a member, then that person loses access immediately and the recipes they created remain in the household.
- Given I am a member, when I leave the household, then I lose access immediately and the recipes I created remain in the household.
- Given I am the owner and the household has other members, when I hand the ownership to a member and then leave, then the new owner manages the household and I no longer have access.

### Errors

- Given I invite an address that already belongs to another household, then the invitation is rejected with a clear message.
- Given I am a member, then I cannot invite, cancel invitations or remove people.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I cannot leave and I stay in the household as owner.
- Given an invitation older than 7 days or one that was cancelled, when the person follows the link, then they do not join.

### Edge cases

- Given the household already has 6 people, then a seventh person cannot join it.

## Out of scope

- Notifications.
- Audit history.
- Roles beyond owner and member.
- What happens to the menus and shopping list items of a person who is removed or leaves (only their recipes are defined to stay).
- Whether pending invitations count toward the 6-person limit, and what happens if the household is full when an invitation is accepted.
- How an invited person without an account gets one, and any rule about the account needed to accept.
- How the ownership handover works in detail (for example whether the chosen member must accept).
- What happens when inviting someone who is already a member or already has a pending invitation, and how an expired invitation is replaced.

## Confirmed decisions

- Only the owner invites and removes people; there are two access levels, owner and member, with members having the same access to recipes, menu and list.
- Invitation by email with a link that expires after 7 days, cancellable by the owner.
- Maximum of 6 people per household, owner included.
- A person belongs to one household only.
- Members can leave; the owner must hand over ownership before leaving. Handing over ownership is in scope, but its detailed mechanism is not.
- Immediate loss of access on removal or leaving; created recipes stay.
- The creator of the household is its owner; the owner has no extra powers over the content.
- The story wording was confirmed.
- The user closed the story and marked it ready, which leaves the exclusions above as out of scope for now.

## Pending proposals

None

## Open questions

None

## Dependencies

None identified. The sibling items depend on the household having members, but this story does not change their behavior.
