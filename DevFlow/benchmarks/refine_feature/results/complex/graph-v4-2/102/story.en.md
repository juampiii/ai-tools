# Invite people to the household and manage their access

**Work item:** #102
**Status:** Ready for technical planning

## User story
As the owner of a household, I want to invite people to the household, remove them, and let members leave, so that the people who live together can work on the same recipes, menu and shopping list, and the household can change members without losing recipes.

## Context and problem
Epic #33, "Shared household meal planning and shopping", aims for the people who live together to work on the same recipes, menu and shopping list. Today the household has exactly two people (the owner and their partner), who speak Spanish. The app has no way to add or remove anyone. The feature is achieved when a new person can join with a single link and the household can change members without losing recipes.

## Business rules
- Only the owner can invite new people to the household. Other members cannot.
- Only two roles exist: owner and member. Both see the same content, and the owner has no extra powers over that content.
- Managing access means:
  - inviting people (owner only),
  - removing people (owner only),
  - each person being able to leave the household whenever they want.
- A person invited to the household can access the household's recipe book, weekly menu and shopping list, like the rest of the members.
- A household has at most 6 people, counting the owner.
- An invitation link expires after 7 days.
- The owner can cancel an invitation while it has not been accepted.
- A person can belong to only one household at a time.
- An invitation for an address that already belongs to another household is rejected with a clear message.
- When a person leaves or is removed, the recipes they created stay in the household, and the person loses access immediately.
- The owner cannot leave while there are other members. They must first transfer ownership to another member.
- Only the owner can transfer ownership to another member of the household. When the transfer is completed, the former owner becomes a member.

## Acceptance criteria
### Happy path
- Given I am the owner and the household has fewer than 6 people, when I invite a person, then a single invitation link is created that expires after 7 days.
- Given a valid invitation link and an address that does not belong to another household, when the invited person opens the link and joins, then they become a member and can access the household's recipe book, weekly menu and shopping list.
- Given I am the owner and an invitation has not been accepted, when I cancel it, then the invitation is cancelled.
- Given I am the owner and a member belongs to the household, when I remove them, then they lose access immediately and the recipes they created stay in the household.
- Given I am a member, when I leave the household, then I lose access immediately and the recipes I created stay in the household.
- Given I am the owner and the household has other members, when I transfer ownership to another member and the transfer is completed, then that member becomes the owner and I become a member.
- Given the household has changed members, when the members open the recipe book, then the recipes of people who left or were removed are still there.

### Errors
- Given I am a member but not the owner, when I try to invite or remove a person, then it is not allowed.
- Given I am a member but not the owner, when I try to transfer ownership, then it is not allowed.
- Given an invitation is for an address that already belongs to another household, when it is used, then it is rejected with a clear message.
- Given I am the owner and the household has other members, when I try to leave, then I cannot, and I must first transfer ownership to another member.

### Edge cases
- Given the household has the two people it has today, when the owner invites more people, then the household can grow up to 6 people, counting the owner.
- Given an invitation link was created 7 days ago, when it is opened after it expires, then it is no longer valid.
- Given a person already belongs to a household, when they are invited to another one, then they cannot belong to both at the same time.
- Given a person leaves or is removed, when that happens, then access ends immediately, not at a later time.

## Out of scope
- Access levels other than owner and member.
- Changing the access level of a person already in the household.
- Whether an invitation link can be used by one person or by several.
- Resending or replacing an invitation.
- Inviting again a person who left or was removed from the household.
- What happens to menus and shopping lists created by a person who leaves or is removed, and whether that person takes any copy.
- Closing the household.
- Whether the invited person needs a prior account or can create one when opening the link.
- The case of someone who is already a member of this same household opening the link.
- The main benefit sought by this story.
- What a person sees when opening an expired, already used, cancelled or invalid link, or opening a link when the household already has 6 people.
- What the owner sees when trying to invite someone while the household already has 6 people.
- Whether pending invitations count toward the limit of 6 people, and what happens when several are accepted.
- Whether the member must accept an ownership transfer for it to be completed or it applies directly, and what happens if they do not respond or reject it.

## Confirmed decisions
- Only the owner can invite new people to the household. Other members cannot.
- For now only the roles of owner and member exist. Other access levels are out of scope. Both see the same content and the owner has no more powers over it.
- Managing access includes inviting and removing people, which only the owner can do, and each person being able to leave the household whenever they want. Changing the access level of a person already included is out of scope for now.
- The feature is achieved when a new person can join with a single link and the household can change members without losing recipes.
- The invited person accesses the household's recipe book, weekly menu and shopping list, like the rest of the members.
- The limit is 6 people per household, counting the owner. Today there are two, but the household can grow to 6.
- The link expires after 7 days. The owner can cancel it while it has not been accepted. Out of scope for now: whether one or several people can use it.
- The owner can cancel a pending invitation. Out of scope for now: resending or replacing an invitation, and inviting again a person who left or was removed from the household.
- The recipes a person created stay in the household. The person loses access immediately on leaving or removal. Out of scope for now: what happens to menus and lists, and whether the person takes any copy.
- The owner cannot leave while there are other members. They must first transfer ownership to another member. Out of scope for now: closing the household.
- A person can belong to only one household at a time. Out of scope for now: whether the invited person needs a prior account or can create one when opening the link.
- If the invitation is for an address that already belongs to another household, it is rejected with a clear message. Out of scope for now: the case of someone who is already a member of this same household.
- Only the owner can transfer ownership to another member of the household. When the transfer is completed, the former owner becomes a member.
