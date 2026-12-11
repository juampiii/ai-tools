# Invite people to the household and manage their access

**Work item:** #102 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As the owner of a household, I want to invite people to it, remove members and hand over the ownership, so that a new person can join with one link and the household can change without losing recipes.

## Context and problem

- From the work item #102: only the title, no description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The goal of the epic is that the people who live together work on the same recipes, menu and list.
  - Today the household has exactly two people and the app has no way to add or remove anyone.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu"; "Generate a shopping list from the weekly menu"; "Manage the household shopping list". This story covers who belongs to the household and who controls that. The content itself belongs to the siblings.
- Success, as stated by the user: a new person can join with one link, and the household can change without losing recipes.

## Business rules

- Only the owner can invite people to the household and remove members.
- A household has at most 6 people, owner included.
- A person belongs to only one household at a time.
- An invitation is sent to an email address and contains a link. It expires 7 days after it is sent.
- The owner can cancel an invitation that has not been accepted.
- An invitation to an email address that already belongs to another household is rejected with a clear message.
- Any member can leave the household whenever they want.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.
- The recipes a member created stay in the household when that member leaves or is removed.
- A removed or departed person loses access to everything in the household immediately.
- Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.

## Acceptance criteria

Drafted from confirmed decisions only. More will follow once the open questions are answered.

### Happy path

- Given the owner of a household with fewer than 6 people, when they invite an email address that belongs to no household, then an invitation with a link is sent to that address.
- Given an invitation that has not expired or been cancelled, when the invited person opens the link and joins, then they become a member of the household and see the same recipes, menu and shopping list as the others.
- Given a household with members, when the owner removes a member, then that person immediately loses access to everything in the household.
- Given a member who is not the owner, when they leave the household, then they immediately lose access and the recipes they created remain in the household.
- Given an invitation that has not been accepted, when the owner cancels it, then the link no longer lets anyone join.
- Given an owner and at least one other member, when the owner hands the ownership to another member, then that member becomes the owner and the household keeps all its recipes.

### Errors

- Given the owner invites an email address that already belongs to another household, then the invitation is rejected and a clear message explains why.
- Given an invitation older than 7 days, when the person opens the link, then they cannot join and are told the invitation expired.
- Given a member who is not the owner, when they try to invite or remove someone, then they cannot.
- Given an owner in a household with other members, when they try to leave, then they cannot and are told to hand over the ownership first.

### Edge cases

- Given a household with 6 people, when the owner tries to invite another address, then the invitation is not sent and the owner is told the household is full.

## Out of scope

- Notifications.
- Audit history.
- Roles beyond owner and member.
- Whether an invitation that has not been accepted takes one of the 6 places. The limit of 6 is about the people who already belong to the household.
- What happens to the menu and the shopping list when someone leaves or is removed, and whether a former member can be invited again. (The recipes they created stay, which is confirmed.)

## Confirmed decisions

- The person who created the household is its owner. Everyone else is a member.
- Not defining pending invitations against the limit, or the menu, shopping list and re-invitation after leaving, was left out of scope for now.
- Only the owner invites and removes people.
- Maximum 6 people per household, owner included. A person belongs to only one household at a time.
- Managing access means: invite, cancel an unaccepted invitation, remove a member (owner), and leave the household (any member).
- Invitations go to an email address, contain a link and expire after 7 days. An address that already belongs to another household is rejected with a clear message.
- A member can leave whenever they want. Their recipes stay in the household. A removed or departed person loses access immediately.
- The owner cannot leave while there are other members; they hand over the ownership first. This replaces my earlier proposal that the owner never changes, so changing the owner is in scope.
- Owner and members see the same recipes, menu and shopping list. The owner has no extra powers over the content.

## Pending proposals

Round 4 (an "ok" confirms only these):

1. **How the invited person joins.** They open the link and confirm they want to join. If they do not yet have an account, they can create one as part of joining. If, when they open the link, their address already belongs to another household, they cannot join and see the same clear message.
2. **Handing over the ownership.** The owner picks any current member. It takes effect at once, without the member having to accept. The former owner becomes a regular member and can then leave. There is one owner at all times.
3. **Content is out of scope here.** What recipes, menu and lists contain and how they are edited belongs to the sibling stories.

## Open questions

All of them block closing, because each can change who can do what, the scope or the rules.

1. **Joining.** Does the invited person have to confirm, and can someone without an account join? "One link" suggests no extra steps; I need to know what is acceptable. What if they join another household after being invited? (Proposal 1)
2. **Handing over the ownership.** Who can receive it, does it need acceptance, and what is the former owner afterwards? (Proposal 2)
3. **The owner alone, and the person who leaves.** Can the owner leave a household where nobody else remains, and what happens to the household and its recipes? After someone leaves or is removed, do they have no household, or one of their own? (No proposal: no basis.)

Closed in round 4 as out of scope for now: pending invitations against the limit, and the menu, shopping list and re-invitation after leaving.

## Dependencies

- The sibling stories about the recipe book, the weekly menu and the shopping lists depend on who belongs to the household. What is decided here about leaving and removal affects what they show.
