# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso: solo la persona titular del hogar o también cualquier otro miembro? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. (round 1)
- ¿Qué tipo de personas se invitarán (por ejemplo pareja, familiares, compañeros de piso u otras) y tendrán todas el mismo nivel de acceso que la persona titular o habrá diferencias? -> The person who created the household is its owner. Everyone else is a member. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. (round 1)
- ¿Qué significa exactamente «gestionar su acceso»? Por ejemplo: ver quién pertenece al hogar, quitar a una persona, cambiar lo que puede hacer o cancelar una invitación pendiente. ¿Qué acciones debe poder hacer la persona que gestiona? -> Only the owner can invite people and remove members. The owner can cancel an invitation that was not accepted yet. Notifications, audit history and roles beyond owner and member are out of scope for now. (round 1)
- ¿Cómo sabrá el hogar que la funcionalidad funciona? ¿Qué debe poder verse o hacerse al terminar (por ejemplo, que una persona invitada entre al hogar y vea las recetas, el menú y la lista compartidos)? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué entra y qué no entra en esta historia? Por ejemplo: ¿incluye solo invitar y quitar personas, o también cambiar permisos? ¿Se mantiene el límite actual de dos personas o el hogar puede tener más miembros? -> Only the owner can invite people and remove members. A household can have at most 6 people, owner included. Notifications, audit history and roles beyond owner and member are out of scope for now. (round 1)
- ¿Qué beneficio busca el hogar con esta funcionalidad? -> Que las personas que viven juntas trabajen sobre las mismas recetas, el mismo menú y la misma lista de la compra, y que el hogar pueda cambiar de integrantes sin perder sus recetas. (round 2)
- Paso a paso, ¿cómo invita la persona titular a alguien y cómo se une la persona invitada? ¿Y cómo quita la titular a un miembro? -> Solo la persona titular puede invitar y quitar miembros. La invitación se envía a una dirección de correo electrónico y contiene un enlace; caduca a los 7 días. (round 3)
- ¿Cuánto tiempo es válida una invitación? ¿Un enlace sirve para una sola persona o para varias? ¿Puede la titular tener varias invitaciones pendientes a la vez y cuentan para el máximo de 6 personas? -> La invitación caduca a los 7 días. El hogar puede tener como máximo 6 personas, titular incluida. (round 3)
- ¿Qué pasa cuando una invitación caduca? ¿Puede un miembro salir voluntariamente del hogar? ¿Puede la titular dejar el hogar o transferir la titularidad a otra persona? -> La invitación se envía a un correo con un enlace y caduca a los 7 días. Un miembro puede salir del hogar cuando quiera y las recetas que creó se quedan en el hogar. La titular no puede irse mientras el hogar tenga otros miembros; antes debe ceder la titularidad a otro miembro. (round 3)
- Cuando se quita a un miembro, ¿qué pasa con las recetas, menús y listas que creó o editó, y pierde el acceso de inmediato aunque tenga la sesión abierta? Si la titular se va, ¿qué pasa con el hogar y sus contenidos? -> Las recetas que creó un miembro que se va se quedan en el hogar. Quien es quitado o se va pierde el acceso a todo de inmediato. La titular no puede irse mientras haya otros miembros; antes debe ceder la titularidad a otro miembro. (round 3)
- ¿Qué ocurre si la persona invitada ya pertenece a otro hogar? ¿Puede una persona estar en varios hogares a la vez? -> Una persona solo puede pertenecer a un hogar a la vez. Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. (round 3)

## Out of scope (chosen by the user)

- ¿Qué debe ver una persona que usa un enlace caducado, cancelado o ya usado, o que lo acepta cuando el hogar ya tiene 6 personas? ¿Y qué ve la titular si intenta invitar con el hogar lleno? (round 3)
- ¿Cómo se identifica la persona invitada al aceptar la invitación? ¿Necesita tener ya una cuenta o puede crearla al aceptar el enlace? (round 4)

## Pending proposals and open questions

None.
