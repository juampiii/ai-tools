# Invite people to the household and manage their access

**Work item:** #102
**Status:** Needs refinement

## User story
As a household owner, I want to invite people to the household by email and manage their access, so that the people who live together work on the same recipes, menu and shopping list.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". In that epic, people who share a household keep recipes, plan the week's menu and get a shopping list from it. They speak Spanish.

Today the household has exactly two people (the owner and their partner). The app has no way to add or remove anyone. The household needs to be able to change who is in it without losing recipes.

Success means a new person can join with one link, and the household can change (members join or leave) without losing recipes.

## Business rules
- There are two roles: owner (the person who created the household) and member.
- Only the owner can invite people and remove members.
- Only the owner can cancel invitations that have not yet been accepted.
- Owner and members see the same recipes, menu and shopping list. The owner has no extra powers over content.
- An invitation is sent to an email address and contains a link. The link expires after 7 days.
- An invitation can be pending, accepted, cancelled or expired. Once 7 days pass, a pending invitation becomes expired.
- A household can have at most 6 people, owner included.
- A person can belong to only one household at a time.
- An invitation for an address that already belongs to another household is rejected with a clear message.
- A member can leave the household whenever they want.
- The owner cannot leave while the household has other members. They must first transfer ownership to another member.
- A removed or departed person loses access to everything immediately.
- The recipes a person created stay in the household when they leave or are removed.
- An invited person has access to the household's recipe book, weekly menu and shopping list.

## Acceptance criteria
### Happy path
- Given the owner of a household with fewer than 6 people, when they invite an email address that belongs to no household, then an invitation with a link that expires in 7 days is sent to that address and shown as pending.
- Given a pending invitation, when the invited person opens the link and accepts within 7 days, then they join the household and can see its recipe book, weekly menu and shopping list.
- Given a pending invitation, when the owner cancels it, then the invitation is shown as cancelled.
- Given a household with other members, when the owner removes a member, then that person loses access to the household's recipes, menu and shopping list immediately.
- Given a member of a household, when they leave, then they lose access to everything immediately and the recipes they created stay in the household.
- Given an owner of a household with other members, when they transfer ownership to another member, then that member becomes the owner and the former owner becomes a member.
- Given the household changes because members join or leave, when anyone checks the recipe book, then no recipes have been lost.

### Errors
- Given the owner invites an email address that already belongs to another household, when they send the invitation, then it is rejected with a clear message.
- Given a household that already has 6 people, when the owner tries to invite another person, then the household does not go above 6 people.
- Given a member who is not the owner, when they try to invite someone, remove a member or cancel an invitation, then the action is not allowed.
- Given an owner of a household with other members, when they try to leave, then they cannot until they have transferred ownership to another member.

### Edge cases
- Given a pending invitation, when 7 days pass, then it becomes expired.
- Given a member who created recipes, when they are removed or leave, then those recipes remain in the household.

## Out of scope
- The benefit sought with this story.
- Whether the invited person must create an account or identify themselves to join, and how it is checked that they are the right person.
- What happens when two people accept at the same time and only one place is left, when an invitation is cancelled while the person is accepting it, or when someone is removed while using the app.
- The step-by-step way the invited person accepts the invitation, how the owner transfers ownership to another member, and whether that member must accept it.
- Whether more than one person can use an invitation link or only the person the email was sent to, and whether pending invitations count toward the maximum of 6 people.
- The language in which the invitation is presented to the invited person.
- Resending an invitation, creating a new one for someone whose invitation expired or was cancelled or for someone who was removed or left, and having several pending invitations for the same email at once.
- What happens to the menus and shopping list items a person created when they leave or are removed.
- What the invited person sees when they open an expired, cancelled or already used link, or when the household already has 6 people.
- Roles beyond owner and member.
- Changing permissions.
- Notifications.
- Audit history.

## Confirmed decisions
- Only the owner (the person who created the household) can invite people. Other members cannot invite.
- There are two roles: owner and member. Only the owner can invite people and remove members. Owner and members see the same recipes, menu and shopping list, and the owner has no extra powers over content.
- Only the owner can remove members and cancel invitations that were not yet accepted.
- The owner cannot leave while the household has other members. They must first transfer ownership to another member.
- A removed or departed person loses access to everything immediately.
- Success is: a new person can join with one link, and the household can change (members join or leave) without losing recipes.
- The household can have at most 6 people, owner included.
- The invited person accesses the household's recipe book, weekly menu and shopping list.
- The invitation is sent to an email address, contains a link and expires after 7 days.
- A person can belong to only one household at a time.
- If the invitation's address already belongs to another household, the invitation is rejected with a clear message.
- A member can leave the household whenever they want, and the recipes they created stay in the household.
- An invitation can be pending, accepted, cancelled or expired. The owner can cancel pending ones, and after 7 days the invitation becomes expired.

## Open questions
- Cuando una persona se va o es eliminada, ¿qué pasa con las recetas propias que ya tenía antes de unirse al hogar: se las lleva, se quedan en el hogar o se pierden? ¿Las recetas que aporta al unirse pasan a ser del hogar?
- ¿Qué mensaje debe ver la persona titular si intenta invitar a alguien cuando el hogar ya tiene 6 personas, o si el email ya pertenece a una persona miembro de este mismo hogar?
- Si la persona titular se queda sola (porque eliminó a los demás o se fueron), ¿el hogar sigue existiendo con sus recetas, menú y lista, y puede volver a invitar? Y si la persona titular está sola, ¿puede abandonar el hogar y qué pasa entonces con el hogar y su contenido?
