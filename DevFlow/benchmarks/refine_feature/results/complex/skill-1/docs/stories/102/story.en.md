# Invite people to the household and manage their access

**Work item:** #102 (no link available; tracker not accessible in this run)
**Status:** Needs refinement

## User story

As a household owner, I want to invite people to my household and manage their access, so that the people who live together work on the same recipes, menu and shopping list.

(The role is confirmed through the decision that only the owner manages members. The final wording waits for the open questions.)

## Context and problem

From the epic #33, "Shared household meal planning and shopping" (tracker extract provided by the user):

- Two people (the owner and their partner) share one household and speak Spanish.
- They keep recipes, plan the week's menu and obtain a shopping list from it.
- The goal of the epic is that the people who live together work on the same recipes, menu and list.
- Today the household has exactly two people and the app has no way to add or remove anyone.

The work item #102 has only its title as description. The sibling items (titles only) are: "Shared recipe book", "Plan the weekly menu", "Generate a shopping list from the weekly menu" and "Manage the household shopping list". This story covers who belongs to the household and what access they have. What members do with recipes, menus and lists belongs to the siblings.

## Business rules

- Only the owner can invite people to the household and remove members.
- A household has at most 6 people, owner included.
- An invitation is sent to an email address and contains a link.
- An invitation expires after 7 days.
- The owner can cancel an invitation that has not been accepted yet.
- A person belongs to only one household at a time.
- An invitation to an address that already belongs to another household is rejected with a clear message.
- Members and the owner see and work on the same recipes, menu and shopping list. The owner has no extra powers over the content. "Access" means only being in or out of the household; there are no finer permission levels.
- A member can leave the household whenever they want.
- The recipes a member created stay in the household when they leave.
- A person who is removed or who leaves loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand the ownership over to another member.

## Acceptance criteria

Pending. They will be written once the open questions are resolved.

## Out of scope

- Notifications.
- Audit history.
- Roles beyond owner and member.
- Per-recipe or per-list permissions.
- Several households per person.
- Changing what members can do with recipes, menus and lists (it belongs to the sibling items).
- Declining an invitation. The invitation stays until it is accepted, cancelled or expired.

## Confirmed decisions

- Only the owner invites and removes people (round 1, answer 1; repeated in round 2).
- A household has at most 6 people, owner included (round 1; repeated in round 2).
- Invitation by email with a link, 7-day expiry, cancellable by the owner until accepted; one household per person; invitations to addresses that already belong to another household are rejected with a clear message (round 1; repeated in round 2).
- Same access for every member; managing access means only being in or out of the household; the owner has no extra powers over the content (rounds 1 and 2).
- A member can leave at any time; the recipes they created stay in the household; anyone removed or departed loses access immediately (round 1; repeated in round 2).
- The owner cannot leave while there are other members; they must hand over the ownership first (round 2).
- Notifications, audit history and roles beyond owner and member are out of scope for now (round 2). This also settles that the owner is not notified about invitations.
- Per-recipe or per-list permissions, several households per person and changes to what members do with the shared content are out of scope (round 3, "3. ok" on proposal 3).
- Declining an invitation is out of scope for now (round 3, "2. Out of scope for now" on the question about declining).

## Pending proposals

Round 4 (an "ok" confirms only these). Proposals 1 and 2 come from round 2 and proposal 3 from round 3. They are still unconfirmed, because the replies did not map to them.

1. **Menus and lists stay too:** the menus and shopping lists that a departed member created also stay in the household, like their recipes. The same applies when the owner removes someone, not only when they leave.
2. **Spanish invitation:** the invitation email and the page behind its link are in Spanish. (Basis: the epic says the people speak Spanish. This is an assumption.)
3. **Owner alone and owner removal:** the owner cannot be removed by anyone. If the owner is the only person in the household, they can leave, and the household stops existing. (Basis: only the owner removes members, and the owner leaves only after handing over. The case of an owner alone is an assumption.)

## Open questions

All of these block closing, because they change who can do what, the scope or the rules.

1. **Capacity and invitations.** Do pending invitations count toward the limit of 6? What happens if the household is full when the owner tries to invite, or when an invitation is accepted? (No basis, so there is no proposal.)
2. **Handover.** The rule is confirmed. Still open: can the owner hand the ownership to any member? Does it take effect at once, or must the member accept? Does the previous owner become a regular member?
3. **Coming back.** Can a person who left or was removed be invited again later, to the same or to another household?

Non-blocking, to solve in technical planning: none identified so far.

## Dependencies

Depends on the sibling items "Shared recipe book", "Plan the weekly menu", "Generate a shopping list from the weekly menu" and "Manage the household shopping list", which define what members share. To be confirmed with the user.
