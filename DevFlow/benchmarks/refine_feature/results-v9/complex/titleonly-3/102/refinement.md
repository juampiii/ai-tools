# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quiénes son los actores involucrados y qué rol tiene cada uno (por ejemplo, quién invita y quién es invitado)? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. (round 1)
- ¿Qué puede hacer cada rol? Concretamente: ¿quién puede invitar personas al hogar y quién puede cambiar o retirar el acceso de otros miembros? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. The owner can cancel an invitation that was not accepted yet. The owner cannot leave while the household has other members; they must first hand the ownership to another member. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. (round 1)
- ¿Qué beneficio busca el usuario con esta funcionalidad (para qué quiere compartir el hogar con otras personas)? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Cómo sabrán los usuarios que la funcionalidad funciona correctamente (qué resultado concreto debe verse al invitar a alguien y al cambiar su acceso)? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué entra y qué queda fuera del alcance de esta historia (por ejemplo, solo invitar y retirar acceso, o también distintos niveles de permisos)? -> Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now. (round 1)
- ¿Cómo es el proceso paso a paso para invitar a alguien (cómo se indica a la persona y cómo recibe el enlace) y qué hace la persona invitada para unirse? ¿Puede un miembro salir por sí mismo del hogar? -> El propietario genera un enlace de invitación y la persona invitada se une al hogar usando ese único enlace. (round 2)
- ¿Hay un número máximo de miembros por hogar? ¿Cuánto tiempo es válida una invitación? ¿El enlace sirve para una sola persona y un solo uso? ¿Puede una persona pertenecer a más de un hogar a la vez? -> La invitación se envía a una dirección de correo y contiene un enlace; caduca a los 7 días. Una persona solo puede pertenecer a un hogar a la vez. Un hogar puede tener como máximo 6 personas, incluido el propietario. (round 2)
- ¿Qué ocurre cuando una invitación caduca y se puede reenviar o renovar? ¿Puede el propietario eliminar el hogar? ¿Cómo se traspasa la propiedad a otro miembro? -> Para traspasar la propiedad, el propietario elige a otro miembro como nuevo propietario antes de poder salir del hogar. (round 2)
- Cuando se retira a un miembro o este se va, ¿qué pasa con las recetas, el menú y la lista de la compra que aportó? ¿Pierde el acceso de inmediato y conserva alguna copia? -> Un miembro puede abandonar el hogar cuando quiera y las recetas que creó se quedan en el hogar. La persona retirada o que se va pierde el acceso a todo de inmediato. Los miembros y el propietario ven las mismas recetas, menú y lista de la compra; el propietario no tiene poderes extra sobre el contenido. (round 2)
- ¿Qué debe ver la persona si el enlace de invitación está caducado, cancelado o ya usado, o si ya pertenece a otro hogar? ¿Y qué ve un miembro que no es propietario si intenta invitar o retirar a alguien? -> Solo el propietario puede invitar personas y retirar miembros. Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. (round 2)
- ¿Qué ocurre si se invita a alguien que ya es miembro, si el enlace se comparte con otra persona, si el propietario es el único miembro y quiere irse, o si se retira a alguien mientras está usando la aplicación? -> El propietario no puede irse mientras el hogar tenga otros miembros; antes debe traspasar la propiedad a otro miembro. La persona retirada o que se va pierde el acceso a todo de inmediato. Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. (round 2)

## Out of scope (chosen by the user)

- ¿El enlace de invitación está ligado al correo al que se envía, de modo que solo esa dirección puede usarlo, o cualquier persona que tenga el enlace puede unirse? Si lo abre una persona con otra dirección, ¿qué debe ocurrir? (round 3)
- ¿El enlace de invitación sirve para una sola persona y un solo uso, o puede usarse varias veces dentro de los 7 días de validez? (round 3)
- ¿La persona invitada debe tener ya una cuenta para unirse, o puede crearla al abrir el enlace? (round 3)
- Cuando una invitación caduca, ¿puede el propietario reenviarla o renovarla, o debe crear una invitación nueva? (round 3)
- Si el propietario es el único miembro y quiere irse, ¿puede eliminar el hogar? En ese caso, ¿qué pasa con las recetas, el menú y la lista de la compra? (round 3)
- ¿Las invitaciones pendientes cuentan para el límite de 6 personas? Es decir, ¿puede el propietario invitar si entre miembros e invitaciones pendientes ya se llega a 6? ¿Qué ve el propietario si intenta invitar con el hogar lleno? (round 3)
- ¿Qué ocurre si el propietario invita a una dirección que ya es miembro del mismo hogar? (round 3)

## Pending proposals and open questions

None.
