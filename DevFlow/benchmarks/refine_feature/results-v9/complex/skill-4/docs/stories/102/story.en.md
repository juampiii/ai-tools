# Invite people to the household and manage their access

**Work item:** #102 (no link available; tracker not accessible in this run)
**Status:** Needs refinement

## User story

As the owner of a household, I want to invite people to my household and manage their access, so that everyone who lives with me works on the same recipes, menu and shopping list.

## Context and problem

- From the epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The goal of the epic is that the people who live together work on the same recipes, menu and list.
- From the epic: today the household has exactly two people and the app has no way to add or remove anyone.
- From the work item #102: description contains only the title.
- Sibling items (titles only, so this story does not overlap): "Shared recipe book"; "Plan the weekly menu"; "Generate a shopping list from the weekly menu"; "Manage the household shopping list".

## Business rules

1. Only the owner can invite people, cancel invitations and remove members.
2. An invitation is sent to an email address and contains a link. It expires after 7 days. The owner can cancel an invitation that has not been accepted yet.
3. There are two levels of access: owner and member. The owner manages people. Every other member has the same access to recipes, menu and shopping list as the owner. There is no read-only level.
4. A member can leave the household whenever they want. The recipes they created stay in the household.
5. A removed or departed person loses access to everything in the household immediately.
6. A person can belong to only one household at a time.
7. A household can have at most 6 people, owner included.
8. The owner cannot leave while the household has other members. They must first hand the ownership over to another member.
9. An invitation for an email address that already belongs to another household is rejected with a clear message.
10. Members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content.
11. If an invited person joins another household before accepting, they cannot accept and are told they must first leave their current household.

## Acceptance criteria

Drafted from the confirmed rules only. They will be completed when the open questions are closed.

### Happy path

- Given I am the owner and the household has fewer than 6 people, when I invite an email address, then an invitation with a link is sent to it and appears as pending.
- Given a person has a valid invitation, when they follow the link and accept, then they become a member and see the household's recipes, menu and shopping list.
- Given I am the owner and an invitation is still pending, when I cancel it, then its link no longer works.
- Given I am the owner, when I remove a member, then that person immediately loses access to everything in the household.
- Given I am a member, when I leave the household, then I immediately lose access, and the recipes I created remain in the household.
- Given I am the owner and the household has other members, when I hand the ownership over to a member and then leave, then the household continues with the new owner.

### Errors

- Given an invitation was sent more than 7 days ago, when the person follows the link, then they cannot join and are told the invitation has expired.
- Given an email address already belongs to another household, when the owner invites it, then the invitation is rejected with a clear message and nothing is sent.
- Given an invitation was cancelled, when the person follows the link, then they cannot join.
- Given I am not the owner, when I try to invite, cancel an invitation or remove someone, then I am not allowed.
- Given the household has 6 people, when the owner tries to invite someone, then they are told the household is full.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I am told I must first hand it over.

### Edge cases

- Given a person was invited and then joined another household before accepting, when they follow the link, then they cannot join and are told they must first leave their current household.

## Out of scope

Confirmed (round 4): creating a new account from the invitation link is out of scope for now (the user answered "out of scope for now" to the accounts question).
Confirmed (round 3): notifications, audit history, and roles beyond owner and member are out of scope for now.
Proposed (pending, see proposal 4): deleting a household, and the permissions inside each recipe, menu or list (covered by the sibling items).

## Confirmed decisions

- Round 1, owner-only management: only the owner can invite and remove people (proposal 1, "ok").
- Round 1, invitations: by email with a link, 7-day expiry, cancellable by the owner (user's own wording).
- Round 1, access levels: owner and member only, members have the same access to content as the owner (proposal 3, "ok").
- Round 1, leaving: a member can leave any time; the recipes they created stay; removed or departed people lose access immediately.
- Round 1, limits: one household per person, at most 6 people including the owner, and the owner must hand over ownership before leaving a household that has other members.
- Ownership handover is therefore part of this story (it was proposed as out of scope and the user's answer needs it).
- Round 2, an invitation to an address that already belongs to another household is rejected at the moment the owner sends it, with a clear message (user's wording; replaces the earlier proposal to reject at acceptance).
- Round 5, an invitee who joined another household before accepting cannot accept and must first leave it (proposal "ok").
- Round 5, the user asked to close the story and mark it ready. It was not marked ready because four blocking decisions are still unconfirmed (see Open questions); the repeated statements in the reply did not answer them.
- Round 4, creating an account from the invitation link is out of scope for now. The user repeated the same five statements as in round 3, so no other rule changed.
- Round 3, out of scope for now: notifications, audit history, and roles beyond owner and member.
- Round 3, members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content.
- Round 3, the user restated the one-household, 6-person and owner-handover rules again; unchanged. Round 3 proposals 1 to 5 were not answered, so they remain pending.
- Round 2, the user restated the one-household, 6-person, owner-handover and leaving rules; they were already confirmed and are unchanged.

## Pending proposals

Round 3, still pending confirmation:

1. **Address without an account:** since creating an account from the invitation is out of scope, inviting an address that has no account is rejected with a clear message. Please confirm or correct.
2. **Limit and invitations:** pending invitations do not count toward the 6 people. The limit is checked when the owner invites and again on acceptance; if the household is full then, the person cannot join. Inviting an address that already has a pending invitation replaces the previous one (the old link stops working).
3. **Ownership handover:** the owner picks any current member, the change is immediate and needs no acceptance, the previous owner becomes a regular member, and there is always exactly one owner.
4. **Content of a person who leaves:** menu entries and shopping list items they created also stay in the household, like their recipes. Out of scope: deleting a household, and the permissions inside content.

## Open questions

All blocking, because each can change who can do what, the scope or the rules:

1. May the owner invite an address that has no account, or is it rejected (proposal 1)?
2. Do pending invitations count toward the limit of 6, and what happens when the household is full on acceptance (proposal 2)?
3. How does the ownership handover work (proposal 3)?
4. Do menu entries and list items of a departed person also stay (proposal 4)?

## Dependencies

Depends on how the sibling items define shared content (recipes, menu, list) once the household can have up to 6 people.
