# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quiénes son los actores de esta historia y qué rol tiene cada uno en el hogar (por ejemplo, quien invita y quien es invitado)? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days. (round 1)
- ¿Qué puede hacer cada rol? ¿Quién puede invitar a personas al hogar y quién puede cambiar o quitar el acceso de otros? -> Only the owner can invite people and remove members. The owner can cancel an invitation that has not been accepted yet. A member can leave the household whenever they want, and the recipes they created stay in the household. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. (round 1)
- ¿Qué significa «gestionar su acceso»? ¿Se trata de elegir qué puede ver o hacer cada persona, de revocar el acceso, o de ambas cosas? -> Revoking access only: the owner removes members. A removed or departed person loses access to everything immediately. (round 1)
- ¿Qué beneficio busca el usuario con esta funcionalidad? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Cómo sabrá el usuario que la funcionalidad funciona? ¿Qué resultado concreto debe poder comprobar (por ejemplo, que la persona invitada ve el hogar tras aceptar)? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? ¿Incluye solo invitar y gestionar el acceso, o también otras acciones como ver la lista de miembros o salir del hogar? -> In scope: a member can leave the household whenever they want, and the recipes they created stay in the household. Out of scope for now: notifications, audit history, roles beyond owner and member. (round 1)
- ¿Hay un máximo de miembros por hogar o de invitaciones pendientes a la vez? Si lo hay, ¿cuál es? -> Un hogar puede tener como máximo 6 personas, propietario incluido. (round 2)
- ¿Se puede invitar dos veces al mismo correo mientras la primera invitación sigue pendiente? ¿Puede una persona pertenecer a más de un hogar a la vez? ¿Puede usarse el enlace una sola vez? -> Una persona solo puede pertenecer a un hogar a la vez. (round 2)
- ¿Qué pasa si el propietario quiere salir del hogar? ¿Puede dejarlo sin propietario, debe traspasar la propiedad antes o no puede salir? -> El propietario no puede salir mientras el hogar tenga otros miembros; antes debe traspasar la propiedad a otro miembro. (round 2)
- ¿Qué pasa si la persona invitada ya pertenece a otro hogar cuando acepta la invitación? ¿Y si el hogar ya tiene 6 personas en ese momento? -> Una persona solo puede pertenecer a un hogar a la vez. Un hogar puede tener como máximo 6 personas, propietario incluido. Las invitaciones a una dirección de correo que ya pertenece a otro hogar se rechazan con un mensaje claro. (round 4)

## Out of scope (chosen by the user)

- ¿Qué ve la persona cuando el enlace ha caducado, fue cancelado o ya se usó, o cuando el correo de su cuenta no coincide con el de la invitación? (round 2)
- ¿Qué ve el propietario si la invitación no se puede enviar o si el correo introducido no es válido? (round 2)
- ¿Qué pasa si el propietario invita a alguien que ya es miembro? ¿Y si invita de nuevo a una persona que quitó antes o que salió por su cuenta? (round 2)
- ¿Puede el propietario enviar más de una invitación pendiente al mismo correo a la vez? ¿Puede usarse el enlace una sola vez o varias veces hasta que caduque? (round 4)

## Pending proposals and open questions

1. [blocking] ¿Qué hace la persona invitada, paso a paso, para unirse al hogar con el enlace? ¿Necesita ya tener una cuenta o puede crearla al aceptar la invitación? ¿Qué ve al entrar en el hogar? Proposal, pending confirmation: La persona invitada abre el enlace recibido por correo y acepta la invitación. Si no tiene cuenta, puede crearla en ese momento. Al entrar, ve las mismas recetas, menú y lista de la compra que el resto del hogar.
