# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso, y qué roles hay en el hogar además del propietario y su pareja? -> Solo el propietario del hogar invita y gestiona el acceso de las demás personas. (round 1)
- ¿Qué puede hacer una persona invitada una vez dentro del hogar? ¿Trabaja con las mismas recetas, el mismo menú y la misma lista de la compra que el resto, o tiene límites? -> Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. (round 1)
- ¿Qué alcance tiene «gestionar su acceso»? ¿Incluye solo invitar y quitar personas, o también cambiar lo que cada persona puede hacer? -> El alcance es invitar a personas al hogar y retirarles el acceso. No se incluyen niveles de permisos distintos. (round 1)
- ¿Cómo sabremos que la funcionalidad funciona? ¿Qué debe poder comprobar el propietario al terminar? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué beneficio concreto busca el propietario al invitar a más personas al hogar y gestionar su acceso? -> Los miembros y el propietario ven las mismas recetas, el mismo menú y la misma lista de la compra; el propietario no tiene poderes adicionales sobre el contenido. El éxito se mide en que una persona nueva pueda unirse con un solo enlace y que el hogar pueda cambiar sin perder recetas. Un miembro puede salir del hogar cuando quiera, y las recetas que creó permanecen en el hogar. (round 2)
- ¿Cómo es el proceso paso a paso? ¿Cómo crea el propietario la invitación, cómo la recibe y la acepta la persona invitada, y cómo retira el propietario el acceso a un miembro? -> Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days. (round 3)
- ¿Qué límites tiene el hogar y las invitaciones? ¿Hay un máximo de personas en el hogar? ¿Cuánto tiempo es válido un enlace? ¿Se puede usar una sola vez o varias? ¿Puede una persona pertenecer a más de un hogar a la vez? -> An invitation is sent to an email address and contains a link; it expires after 7 days. A person can belong to only one household at a time. A household can have at most 6 people, owner included. (round 3)
- ¿Puede el propietario cancelar o renovar una invitación pendiente? ¿Qué pasa cuando un enlace caduca? ¿Se puede volver a invitar a una persona a la que se retiró el acceso? -> An invitation is sent to an email address and contains a link; it expires after 7 days. The owner can cancel an invitation that was not accepted yet. (round 3)
- Cuando el propietario retira a un miembro, ¿pierde el acceso de inmediato y las recetas, menús y listas que creó o editó permanecen en el hogar? ¿Puede el propietario salir del hogar o transferir la propiedad, y qué ocurre entonces con el hogar? -> A member can leave the household whenever they want, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand the ownership to another member. A removed or departed person loses access to everything immediately. (round 3)
- Hoy el hogar tiene exactamente dos personas, el propietario y su pareja. ¿La pareja actual pasa a ser un miembro más con el mismo acceso al contenido? ¿Debe conservarse todo lo que ya existe? -> The person who created the household is its owner. Everyone else is a member. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. Success is: a new person can join with one link and the household can change without losing recipes. (round 3)
- ¿Qué debe ocurrir si la persona invitada ya tiene cuenta o ya pertenece a otro hogar, si abre el enlace alguien que ya es miembro, o si se retira a un miembro mientras está editando contenido? -> A person can belong to only one household at a time. A removed or departed person loses access to everything immediately. Invitations for an address that already belongs to another household are rejected with a clear message. (round 3)
- Cuando una persona sale del hogar o se le retira el acceso, ¿los menús y las listas de la compra que creó o editó permanecen en el hogar igual que las recetas? ¿Se conserva todo lo que ya existe cuando entran o salen personas? -> A member can leave the household whenever they want, and the recipes they created stay in the household. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. Success is: a new person can join with one link and the household can change without losing recipes. (round 4)
- ¿El enlace de invitación sirve para una sola persona y un solo uso, y solo para el correo al que se envió? Si lo abre alguien con un correo distinto, ¿qué debe pasar? -> An invitation is sent to an email address and contains a link; it expires after 7 days. (round 5)

## Out of scope (chosen by the user)

- ¿Qué debe ver la persona si el enlace está caducado, ya usado o no es válido, o si el hogar ha alcanzado su límite? ¿Y qué ve un miembro al que se le retira el acceso mientras usa la aplicación? (round 3)
- ¿Las invitaciones pendientes (enviadas y aún no aceptadas ni caducadas) cuentan para el máximo de 6 personas del hogar? (round 4)
- ¿Se puede volver a invitar a una persona a la que se retiró el acceso o que salió del hogar por su cuenta? (round 4)
- Si el propietario es la única persona del hogar y quiere salir, ¿qué debe ocurrir con el hogar y su contenido? (round 4)

## Pending proposals and open questions

1. [blocking] ¿Cada enlace de invitación sirve para una sola persona y un solo uso, y solo para el correo al que se envió?
2. [blocking] Si alguien abre el enlace con una cuenta o un correo distinto al invitado, o si quien lo abre ya es miembro del hogar, ¿qué debe pasar en cada caso?
