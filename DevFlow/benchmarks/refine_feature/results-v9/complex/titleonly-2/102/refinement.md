# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 5

## Confirmed decisions

- ¿Quiénes son los actores involucrados y qué rol tiene cada uno? Por ejemplo, ¿quién invita (administrador del hogar, cualquier miembro) y quién es invitado? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days. (round 1)
- ¿Qué puede hacer exactamente cada rol? Por ejemplo, invitar, aceptar o rechazar una invitación, cambiar el nivel de acceso de un miembro, retirar a un miembro. -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. The owner can cancel an invitation that was not accepted yet. A member can leave the household whenever they want, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand the ownership to another member. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. (round 1)
- ¿Cómo sabrán los usuarios que la funcionalidad cumple su objetivo? ¿Cuál es el resultado observable que se considera correcto? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué entra y qué queda fuera del alcance de esta historia? Por ejemplo, ¿solo invitar y retirar, o también distintos niveles de acceso y acceso temporal? -> Only the owner can invite people and remove members. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now. (round 1)
- ¿Qué beneficio busca el usuario o el negocio al invitar personas al hogar y gestionar su acceso? -> Varias personas comparten las recetas, el menú y la lista de la compra del hogar, y la composición del hogar puede cambiar sin perder recetas. (round 2)
- ¿Hay un número máximo de miembros por hogar o de invitaciones pendientes? ¿Puede una persona pertenecer a más de un hogar a la vez? ¿Se puede invitar dos veces al mismo correo? ¿El enlace sirve para un solo uso? -> Una persona solo puede pertenecer a un hogar a la vez. Un hogar puede tener como máximo 6 personas, incluido el propietario. (round 3)
- Cuando el propietario retira a un miembro, ¿las recetas que creó se quedan en el hogar y esa persona pierde el acceso al instante al menú y a la lista de la compra? ¿Qué pasa con el hogar si el último miembro, o el propietario, elimina su cuenta? -> Al retirar a un miembro, las recetas que creó se quedan en el hogar y pierde el acceso de inmediato al menú, a la lista de la compra y a las recetas. (round 3)
- ¿Qué ocurre si la persona invitada ya pertenece a otro hogar? ¿Y si acepta con un correo distinto al invitado? ¿Y si el propietario retira a un miembro mientras este usa la lista de la compra? -> Una persona solo puede pertenecer a un hogar a la vez. Una persona retirada o que se ha ido pierde el acceso a todo de inmediato. Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. (round 3)
- ¿Qué debe ver el propietario si intenta invitar cuando el hogar ya tiene 6 personas, o si el correo escrito no es válido? -> Un hogar puede tener como máximo 6 personas, propietario incluido. Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. (round 4)

## Out of scope (chosen by the user)

- ¿Cómo acepta la invitación la persona invitada, paso a paso? ¿Necesita tener ya una cuenta o puede crearla al abrir el enlace? ¿Puede rechazar la invitación? (round 3)
- ¿Cómo transfiere el propietario la propiedad a otro miembro? ¿Elige a un miembro y se transfiere al instante, o el miembro tiene que aceptarla? ¿Qué pasa con el rol del propietario anterior? (round 3)
- ¿Qué pasa con una invitación caducada? ¿El propietario puede reenviarla o renovarla? Cuando el propietario retira a un miembro, ¿esa persona puede volver a ser invitada? (round 3)
- ¿Qué ve la persona al abrir un enlace caducado, cancelado o ya usado, o si el correo de su cuenta no coincide con el del invitado? ¿Qué ve el propietario si intenta salir teniendo otros miembros, o si invita a alguien que ya es miembro? (round 3)
- ¿Las invitaciones pendientes cuentan para el máximo de 6 personas, o solo cuentan las personas que ya son miembros? (round 4)
- ¿Se puede invitar dos veces al mismo correo mientras haya una invitación pendiente? ¿El enlace sirve para un solo uso, es decir, para una sola persona? (round 4)
- ¿Qué pasa con el hogar y con sus recetas, menú y lista de la compra si el propietario elimina su cuenta? ¿Y si la elimina el último miembro? (round 4)
- Si hay menos plazas libres que invitaciones enviadas y varias personas aceptan, ¿quién entra en el hogar y qué ve la persona que se queda fuera porque el hogar ya está completo? (round 4)

## Pending proposals and open questions

None.
