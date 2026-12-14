# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién puede invitar a una persona al hogar y quién puede ser invitado? ¿Hay distintos roles dentro del hogar (por ejemplo, propietario, pareja y otros miembros) y en qué se diferencian? -> The person who creates the household is its owner; everyone else is a member. Only the owner can invite people and remove members. Invitations are sent to an email address with a link that expires after 7 days. A person can belong to only one household at a time, and invitations for an address that already belongs to another household are rejected with a clear message. Roles beyond owner and member, notifications, and audit history are out of scope for now. (round 1)
- ¿Qué puede hacer una persona invitada una vez dentro del hogar con las recetas, el menú semanal y la lista de la compra? ¿Tiene los mismos permisos que las demás o hay niveles de acceso distintos? -> Owner and members have the same access. They see the same recipes, menu, and shopping list, and the owner has no extra powers over the content. (round 1)
- ¿Qué significa «gestionar su acceso» en esta historia? ¿Incluye quitar a una persona del hogar, cambiar lo que puede hacer, o ambas cosas? ¿Quién puede hacerlo? -> It covers removing people and changing their access. Only the owner can invite people, remove members, and cancel invitations that have not been accepted yet. A member can leave the household at any time, and the recipes they created stay in the household. The owner cannot leave while other members remain and must first transfer ownership to another member. A removed or departed person loses access immediately. (round 1)
- ¿Cómo sabrá el hogar que esto funciona? ¿Qué debe poder comprobarse para dar la historia por buena (por ejemplo, que la persona invitada ve y trabaja con el contenido compartido)? -> The story is successful when a new person can join with a single link and the household can change its members without losing any recipes. (round 1)
- ¿Qué entra y qué queda fuera de esta historia? ¿Se mantiene un máximo de personas por hogar o puede crecer sin límite? ¿Puede una persona pertenecer a más de un hogar? -> A person can belong to only one household at a time. A household can have at most 6 people, including the owner. Notifications, audit history, and roles beyond owner and member are out of scope for now. (round 1)
- Cuando una persona sale del hogar o es eliminada, ¿qué pasa con lo que añadió al menú semanal y a la lista de la compra? -> A member can leave the household whenever they want, and the recipes they created stay in the household. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. (round 2)
- ¿Qué ocurre si el enlace de invitación lo abre alguien con un correo distinto al invitado, o si una persona que ya pertenece a otro hogar intenta aceptar una invitación? -> A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message. (round 2)
- ¿Qué debe ver la persona usuaria cuando una invitación no se puede enviar o aceptar (enlace caducado o cancelado, hogar completo con 6 personas, invitación duplicada) o cuando el propietario intenta salir sin transferir la propiedad? -> The owner cannot leave while the household has other members; they must first hand the ownership to another member. Invitations for an address that already belongs to another household are rejected with a clear message. (round 2)

## Out of scope (chosen by the user)

- ¿Cuál es el beneficio que se busca para las personas del hogar al poder invitar a otras y gestionar su acceso? (round 1)
- Después de salir o ser eliminada, ¿qué puede hacer esa persona: se queda sin hogar, o puede crear un hogar propio nuevo o aceptar otra invitación? (round 2)
- ¿Las invitaciones pendientes (enviadas y aún no aceptadas ni caducadas) cuentan para el máximo de 6 personas del hogar? (round 2)
- ¿Se puede volver a invitar a una dirección cuya invitación caducó o fue cancelada, o a una persona que fue eliminada antes? ¿Y qué pasa si se envía una segunda invitación a una dirección que ya tiene una pendiente? (round 2)
- ¿Cómo pasa a funcionar con este modelo el hogar actual de dos personas? ¿La pareja existente pasa a ser miembro automáticamente, sin invitación, y quién figura como propietario? (round 2)
- Cuando una persona sale del hogar o es eliminada, ¿qué pasa con lo que añadió al menú semanal y a la lista de la compra? ¿Se quedan en el hogar o se borran? Hasta ahora solo se ha decidido que sus recetas se quedan. (round 3)
- ¿Qué mensaje debe ver la persona cuando no puede aceptar una invitación porque el enlace ha caducado, la invitación fue cancelada o el hogar ya tiene 6 personas? ¿Debe ser un mensaje distinto para cada caso? (round 3)
- ¿Qué ocurre si el enlace de invitación lo abre o intenta aceptar una persona con un correo distinto al invitado? ¿Y si el hogar llega a 6 personas entre el envío y la aceptación de la invitación? (round 3)

## Pending proposals and open questions

None.
