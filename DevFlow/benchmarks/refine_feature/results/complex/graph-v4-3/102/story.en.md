# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As a household owner (the person who created the household), I want to invite people by email and remove members, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
The epic "Shared household meal planning and shopping" (#33) aims for the people who live together to work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), and the app has no way to add or remove anyone. This story lets the owner invite people and remove members. It also lets members leave the household.

The feature works if a new person can join with a single link, and if the household can change its members without losing recipes.

## Business rules
- There are two kinds of person in a household: owner and member.
- The owner is the person who created the household.
- Owners and members see the same recipes, menu and shopping list. The owner has no extra powers over the content.
- Only the owner can invite people and remove members.
- Members do not have the ability to invite or remove people.
- The owner invites a person by entering their email address. The person receives a link by email, and the link expires after 7 days.
- The owner can cancel an invitation as long as it has not been accepted.
- A person who joins gets access to the household's recipes, weekly menu and shopping list.
- A household has at most 6 people, including the owner.
- A person can belong to only one household at a time.
- When a member is removed, they lose access immediately. The recipes they created stay in the household.
- A member can leave the household whenever they want. The recipes they created stay in the household.
- The owner cannot leave while there are other members. Before leaving, the owner must transfer ownership to another member.

## Acceptance criteria
### Happy path
- Given I am the owner of a household, when I enter an email address to invite, then that person receives an email with a link that expires after 7 days.
- Given a person has received a valid invitation link, when they use it to join, then they become a member with access to the household's recipes, weekly menu and shopping list.
- Given I am the owner and an invitation has not been accepted, when I cancel it, then the invitation can no longer be used to join.
- Given I am the owner and the household has other members, when I remove a member, then that member loses access to the household immediately and the recipes they created stay in the household.
- Given I am a member, when I leave the household, then I no longer belong to it and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I transfer ownership to another member, then I can leave the household.

### Errors
- Given I am the owner and the email I enter already belongs to another household, when I send the invitation, then it is rejected with a clear message.
- Given an invited person already belongs to another household, when they try to join with the link, then the invitation is rejected with a clear message.
- Given I am a member and not the owner, when I try to invite people or remove members, then I cannot do it.
- Given I am the owner and the household has other members, when I try to leave without transferring ownership, then I cannot leave.

### Edge cases
- Given an invitation was sent 7 days ago and not accepted, when the person tries to use the link, then the link has expired and does not let them join.
- Given the household has 6 people, including the owner, then the household never exceeds 6 people.
- Given members join or are removed over time, then the household's recipes are not lost.

## Out of scope
- The benefit sought by bringing more people into the household.
- Changes to recipes, the menu and the shopping list.
- Moving the current two-person household to the new model (the current partner becoming a member automatically).
- Deleting the whole household.
- What a person sees when they open an expired, cancelled or already used link, or try to join a full household (6 people).
- What the owner sees when they try to invite to a full household or with an invalid email.
- The language and content of the invitation email.
- Notifying the owner when an invitation is accepted, and notifying a person when they are removed from the household.
- How ownership is transferred to another member. This includes whether the transfer is immediate or the chosen member must accept it, and whether the previous owner becomes a member.
- Other access levels beyond owner and member.
- Changing what each person can do.
- Whether an invited person needs an existing account to join.
- The step-by-step process for removing a member.
- Inviting an email that is already invited or already a member.
- Whether pending invitations count toward the limit of 6 people, and the maximum number of pending invitations.
- Resending or renewing an invitation.
- What happens to menus and lists that a removed member created or edited, and whether they keep any copy.
- What happens if the link is opened by someone other than the invited email.
- What happens if the household reaches 6 people while invitations are pending.

## Confirmed decisions
- Only the owner (who created the household) can invite people and remove members. The rest are members and do not have that ability.
- There are two kinds of person: owner and member. Both see the same recipes, menu and shopping list, and the owner has no extra powers over the content. Other access levels are out of scope for now.
- "Managing access" means inviting people, who receive a link by email that expires after 7 days, and removing members. The owner can also cancel an invitation that has not been accepted. Changing what each person can do is out of scope for now.
- The feature is known to work if a new person can join with a single link and the household can change members without losing recipes.
- A person who joins gets access to the household's recipes, weekly menu and shopping list.
- The limit is 6 people, including the owner.
- The owner invites by entering an email, and the person receives a link that expires after 7 days. Only the owner can remove members. Out of scope for now: whether the invited person needs an existing account to join, and the step-by-step process for removing a member.
- A person can belong to only one household at a time. If the email already belongs to another household, the invitation is rejected with a clear message. Out of scope for now: inviting an email that is already invited or already a member, whether pending invitations count toward the limit of 6, and the maximum number of pending invitations.
- An invitation expires after 7 days, and the owner can cancel it as long as it has not been accepted. A member can leave the household whenever they want, and the recipes they created stay in the household. The owner cannot leave while there are other members and must first transfer ownership to another member. Out of scope for now: resending or renewing an invitation.
- When a member is removed, they lose access immediately. The recipes they created stay in the household. Out of scope for now: what happens to menus and lists they created or edited, and whether they keep any copy.
- If the invited person already belongs to another household, the invitation is rejected with a clear message. Out of scope for now: what happens if the link is opened by someone other than the invited email, and what happens if the household reaches 6 people with invitations pending.
