# Invite people to the household and manage their access

**Work item:** #102 (no link available; tracker not accessible in this run)
**Status:** Ready for technical planning

## User story

As the owner of a household, I want to invite people to join it and manage their access, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem

- From epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The goal of the epic is that the people who live together work on the same recipes, menu and list.
- From epic #33: today the household has exactly two people and the app has no way to add or remove anyone.
- From the work item: only the title, "Invite people to the household and manage their access". There is no description.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu"; "Generate a shopping list from the weekly menu"; "Manage the household shopping list". This story covers who belongs to the household and what they can do there. What members do with recipes, menu and list belongs to the siblings.

## Business rules

1. Only the owner can invite people to the household and remove members. Other members cannot.
2. The owner invites a person by sending an invitation to an email address. The invitation contains a link. The person becomes a member only after accepting it through that link.
3. An invitation expires 7 days after it is sent. The owner can also cancel an invitation that has not been accepted. An expired or cancelled invitation can no longer be accepted.
4. An invitation for an email address that already belongs to another household is rejected with a clear message.
5. All members, owner included, see the same recipes, menu and shopping list. The owner has no extra powers over that content. The owner's extra powers are only inviting people, removing members and handing over ownership.
6. There are no permission levels besides owner and member. Managing access means removing a member and cancelling pending invitations.
7. A removed person can no longer see or change anything of the household.
8. A member can leave the household whenever they want. The recipes they created stay in the household.
9. The owner cannot leave while the household has other members. They must first hand the ownership to another member.
10. A person belongs to only one household at a time.
11. A household has at most 6 people, owner included.

## Acceptance criteria

### Happy path

- Given I am the owner and the household has room, when I invite an email address, then that address receives an invitation with a link and I see the invitation as pending.
- Given a person has a pending invitation and does not belong to any household, when they follow the link within 7 days and accept, then they become a member and see the household's recipes, menu and shopping list.
- Given I am the owner and an invitation is pending, when I cancel it, then it can no longer be accepted.
- Given I am the owner, when I remove a member, then they can no longer see or change anything of the household.
- Given I am a member who is not the owner, when I leave, then I no longer see the household and the recipes I created are still in it.
- Given I am the owner and the household has other members, when I hand the ownership to another member, then that member becomes the owner and I can leave.

### Errors

- Given I am a member who is not the owner, when I try to invite or remove someone, then it is not allowed.
- Given the household already has 6 people, when the owner tries to invite someone else, then the invitation is not sent and the owner is told that the limit is reached.
- Given the email address already belongs to another household, when the owner invites it, then the invitation is rejected with a clear message.
- Given an invitation was sent more than 7 days ago, when the person follows the link, then they cannot join and are told that the invitation expired.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I cannot leave and I am told to hand it over first.

### Edge cases

- Given a member who left created recipes, then those recipes remain in the household and are visible to everyone in it.
- Given the household has 6 people, when someone with a pending invitation tries to accept, then they cannot join, because the household never exceeds 6 people.

## Out of scope

- How recipes, the menu or the shopping list work. The sibling items cover them.
- Permission levels beyond owner and member.
- What the owner can do when they are the only person in the household and want to leave (for example closing the household). Out of scope for now.
- What happens to the menu entries and shopping list items of a member who leaves, and to everything created by a member the owner removed. Only the recipes of a member who leaves are decided (they stay). Out of scope for now.
- Whether pending invitations count toward the limit of 6. The limit applies to the people in the household. Out of scope for now.
- Extra rules for the handover of ownership beyond choosing another member of the household (for example whether the new owner must accept it). Out of scope for now.

## Confirmed decisions

- Only the owner invites and removes people.
- Joining is by an invitation sent to an email address, with a link the person accepts; it expires after 7 days; the owner can cancel pending ones.
- Invitations for an address that already belongs to another household are rejected with a clear message (this replaces the earlier proposal to reject only on acceptance).
- Same access for all members; the owner has no extra powers over the content; "manage access" means removing members and cancelling invitations.
- A member can leave at any time and their recipes stay; the owner must hand over ownership before leaving if there are other members.
- One household per person; at most 6 people per household, owner included.
- The owner leaving when alone in the household is out of scope for now.
- Handing over the ownership to another member is part of this story (the earlier "out of scope" reply is resolved in favor of rule 9). Only the extra details of the handover are left out of scope.
- Menu entries, list items and removed members' content, and whether pending invitations count toward the limit, are out of scope for now.

## Pending proposals

None.

## Open questions

None.
