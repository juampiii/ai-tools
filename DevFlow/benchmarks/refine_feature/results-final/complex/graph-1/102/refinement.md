# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 5

## Confirmed decisions

- ¿Quién puede invitar a personas nuevas al hogar: solo la persona propietaria, o también cualquier otra integrante como la pareja? -> Only the owner can invite people and remove members. The person who created the household is its owner; everyone else is a member. (round 1)
- ¿Qué roles habrá en el hogar y qué podrá hacer cada uno con las recetas, el menú y la lista de la compra? Por ejemplo, ¿habrá integrantes que solo puedan ver y otros que también puedan editar? -> There are two roles: owner and member. Members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content. Notifications, audit history and any roles beyond owner and member are out of scope for now. (round 1)
- ¿Qué significa exactamente «gestionar su acceso»? ¿Incluye quitar a una persona del hogar, cambiar lo que puede hacer, o ambas cosas? ¿Quién puede hacerlo? -> Managing access includes removing members and inviting people, and only the owner can do both. A member can leave the household whenever they want; the recipes they created stay in the household. The owner cannot leave while the household has other members and must first hand ownership to another member. A removed or departed person loses access to everything immediately. Notifications, audit history and roles beyond owner and member are out of scope for now. (round 1)
- ¿Cuál es el beneficio principal que se busca con esta funcionalidad? -> Members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content. The main benefit is that a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Cómo sabremos desde el negocio que la funcionalidad cumple su propósito? ¿Qué debería poder comprobar una persona invitada y quien la invita para dar la historia por buena? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Se pasa de dos personas a un número mayor de integrantes? Si es así, ¿hay un máximo? ¿Y la persona invitada accede a todo el contenido compartido del hogar (recetas, menú y lista)? -> A household can have at most 6 people, owner included. Members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content. Notifications, audit history and roles beyond owner and member are out of scope for now. (round 1)
- ¿Cómo funciona el enlace de invitación? ¿Cuánto tiempo es válido, lo puede usar una sola persona o varias, y puede una persona pertenecer a más de un hogar a la vez? -> La invitación se envía a una dirección de correo electrónico e incluye un enlace. El enlace caduca a los 7 días. Una persona solo puede pertenecer a un hogar a la vez. (round 2)
- ¿Puede la persona propietaria anular una invitación que aún no se ha usado? ¿Qué pasa con el enlace cuando caduca, se usa o se anula? -> La invitación se envía a una dirección de correo electrónico e incluye un enlace que caduca a los 7 días. La persona propietaria puede anular una invitación que aún no ha sido aceptada. (round 2)
- ¿Cómo se identifica la persona invitada? ¿Necesita una cuenta previa o puede crearla al abrir el enlace? ¿Cómo pasa la pareja actual a ser integrante del hogar existente? -> La invitación se envía a una dirección de correo electrónico e incluye un enlace que caduca a los 7 días. Las personas integrantes y la propietaria ven las mismas recetas, el mismo menú y la misma lista de la compra; la propietaria no tiene poderes adicionales sobre el contenido. (round 2)
- ¿Qué ocurre si hay invitaciones pendientes cuando el hogar llega a 6 personas, si la persona invitada ya es integrante, o si una persona que se fue o fue quitada quiere volver a entrar? -> Nadie puede entrar al hogar si ya tiene 6 personas, la propietaria incluida. (round 2)
- ¿Qué ocurre si la propietaria invita a una dirección de correo que ya es integrante del hogar o que ya pertenece a otro hogar? -> Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. Una persona solo puede pertenecer a un hogar a la vez. (round 3)
- ¿Qué pasa con los elementos del menú y de la lista de la compra creados por una persona que se va o es quitada? -> Un integrante puede salir del hogar cuando quiera, y las recetas que creó se quedan en el hogar. Los integrantes y la propietaria ven las mismas recetas, el menú y la lista de la compra; la propietaria no tiene poderes adicionales sobre el contenido. (round 3)
- Cuando una persona se va o es quitada del hogar, ¿qué pasa con los elementos del menú y de la lista de la compra que añadió? ¿Se quedan en el hogar igual que las recetas? -> A member can leave the household whenever they want, and the recipes they created stay in the household. A removed or departed person loses access to everything immediately. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. (round 4)

## Out of scope (chosen by the user)

- ¿Qué debe ver la persona que abre un enlace caducado, anulado o ya usado, o que lo abre cuando el hogar ya tiene 6 personas? ¿Y qué ve la propietaria al intentar invitar con el hogar completo? (round 2)
- ¿Qué tiene que hacer la persona invitada para unirse al abrir el enlace: necesita ya una cuenta o puede crearla en ese momento? ¿Y cómo pasa la pareja actual a ser integrante del hogar existente? (round 3)
- ¿Qué ocurre si se invita dos veces a la misma dirección, y si una persona que se fue o fue quitada quiere volver a entrar? (round 3)
- Si la propietaria es la única persona del hogar y quiere irse, ¿qué pasa con el hogar y con sus recetas, menú y lista de la compra? (round 4)

## Pending proposals and open questions

None.
