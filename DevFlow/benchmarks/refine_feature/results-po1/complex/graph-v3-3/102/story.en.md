# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the household owner, I want to invite people to the household and manage their access, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The goal of the epic is that the people who live together work on the same recipes, menu and list.

Today the household has exactly two people, and the app has no way to add or remove anyone. The work item description contains only the title.

## Business rules
- Only the owner can invite new people to the household and remove members. Other household members cannot.
- "Managing access" means only inviting and removing people, and only the owner can do it.
- The owner and the members see the same recipes, the same menu and the same shopping list. The owner has no extra powers over the content.
- An invitation is sent by email and contains a link. The link expires after 7 days.
- The owner can cancel an invitation that has not yet been accepted.
- Any member can leave the household whenever they want. Recipes they created stay in the household.
- If the household has other members, the owner must transfer ownership before they can leave.
- A household has a maximum of 6 people, including the owner.
- A person can belong to only one household at a time.
- An invitation to an email address that already belongs to another household is rejected with a clear message.
- A person who leaves or is removed loses access immediately, and no recipes are lost.

## Acceptance criteria
### Happy path
- Given I am the owner, when I invite a person by email, then that person receives a link by email.
- Given a person has a valid invitation link, when they open it, then they join the household with a single link.
- Given a person has joined the household, when they open the recipes, the menu and the shopping list, then they see the same ones as the owner.
- Given I am the owner and an invitation has not been accepted, when I cancel it, then it can no longer be used to join the household.
- Given I am the owner and the household has other members, when I remove a member, then that person loses access immediately and no recipes are lost.
- Given I am a member, when I leave the household, then I lose access immediately and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I transfer ownership to another member and then leave, then I leave the household and the new owner manages access.

### Errors
- Given I am a member but not the owner, when I try to invite someone or remove a member, then the action is not allowed.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership first, then I cannot leave.
- Given I am the owner, when I invite an email address that already belongs to another household, then the invitation is rejected with a clear message.
- Given an invitation link is more than 7 days old, when someone opens it, then they do not join the household.
- Given an invitation was cancelled, when someone opens its link, then they do not join the household.
- Given the household already has 6 people, when someone tries to join, then they do not join the household.

### Edge cases
- Given a person was removed or left the household, when anyone looks at the household recipes, then all recipes are still there, including those the person created.
- Given a person already belongs to a household, when they are invited to another one, then the invitation is rejected, because a person can belong to only one household at a time.

## Out of scope
- Whether members other than the owner can edit recipes, the menu or the shopping list (this is not defined yet).
- Changing roles or limiting what a person can do.
- Roles beyond owner and member.
- Notifications.
- Audit history.
- Who the invited people are (partner, relatives, flatmates or others) and which roles exist besides owner and partner.
- The concrete benefit the household expects from inviting and managing people.
- The message shown for each case: expired link, link already used, cancelled invitation, household that already has 6 people, and an owner who tries to leave without transferring ownership first.
- Whether the owner can send another invitation when the household has 6 people counting pending invitations, and whether pending invitations count toward the maximum of 6.
- What happens when the owner invites the same email twice: reject the second one, resend and replace the first, or allow both.
- What happens when the invitation link is opened by a person whose email differs from the invited one.
- What happens when the owner wants to leave while being the only person in the household.

## Confirmed decisions
- Only the owner can invite new people and remove members. The other household members cannot.
- The members and the owner see the same recipes, menu and shopping list. The owner has no extra powers over the content. Whether anyone can edit is not defined and is out of scope for now.
- "Managing access" includes only inviting and removing people, and only the owner can do it. Changing roles or limiting what a person can do is out of scope for now.
- The owner should be able to verify that a new person joins with a single link, that they see the same recipes, menu and shopping list, and that anyone who leaves or is removed loses access immediately, without losing recipes.
- In scope: inviting by email with a link that expires after 7 days; cancelling an invitation not yet accepted; removing members (owner only); leaving the household at any time (recipes created stay in the household); transferring ownership before the owner can leave if there are more members; a maximum of 6 people per household, including the owner; one household per person at a time, with invitations to an address that already belongs to another household rejected with a clear message. Out of scope for now: notifications, audit history, and roles beyond owner and member.
