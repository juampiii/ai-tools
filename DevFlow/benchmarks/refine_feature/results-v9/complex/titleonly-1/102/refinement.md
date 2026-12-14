# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quiénes son los actores que intervienen y qué rol tiene cada uno (por ejemplo, quien invita, la persona invitada y quien gestiona el acceso)? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days. (round 1)
- ¿Qué puede hacer exactamente cada rol? Por ejemplo: invitar personas, ver quién forma parte del hogar, cambiar el nivel de acceso de alguien o retirar su acceso. -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. The owner can cancel an invitation that was not accepted yet. A member can leave the household whenever they want, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand the ownership to another member. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now. (round 1)
- ¿Cómo sabrán los usuarios que la funcionalidad funciona correctamente (criterio de éxito observable)? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? Por ejemplo: ¿solo invitar y quitar acceso, o también definir distintos niveles de acceso? -> Only the owner can invite people and remove members. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now. (round 1)
- ¿Hay un máximo de miembros por hogar o de invitaciones pendientes? ¿Se puede invitar dos veces al mismo correo mientras haya una invitación pendiente? ¿Una persona puede pertenecer a más de un hogar a la vez (y qué pasa si la persona invitada ya está en otro hogar)? -> A person can belong to only one household at a time. A household can have at most 6 people, owner included. Invitations for an address that already belongs to another household are rejected with a clear message. (round 2)
- Cuando el propietario retira a un miembro, ¿qué pasa con las recetas que creó y con su acceso al menú y a la lista de la compra? Si más tarde se le vuelve a invitar, ¿recupera algo? -> A member can leave the household whenever they want, and the recipes they created stay in the household. A removed or departed person loses access to everything immediately. (round 2)
- ¿Qué debe ver el usuario cuando el enlace está caducado, ya usado o cancelado, cuando el correo no es válido o ya es miembro, o cuando el propietario intenta salir habiendo otros miembros? -> The owner cannot leave while the household has other members; they must first hand the ownership to another member. Invitations for an address that already belongs to another household are rejected with a clear message. (round 2)

## Out of scope (chosen by the user)

- ¿Qué beneficio de negocio se espera de esta funcionalidad para quien invita y para quien es invitado? (round 1)
- ¿Pueden los miembros (y no solo el propietario) ver quiénes forman parte del hogar y qué invitaciones están pendientes? (round 2)
- ¿Qué pasos sigue la persona invitada? ¿Necesita ya una cuenta o puede registrarse al abrir el enlace, y qué debe hacer después de abrirlo hasta quedar dentro del hogar? (round 2)
- Cuando una invitación caduca o se cancela, ¿puede el propietario reenviarla o renovarla? ¿El enlace sirve una sola vez? ¿Qué ocurre si quien lo abre usa una cuenta con un correo distinto al invitado? (round 2)
- ¿Cómo funciona exactamente el traspaso de la propiedad? ¿El nuevo propietario debe aceptarlo, y el antiguo propietario pasa a ser miembro? (round 2)
- ¿Qué debe pasar en estos casos límite: dos personas aceptan a la vez, el propietario es el único integrante y quiere salir, o se retira a un miembro mientras está editando contenido? (round 2)
- ¿Se puede invitar dos veces al mismo correo mientras haya una invitación pendiente? ¿Las invitaciones pendientes cuentan para el máximo de 6 personas, o solo cuentan quienes ya han entrado al hogar? (round 3)
- ¿Qué debe ver la persona cuando abre un enlace de invitación caducado, ya usado o cancelado? ¿Y qué debe ver el propietario si escribe un correo no válido o el de alguien que ya es miembro de este hogar? (round 3)

## Pending proposals and open questions

None.
