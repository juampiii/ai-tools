# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y quién puede gestionar su acceso? ¿Solo el propietario, o también su pareja y las demás personas del hogar? -> The person who created the household is its owner; everyone else is a member. Only the owner can invite people and remove members. (round 1)
- ¿Qué significa «gestionar el acceso»? Por ejemplo, ¿solo invitar y quitar a una persona, o también cambiar lo que cada una puede hacer, reenviar o cancelar una invitación y salir del hogar por cuenta propia? -> Managing access means only the owner can invite people and remove members. The owner can cancel an invitation that has not been accepted yet. A member can leave the household at any time, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand over ownership to another member. A removed or departed person loses access to everything immediately. Notifications, audit history, and roles beyond owner and member are out of scope for now. (round 1)
- Una vez dentro del hogar, ¿las personas invitadas tienen los mismos permisos que el propietario o hay niveles distintos (por ejemplo, solo ver o también editar)? -> There are only two roles: owner (the creator) and member. Members and the owner have the same permissions over the content: they see the same recipes, menu and shopping list, and the owner has no extra powers over the content. (round 1)
- ¿Cuál es el beneficio buscado con esta funcionalidad? -> Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Cómo sabrán las personas usuarias que la funcionalidad funciona? ¿Qué debe poder ver o hacer una persona invitada, y qué debe ver quien la invita, para dar la historia por buena? -> Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué entra en el alcance? ¿Se permite que el hogar tenga más de dos personas o solo cambiar a quien forma parte de él? ¿El acceso cubre todo lo compartido (recetario, menú y lista de la compra) o solo una parte? -> A household can have at most 6 people, owner included. Access covers the shared content: members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content. Notifications, audit history, and roles beyond owner and member are out of scope for now. (round 1)
- ¿Cuánto tiempo es válido un enlace de invitación y puede usarlo una sola persona o varias? -> An invitation is sent to an email address and contains a link; it expires after 7 days. (round 2)
- Si nadie acepta una invitación, ¿caduca sola pasado un tiempo o sigue vigente hasta que el propietario la cancele? ¿Puede el propietario reenviarla o renovarla? -> An invitation is sent to an email address and contains a link; it expires after 7 days. The owner can cancel an invitation that was not accepted yet. (round 2)
- Cuando el propietario quita a un miembro, ¿qué pasa con las recetas que creó y con lo que añadió al menú y a la lista de la compra? -> A member can leave the household whenever they want, and the recipes they created stay in the household. Success is: a new person can join with one link and the household can change without losing recipes. (round 2)
- ¿Qué debe ver la persona cuando el enlace está caducado, cancelado o ya usado, o cuando el hogar ya tiene 6 personas? ¿Y qué debe ver el propietario si intenta salir sin haber cedido la propiedad? -> The owner cannot leave while the household has other members; they must first hand the ownership to another member. (round 2)
- Si la persona invitada ya pertenece a otro hogar, ¿puede aceptar la invitación? Si puede, ¿deja el otro hogar o puede estar en varios a la vez? -> A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message. (round 2)
- Cuando el propietario quita a un miembro, ¿las recetas que creó siguen en el hogar igual que cuando se va por su cuenta? -> A member can leave the household whenever they want, and the recipes they created stay in the household. Goal: a new person can join with one link, and the household can change without losing recipes. (round 3)
- ¿Qué debe ver el propietario si intenta salir del hogar sin haber cedido la propiedad habiendo otros miembros? -> El propietario ve un mensaje que le indica que no puede salir mientras haya otros miembros y que primero debe ceder la propiedad a otro miembro. (round 3)
- ¿Qué ocurre si el propietario invita a un correo que ya es miembro del hogar o que ya tiene una invitación pendiente? -> A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message. (round 3)

## Out of scope (chosen by the user)

- ¿Las invitaciones pendientes (aún no aceptadas) cuentan para el máximo de 6 personas, o solo cuentan las personas que ya están dentro del hogar? (round 2)
- Si una persona quitada por el propietario, o que se fue por su cuenta, vuelve a ser invitada, ¿puede volver a entrar sin restricciones? ¿Recupera algo de lo que tenía antes? (round 2)
- Si dos personas intentan usar el último hueco del hogar a la vez, ¿quién entra y qué se le dice a la otra? (round 2)
- ¿Qué pasa con lo que una persona añadió al menú y a la lista de la compra cuando se va o la quitan: se queda en el hogar o se elimina? (round 3)
- ¿Qué mensaje debe ver la persona que abre un enlace de invitación caducado, cancelado o ya usado, o cuando el hogar ya tiene 6 personas? ¿Debe ser un mensaje distinto para cada caso? (round 3)
- ¿Puede aceptar la invitación una persona que entra con un correo distinto al invitado, o solo quien usa el correo al que se envió? (round 3)
- Si el propietario es la única persona del hogar y quiere salir, ¿qué debe pasar? Por ejemplo, ¿puede salir y el hogar desaparece, o no puede salir? (round 3)
- Si el propietario invita a un correo que ya es miembro de su hogar o que ya tiene una invitación pendiente, ¿qué debe ocurrir: se rechaza con un mensaje, se reenvía la invitación existente o se renueva con un nuevo plazo de 7 días? ¿Es igual en los dos casos? (round 4)

## Pending proposals and open questions

None.
