# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede invitar a una persona al hogar: solo la persona propietaria, o también cualquier miembro del hogar? -> Only the owner can invite people and remove members. (round 1)
- ¿Existen distintos roles dentro del hogar (por ejemplo, propietaria y miembro) con permisos diferentes, o todas las personas del hogar son iguales? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. Roles beyond owner and member are out of scope for now. (round 1)
- Una vez dentro del hogar, ¿qué puede hacer una persona invitada con las recetas, el menú semanal y la lista de la compra? -> Toda persona del hogar trabaja sobre las mismas recetas, el mismo menú y la misma lista de la compra que el resto. (round 1)
- ¿Qué puede hacer quien gestiona el acceso sobre las personas ya incluidas en el hogar: quitarlas, cambiar lo que pueden hacer, o ambas cosas? -> Only the owner can remove members. Changing what members can do is out of scope for now. (round 1)
- ¿Cómo sabremos que la historia funciona? ¿Qué debe poder comprobar una persona del hogar para darla por buena? -> Success is: a new person can join with one link, and the household can change without losing recipes. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia: solo invitar y quitar personas, o también cambiar permisos y otros aspectos de la gestión del acceso? -> In scope: only the owner inviting people and removing members. Out of scope for now: notifications, audit history, and roles beyond owner and member. (round 1)
- ¿Cómo es el proceso paso a paso? ¿Cómo crea la propietaria la invitación, cómo la recibe y la acepta la persona invitada, y cómo quita la propietaria a un miembro? -> Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days. (round 2)
- ¿Cuál es el número máximo de personas en un hogar? ¿Cuánto tiempo es válido un enlace de invitación? ¿Se puede usar una sola vez o varias veces? -> A household can have at most 6 people, owner included. An invitation is sent to an email address and contains a link; it expires after 7 days. The reply does not say whether the link can be used once or multiple times. (round 2)
- ¿Puede una persona pertenecer a más de un hogar a la vez? Si la persona invitada ya pertenece a otro hogar, ¿qué ocurre al abrir el enlace? ¿Y si abre el enlace alguien que ya está en ese hogar? -> A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message. The reply does not cover someone opening a link while already a member of that same household. (round 2)
- ¿Puede la propietaria cancelar o regenerar una invitación pendiente? ¿Puede un miembro salir por sí mismo del hogar? ¿Qué pasa cuando una invitación caduca? -> The owner can cancel an invitation that was not accepted yet. A member can leave the household whenever they want, and the recipes they created stay in the household. Invitations expire after 7 days. The reply does not mention regenerating an invitation. (round 2)
- Cuando se quita a un miembro, ¿qué pasa con las recetas, menús y listas que añadió? ¿Pierde el acceso de inmediato? -> A member can leave the household whenever they want, and the recipes they created stay in the household. A removed or departed person loses access to everything immediately. The reply does not mention menus or lists. (round 2)
- Si la propietaria quiere dejar el hogar o quitarse a sí misma, ¿qué ocurre con la propiedad del hogar y con quienes quedan? -> The owner cannot leave while the household has other members; they must first hand the ownership to another member. (round 2)
- ¿Qué debe ver la persona si el enlace ha caducado, ya se usó o no es válido? ¿Y si un miembro intenta invitar o quitar a alguien sin ser propietario? -> Only the owner can invite people and remove members. The reply does not say what the person sees when a link has expired, was already used, or is invalid. (round 2)
- ¿Cómo se traspasa la propiedad a otro miembro: quién lo decide, a quién puede traspasarla y desde cuándo es efectivo? -> La propietaria no puede salir mientras el hogar tenga otros miembros; antes debe traspasar la propiedad a otro miembro. (round 3)
- Cuando una persona es quitada o se va, ¿qué pasa con los menús y las listas de la compra que añadió o editó? Y si la propietaria es la única persona del hogar, ¿puede dejarlo o eliminarlo, y qué pasa con el contenido? -> Un miembro puede salir del hogar cuando quiera, y las recetas que creó se quedan en el hogar. Miembros y propietaria ven las mismas recetas, menús y lista de la compra; la propietaria no tiene más poderes sobre el contenido. (round 3)
- ¿Cómo se traspasa la propiedad del hogar? ¿A quién puede traspasarla la propietaria y desde cuándo es efectivo el cambio? -> La propietaria puede traspasar la propiedad a cualquier otro miembro del hogar. (round 4)

## Out of scope (chosen by the user)

- ¿Qué beneficio se espera de esta historia para las personas del hogar? (round 1)
- ¿La persona invitada necesita crear una cuenta o iniciar sesión antes de unirse? ¿Puede la propietaria ver quién forma parte del hogar? (round 2)
- ¿El enlace de invitación se puede usar una sola vez o varias veces? ¿Puede haber varias invitaciones pendientes a la vez y cuentan para el máximo de 6 personas? (round 3)
- Al abrir el enlace, ¿la persona invitada debe aceptar algo de forma explícita o entra directamente al hogar? ¿Qué ocurre si abre el enlace con un correo distinto al invitado? (round 3)
- ¿Cómo quita la propietaria a un miembro, paso a paso? ¿Debe confirmarlo antes de que se aplique? (round 3)
- ¿Puede la propietaria reenviar o regenerar una invitación pendiente o caducada, o debe crear una nueva? (round 3)
- ¿Qué ocurre si alguien abre el enlace estando ya en ese mismo hogar? ¿Y si el hogar llega a 6 personas entre el envío de la invitación y su aceptación? ¿Qué mensaje ve en cada caso? (round 3)
- Cuando la persona invitada abre el enlace, ¿necesita tener una cuenta o iniciar sesión? ¿Debe aceptar la invitación de forma explícita o entra directamente al hogar? ¿Qué ocurre si abre el enlace con un correo distinto al que recibió la invitación? Estos puntos se dejaron fuera de alcance, pero sin ellos no queda definido cómo se une una persona con un solo enlace. ¿Se confirma que siguen fuera o se definen ahora? (round 4)
- ¿Qué ocurre con el enlace de una invitación cancelada? ¿Puede la propietaria reenviar o regenerar una invitación pendiente o caducada, o debe crear una nueva? (round 4)
- ¿Cómo quita la propietaria a un miembro? ¿Debe confirmarlo antes de que se aplique? ¿Puede la propietaria ver quién forma parte del hogar para poder elegir a quién quitar? (round 4)
- Cuando un miembro es quitado o se va, ¿qué pasa con los menús y las listas de la compra que añadió o editó? Si la propietaria es la única persona del hogar, ¿puede dejarlo o eliminarlo, y qué pasa con el contenido? (round 4)
- ¿Qué mensaje ve la persona que abre un enlace caducado, ya usado, cancelado o no válido? ¿Qué ve un miembro que no es propietario si intenta invitar o quitar a alguien? (round 4)
- El criterio de éxito dice que una persona nueva puede unirse con un solo enlace, pero no está definido cómo ocurre. Al abrir el enlace, ¿la persona necesita tener cuenta o iniciar sesión? ¿Debe aceptar la invitación de forma explícita o entra directamente al hogar? ¿Qué ocurre si abre el enlace con un correo distinto al de la invitación? ¿Se mantiene todo esto fuera de alcance o se define ahora? (round 5)
- Para dar por bueno el criterio «una persona nueva puede unirse con un solo enlace»: al abrir el enlace, ¿la persona invitada necesita tener cuenta o iniciar sesión, y debe aceptar la invitación de forma explícita o entra directamente al hogar? Si prefieres no definirlo ahora, ¿aceptas explícitamente que la historia se planifica sin poder comprobar ese criterio? (round 6)
- ¿El enlace de invitación se puede usar una sola vez o varias veces hasta que caduque o se cancele? (round 6)
- ¿Qué ocurre si la persona abre el enlace con un correo distinto al que recibió la invitación: puede unirse igualmente o se le impide con un mensaje claro? (round 6)

## Pending proposals and open questions

None.
