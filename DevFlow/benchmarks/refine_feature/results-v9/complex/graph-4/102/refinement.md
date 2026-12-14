# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y quién puede ser invitado? ¿Qué roles existen además de la persona propietaria y su pareja? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days. A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now. (round 1)
- ¿Qué significa «gestionar su acceso»? ¿Qué puede hacer exactamente cada rol: invitar, quitar a alguien, cambiar lo que otra persona puede hacer con las recetas, el menú y la lista de la compra? -> Only the owner can invite people and remove members. The owner can cancel an invitation that was not accepted yet. A member can leave the household whenever they want, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand the ownership to another member. A removed or departed person loses access to everything immediately. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. (round 1)
- ¿Cuál es el beneficio buscado para quien invita y para quien es invitado? -> Las personas que conviven en el hogar trabajan sobre las mismas recetas, el mismo menú y la misma lista de la compra. (round 1)
- ¿Cómo sabrán los usuarios que esto funciona? ¿Qué debe poder ver o hacer una persona invitada para considerar que la invitación ha tenido éxito? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Se pasa de dos personas a un número mayor en el hogar, y se incluye también quitar a alguien o solo invitar? -> Only the owner can invite people and remove members. A household can have at most 6 people, owner included. A member can leave the household whenever they want, and the recipes they created stay in the household. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now. Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- Después de salir del hogar, por haberse ido o por haber sido quitada, ¿qué conserva o qué puede hacer esa persona? Por ejemplo: llevarse una copia de sus recetas, crear su propio hogar o unirse a otro hogar mediante una invitación. -> Una persona que se va o que es quitada pierde el acceso a todo de inmediato. (round 4)

## Out of scope (chosen by the user)

- ¿Las invitaciones pendientes (enviadas y aún no aceptadas ni caducadas) cuentan para el límite de 6 personas? (round 2)
- ¿Qué debe ver la persona que abre un enlace de invitación caducado, cancelado o ya usado, o cuando el hogar ya tiene 6 personas? ¿Y qué ve la persona propietaria si intenta invitar con el hogar lleno? (round 2)
- ¿Qué pasa si se invita dos veces a la misma dirección de correo, o si alguien abre el enlace con una dirección distinta a la invitada? (round 2)
- Si la persona propietaria es la única persona del hogar y quiere irse, ¿qué ocurre con el hogar y sus recetas, menú y lista de la compra? (round 2)
- En el hogar actual de dos personas, ¿la pareja existente pasa a ser miembro y quien creó el hogar es la persona propietaria, sin necesidad de una nueva invitación? (round 2)

## Pending proposals and open questions

1. [blocking] Cuando la persona propietaria quita a un miembro, ¿las recetas que esa persona creó se quedan en el hogar? Proposal, pending confirmation: Cuando la persona propietaria quita a un miembro, las recetas que esa persona creó se quedan en el hogar, igual que cuando un miembro se va por su cuenta.
