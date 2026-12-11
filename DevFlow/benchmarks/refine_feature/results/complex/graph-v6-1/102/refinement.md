# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso: solo la persona propietaria, o también cualquier otra persona del hogar, como la pareja? -> Solo la persona propietaria del hogar puede invitar a personas y gestionar su acceso. (round 1)
- ¿Qué puede hacer exactamente quien gestiona el acceso? Por ejemplo: invitar, cancelar una invitación, quitar a una persona del hogar o cambiar lo que otra persona puede hacer. -> Only the owner can invite people and remove members. The owner can cancel an invitation that has not been accepted yet. (round 1)
- ¿Todas las personas del hogar tienen los mismos permisos o hay distintos niveles de acceso, por ejemplo una persona que solo puede ver y otra que también puede modificar? -> There are two roles: owner and member. The person who created the household is the owner; everyone else is a member. Members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content. Notifications, audit history and roles beyond owner and member are out of scope for now. (round 1)
- ¿Qué beneficio concreto se busca con esta funcionalidad para las personas del hogar? -> Members and the owner see the same recipes, menu and shopping list, and the owner has no extra powers over the content. Success means a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Cómo sabrán el hogar y la persona invitada que la funcionalidad funciona correctamente? ¿Qué resultado concreto aceptaría el negocio? -> Success means a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué incluye y qué no incluye esta historia? ¿El hogar podrá tener más de dos personas? ¿El acceso cubre recetas, menú y listas de la compra? -> Included: a household can have at most 6 people, owner included; members and the owner see the same recipes, menu and shopping list. Not included for now: notifications, audit history, and roles beyond owner and member. (round 1)
- ¿Cómo es paso a paso el proceso de invitar? ¿La persona propietaria genera un enlace, la persona invitada lo abre, acepta y entra en el hogar? -> Solo la persona propietaria puede invitar y quitar miembros. La invitación se envía a un correo electrónico y contiene un enlace; caduca a los 7 días. (round 2)
- ¿Un miembro puede salirse por sí mismo del hogar, o solo la persona propietaria puede quitarlo? -> Sí. Un miembro puede salirse del hogar cuando quiera, y las recetas que creó se quedan en el hogar. (round 2)
- ¿Cada invitación es para una persona concreta (identificada por correo o nombre) o la puede usar cualquiera que reciba el enlace? ¿Se puede usar una sola vez? -> Cada invitación se envía a una dirección de correo electrónico y contiene un enlace; caduca a los 7 días. (round 2)
- ¿Una invitación no aceptada caduca pasado un tiempo, o sigue vigente hasta que se acepte o la propietaria la cancele? -> Caduca a los 7 días. Además, la persona propietaria puede cancelar una invitación que aún no fue aceptada. (round 2)
- Cuando una persona sale del hogar o es quitada, ¿qué pasa con las recetas, menús y listas que aportó? ¿Se quedan en el hogar? -> Las recetas que creó un miembro se quedan en el hogar cuando sale de él. (round 2)
- Cuando se quita a una persona del hogar, ¿pierde el acceso de inmediato y deja de ver recetas, menú y lista de la compra? -> Pierde el acceso a todo de inmediato. Los miembros y la propietaria ven las mismas recetas, menú y lista de la compra; la propietaria no tiene más poderes sobre el contenido. (round 2)
- ¿Qué ocurre si la persona propietaria quiere dejar el hogar? ¿Puede transferir la propiedad a otra persona, o el hogar debe seguir siempre con quien lo creó? -> La propietaria no puede salir mientras el hogar tenga otros miembros; primero debe transferir la propiedad a otro miembro. (round 2)
- Si el hogar ya tiene 6 personas, ¿qué pasa al intentar invitar a otra o al abrir un enlace pendiente? ¿Las invitaciones pendientes cuentan para el límite de 6? -> Un hogar puede tener como máximo 6 personas, incluida la propietaria. (round 2)
- ¿Una misma persona puede pertenecer a más de un hogar a la vez? Si ya está en otro hogar y acepta una invitación, ¿qué debe pasar? -> Una persona solo puede pertenecer a un hogar a la vez. Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. (round 3)
- Cuando la propietaria quita a un miembro, ¿las recetas que creó también se quedan en el hogar, igual que cuando se sale por sí mismo? ¿Y los elementos del menú y de la lista de la compra que añadió? ¿Esa persona puede ser invitada de nuevo más adelante? -> Un miembro puede salir del hogar cuando quiera y las recetas que creó se quedan en el hogar. Una persona quitada o que se ha ido pierde el acceso a todo de inmediato. Miembros y propietaria ven las mismas recetas, menú y lista de la compra; la propietaria no tiene poderes adicionales sobre el contenido. (round 3)
- Cuando una persona sale del hogar por sí misma o la propietaria la quita, ¿qué pasa con los elementos que añadió al menú y a la lista de la compra? ¿Se quedan en el hogar igual que sus recetas en ambos casos? -> A member can leave the household whenever they want, and the recipes they created stay in the household. A removed or departed person loses access to everything immediately. (round 5)

## Out of scope (chosen by the user)

- ¿Las invitaciones pendientes (enviadas y aún no aceptadas ni caducadas) cuentan para el límite de 6 personas? Es decir, si el hogar tiene 5 personas y una invitación pendiente, ¿la propietaria puede enviar otra? (round 3)
- ¿Se puede invitar dos veces al mismo correo mientras la primera invitación siga pendiente, o invitar a un correo de alguien que ya es miembro del hogar? (round 3)
- ¿La persona invitada necesita tener ya una cuenta en la aplicación, o se crea al aceptar la invitación? (round 3)
- ¿Qué debe ver la persona invitada si el enlace ha caducado, fue cancelado, ya se usó o el hogar ya tiene 6 personas? ¿Y qué debe ver la propietaria si intenta invitar con el hogar completo o con un correo no válido? (round 3)
- ¿Qué debe pasar si el enlace de la invitación lo abre alguien con una dirección de correo distinta a la invitada, o si la persona invitada lo reenvía a otra persona? ¿Puede aceptar la invitación cualquiera que tenga el enlace? (round 3)
- ¿Puede volver a ser invitada más adelante una persona que fue quitada o que se fue del hogar por su cuenta? (round 4)
- Si la propietaria es la única persona del hogar y quiere dejarlo, ¿qué debe pasar con el hogar y con sus recetas, menú y lista de la compra? (round 4)

## Pending proposals and open questions

None.
