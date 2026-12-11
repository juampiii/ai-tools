# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso: solo la persona propietaria, o también las demás personas del hogar? -> Solo la persona propietaria puede invitar a personas y retirar a miembros del hogar. (round 1)
- ¿Qué puede hacer exactamente esa persona con el acceso de los demás? Por ejemplo, invitar, retirar el acceso o cambiar lo que cada persona puede hacer. -> Puede invitar (la invitación llega por email con un enlace que caduca a los 7 días), cancelar invitaciones que aún no se hayan aceptado y retirar miembros. Cambiar lo que cada persona puede hacer queda fuera de alcance por ahora. (round 1)
- ¿Todas las personas del hogar tienen el mismo acceso a recetas, menú y lista de la compra, o debe haber distintos niveles de acceso (por ejemplo, solo ver o también editar)? -> Todas las personas del hogar ven las mismas recetas, menú y lista de la compra, y la propietaria no tiene más poder sobre el contenido. Los niveles de acceso distintos quedan fuera de alcance por ahora. (round 1)
- ¿Cómo sabrán las personas usuarias que esto funciona? ¿Qué resultado concreto debe poder comprobarse, por ejemplo, que una persona invitada ve y edita lo compartido, o que una persona a quien se retira el acceso deja de verlo? -> Se debe comprobar que una nueva persona entra con un solo enlace y que el hogar puede cambiar (entran o salen personas) sin perder recetas. Además, quien es retirado o sale del hogar pierde el acceso de inmediato. (round 1)
- ¿Qué incluye esta historia y qué queda fuera? Por ejemplo, ¿pasa el hogar a poder tener más de dos personas? ¿Se incluye retirar a alguien? ¿Se incluye que una persona pertenezca a varios hogares? -> Incluido: hogar de hasta 6 personas (propietaria incluida), invitaciones por email con enlace, cancelar invitaciones pendientes, retirar miembros, salir del hogar (la propietaria debe traspasar antes la propiedad si hay más miembros) y rechazar invitaciones a direcciones que ya pertenecen a otro hogar. Una persona solo puede pertenecer a un hogar a la vez. Fuera de alcance por ahora: notificaciones, historial de auditoría y roles distintos de propietaria y miembro. (round 1)
- ¿Qué beneficio concreto busca la persona propietaria al invitar a alguien, y qué beneficio obtiene la persona invitada al unirse al hogar? -> Propietaria: puede invitar a personas al hogar (máximo 6, incluida ella) con un enlace enviado por correo, y el hogar puede cambiar sin perder recetas, porque las que crea un miembro que se va se quedan en el hogar. Invitada: se une con un solo enlace (válido 7 días) y accede de inmediato a las mismas recetas, menú y lista de la compra que el resto del hogar. (round 2)
- Cuando la propietaria traspasa la propiedad antes de salir, ¿a quién puede traspasarla: a cualquier miembro del hogar, o hay alguna condición? -> Puede traspasarla a cualquier otro miembro del hogar. No hay más condiciones definidas. (round 3)
- ¿Qué mensaje debe ver la propietaria si intenta invitar a un email que ya pertenece a otro hogar, y cuál si el hogar ya está completo? -> Si la dirección ya pertenece a otro hogar, la invitación se rechaza y la propietaria ve un mensaje que lo indica. El mensaje para un hogar completo está fuera de alcance por ahora. (round 3)
- ¿Qué debe ver la propietaria si intenta salir del hogar sin haber traspasado antes la propiedad habiendo más miembros? -> No puede salir mientras haya otros miembros. Primero debe traspasar la propiedad. El texto exacto del mensaje está fuera de alcance por ahora. (round 3)
- ¿Qué ocurre si la persona invitada abre el enlace con una cuenta de un email distinto al invitado? ¿Y si, al aceptar, ya pertenece a otro hogar? -> Si la persona ya pertenece a otro hogar, no puede unirse, porque solo puede pertenecer a un hogar a la vez. Lo que ocurre si el email es distinto al invitado está fuera de alcance por ahora. (round 3)

## Out of scope (chosen by the user)

- ¿Las invitaciones pendientes (enviadas y aún no aceptadas ni caducadas) cuentan para el máximo de 6 personas del hogar? (round 3)
- ¿Se puede invitar dos veces al mismo email mientras la primera invitación siga pendiente? ¿Puede la propietaria reenviar una invitación, y en ese caso el enlace anterior deja de valer y el plazo de 7 días empieza de nuevo? (round 3)
- ¿Qué debe ver la persona invitada si abre un enlace que ha caducado, que ha sido cancelado o si el hogar ya está lleno cuando intenta unirse? (round 3)
- Si la propietaria es la única persona del hogar y quiere salir, ¿qué debe pasar con el hogar y con sus recetas, menú y lista de la compra? (round 3)

## Pending proposals and open questions

None.
