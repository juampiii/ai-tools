# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As the owner of a household, I want to invite people to the household and remove members, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". In that epic, the people who live together keep recipes, plan the week's menu and obtain a shopping list from it. The household and the app are in Spanish. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. The feature succeeds when a new person can join with a single link and the household can change without losing recipes.

## Business rules
- The owner is the person who created the household. Everyone else is a member.
- Only the owner can invite people and remove members.
- The owner can cancel an invitation that has not been accepted yet.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- A household can have at most 6 people, including the owner.
- A person can belong to only one household at a time.
- An invitation for an address that already belongs to another household is rejected with a clear message.
- Invited people work on the same recipes, the same menu and the same shopping list as the rest of the household.
- The owner has no more powers over the content than members have.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- A removed or departed person loses access to everything immediately.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite an email address that does not belong to another household, then an invitation with a link is sent to that address.
- Given a person has a valid invitation link, when they open it and join, then they become a member of the household with a single link.
- Given a person has joined the household, when they work with recipes, the menu and the shopping list, then they see and work on the same ones as the rest of the household.
- Given I am the owner and an invitation has not been accepted yet, when I cancel it, then the invitation can no longer be used to join.
- Given I am the owner, when I remove a member, then that person loses access to everything immediately.
- Given I am a member, when I leave the household, then I lose access to everything immediately and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I hand the ownership to another member, then I can leave the household.

### Errors
- Given I am a member and not the owner, when I try to invite a person or remove a member, then I am not allowed to do it.
- Given an email address already belongs to another household, when the owner invites it, then the invitation is rejected with a clear message.
- Given an invitation was sent more than 7 days ago, when someone opens its link, then they cannot join the household with it.
- Given I am the owner and the household has other members, when I try to leave without handing over the ownership, then I cannot leave.
- Given the household already has 6 people, when the owner tries to add another person, then the person cannot be added.

### Edge cases
- Given a member is using the app, when the owner removes them, then they lose access immediately and cannot keep working with the household's recipes, menu or shopping list.
- Given a member created recipes and then leaves or is removed, when the household's recipes are viewed, then those recipes are still in the household.
- Given the owner has handed the ownership to another member, when the household is managed afterwards, then the new owner is the only person who can invite people and remove members.

## Out of scope
- Defining the main benefit sought with this feature.
- Whether an invited person needs a previous account or one is created on joining, and what data is asked to identify them.
- The message shown to someone who opens an expired, cancelled or already used link, who tries to join a household that already has 6 people, or the removed person who tries to enter.
- Whether pending invitations that have not been accepted count toward the maximum of 6 people.
- Whether an invitation link works only for the person the email was sent to or for anyone who opens it.
- What happens when two people accept the last free place at the same time.
- Inviting again an address that already has a pending invitation or is already a member of this household.
- What happens to the household and its content (recipes, menu and list) when the owner is the only person in the household and wants to leave.

## Confirmed decisions
- Only the owner, who created the household, can invite people and remove members. Everyone else is a member.
- The owner can cancel an invitation that was not accepted yet.
- Invited people work on the same recipes, the same menu and the same shopping list as the rest of the household. The owner has no more powers over the content.
- Success: a new person can join with a single link and the household can change without losing recipes.
- In scope: inviting people and removing members, only for the owner.
- A household can have at most 6 people, including the owner.
- Notifications, audit history and roles other than owner and member are out of scope for now.
- An invitation is sent to an email address and contains a link. It expires after 7 days.
- A person can belong to only one household at a time.
- Invitations for an address that already belongs to another household are rejected with a clear message.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- The owner cannot leave while the household has other members. They must first hand the ownership to another member.
- A removed or departed person loses access to everything immediately.
- A member removed while using the app loses access immediately and cannot keep working with the household's recipes, menu or list.

## Open questions
- When a person is removed or leaves the household, do the menus and shopping lists they created or edited stay in the household, just like their recipes? Does that person keep a copy of anything?
