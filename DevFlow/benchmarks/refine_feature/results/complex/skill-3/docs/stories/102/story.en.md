# Invite people to the household and manage their access

**Work item:** #102 (no link available; parent epic #33, "Shared household meal planning and shopping")
**Status:** Needs refinement

## User story

As the owner of a household, I want to invite people to my household and manage their access, so that the people who live with me work on the same recipes, menu and shopping list.

## Context and problem

- Source: work item #102. It has only the title; there is no description.
- Source: epic #33. Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The goal of the epic is that the people who live together work on the same recipes, menu and list.
- Source: epic #33. Today the household has exactly two people and the app has no way to add or remove anyone.
- Problem: the household cannot change. Nobody can be added, and nobody can be removed.
- Neighbouring items, by title only: "Shared recipe book", "Plan the weekly menu", "Generate a shopping list from the weekly menu", "Manage the household shopping list". This story covers who is in the household and what they may do. It does not cover the recipes, the menu or the list themselves.

## Business rules

1. There are two kinds of people in a household: the owner and members.
2. Only the owner can invite people and remove members.
3. Every member has the same access as the owner to recipes, menu and shopping list. Only the owner manages the people.
4. An invitation is sent to an email address and contains a link. It expires after 7 days.
5. Opening a valid link is enough to join the household. There is no separate acceptance step.
6. The owner can cancel an invitation that has not been used yet.
7. An expired or cancelled invitation link cannot be used to join the household.
8. A member can leave the household whenever they want. The recipes they created stay in the household.
9. The owner cannot leave while the household has other members. They must first hand the ownership to another member.
10. When the owner hands over ownership, the former owner becomes a member and the new owner has all the owner's powers.
11. A removed or departed person loses access to everything immediately.
12. A household has at most 6 people, owner included.
13. A person can belong to only one household at a time. An invitation for an address that already belongs to another household is rejected with a clear message.

## Acceptance criteria

Draft, based on the confirmed rules. The behaviour of invitations when the household is close to the limit is missing until question 1 is answered.

### Happy path

- Given I am the owner and the household has fewer than 6 people, when I invite an email address, then that address receives an invitation with a link.
- Given a valid invitation link, when the invited person opens it, then they join the household and can work on its recipes, menu and shopping list.
- Given I am the owner and the household has other members, when I remove a member, then that person loses access to everything immediately.
- Given I am a member, when I leave the household, then I lose access to everything immediately and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I hand the ownership to a member, then that member becomes the owner and I become a member.
- Given I am the owner and an invitation has not been used yet, when I cancel it, then its link can no longer be used to join.

### Errors

- Given an invitation older than 7 days, when someone opens its link, then they do not join the household.
- Given a cancelled invitation, when someone opens its link, then they do not join the household.
- Given an email address that already belongs to another household, when the owner invites it, then the invitation is rejected with a clear message.
- Given I am a member, when I try to invite or remove someone, then I cannot.

### Edge cases

- Given I am the owner and the household has other members, when I try to leave without handing over ownership, then I cannot leave.
- Given the household has 6 people, when someone opens a valid link, then they do not join the household.

## Out of scope

- Notifications.
- Audit history.
- Roles beyond owner and member.
- Creating an account from an invitation, and what an invited person without an account does.
- That the invitation and the screens are in Spanish.
- The exact messages for an expired or cancelled invitation link, and for an address that is already a member or already invited.
- A confirmation step before removing a member.

## Confirmed decisions

- Only the owner manages people.
- Owner and member access levels, with full access to recipes, menu and list for every member.
- Invitation by email with a link, expiring after 7 days; the owner can cancel an unused invitation. Expired or cancelled links cannot be used to join.
- Opening a valid link is enough to join; no separate acceptance step (round 4).
- A member can leave at any time and their recipes stay. The owner must hand over ownership before leaving. Anyone who leaves or is removed loses access immediately.
- On handover, the former owner becomes a member.
- Maximum of 6 people per household, owner included.
- One household per person; an invitation to an address that already belongs to another household is rejected with a clear message.
- Success of the story: a new person can join with one link, and the household can change without losing recipes.
- Out of scope for now: notifications, audit history, roles beyond owner and member, Spanish language, account creation, exact error messages, a removal confirmation.

## Pending proposals

Round 5. **Pending confirmation.** A reply of "ok" confirms only this proposal.

1. **What stays.** This story guarantees only that the recipes of a person who leaves or is removed stay in the household. Menu entries and shopping list items belong to the sibling items. Your last reply restated the rule about recipes, so I read it as agreeing, but I did not count it as an "ok". It does not block closing if you accept it.

## Open questions

1. **Blocks closing.** Do pending invitations count toward the limit of 6? For example, with 5 people and one pending invitation, can the owner send a second invitation? Your reply restated the limit but did not say. I propose that they count, so the owner cannot invite anyone if members plus pending invitations already reach 6. This is **pending confirmation**; reply "ok" or give the opposite rule.
