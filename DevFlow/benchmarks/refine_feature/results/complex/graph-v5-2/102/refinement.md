# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y quién puede gestionar su acceso después: solo la persona propietaria o cualquier miembro del hogar? -> Solo la persona propietaria puede invitar a personas y quitar miembros. Los miembros no pueden hacerlo. (round 1)
- ¿Qué significa «gestionar su acceso»? Por ejemplo: ¿se puede quitar a alguien del hogar, cambiar lo que puede hacer o ambas cosas? ¿Existen distintos niveles de acceso o todos los miembros pueden hacer lo mismo con las recetas, el menú y la lista de la compra? -> Gestionar el acceso significa invitar, cancelar invitaciones no aceptadas y quitar miembros. Cambiar permisos queda fuera de alcance: solo existen los roles de propietario y miembro. Todos los miembros ven y hacen lo mismo con las recetas, el menú y la lista de la compra, y el propietario no tiene poderes extra sobre el contenido. (round 1)
- ¿Cuál es el beneficio buscado para el hogar al poder invitar a más personas y gestionar su acceso? -> El beneficio es que todas las personas del hogar trabajen sobre las mismas recetas, el mismo menú y la misma lista de la compra, y que el hogar pueda cambiar de miembros sin perder recetas. No se limita a personas que conviven, porque no es un requisito. (round 1)
- ¿Cómo sabrán las personas usuarias que esto funciona? ¿Qué tiene que poder comprobarse al final, por ejemplo que alguien invitado ve y trabaja con el contenido compartido del hogar? -> Se comprobará que una persona nueva puede unirse con un único enlace de invitación (que caduca a los 7 días) y ver el contenido compartido del hogar. También que, cuando un miembro se va o es quitado, pierde el acceso de inmediato y sus recetas siguen en el hogar. (round 1)
- ¿Qué entra en el alcance de esta historia: solo invitar, o también aceptar la invitación, quitar a alguien y cambiar su acceso? ¿A quién se puede invitar (cualquier persona o solo quienes conviven en el hogar)? ¿Se mantiene el límite de dos personas o puede haber más? -> Dentro del alcance: invitar por email con enlace, aceptar la invitación, cancelar invitaciones pendientes, quitar miembros y salir del hogar. Fuera del alcance: cambiar niveles de acceso, notificaciones e historial. Se puede invitar a cualquier dirección de email, salvo si ya pertenece a otro hogar, en cuyo caso se rechaza con un mensaje claro. El límite se mantiene en 6 personas, incluida la propietaria, no en dos. (round 1)
- ¿Qué ocurre si una persona acepta una invitación y en ese momento ya pertenece a otro hogar, o si el mismo enlace de invitación se usa una segunda vez? -> Si la persona ya pertenece a otro hogar al aceptar, se rechaza con un mensaje claro, igual que al invitarla. (round 2)
- Cuando la propietaria quiere salir del hogar, ¿qué debe ocurrir: se le impide salir hasta transferir la propiedad a otro miembro, se transfiere la propiedad al salir o se disuelve el hogar? ¿Cómo se asigna o transfiere la propiedad? -> La propietaria no puede salir del hogar mientras haya otros miembros; antes debe traspasar la propiedad a otro miembro. El cómo se asigna o traspasa la propiedad está fuera de alcance por ahora. (round 3)
- ¿Qué debe ver la persona usuaria cuando abre un enlace de invitación caducado, cancelado o ya usado, cuando el hogar ya tiene 6 personas, o cuando el email ya es miembro o ya tiene una invitación pendiente? -> Si el email pertenece a otro hogar, la invitación se rechaza con un mensaje claro. El resto de casos (caducada, cancelada, ya usada, hogar con 6 personas, email ya miembro o con invitación pendiente) está fuera de alcance por ahora. (round 3)

## Out of scope (chosen by the user)

- ¿Qué tiene que hacer la persona invitada para unirse al hogar? ¿Necesita crear una cuenta o ya tenerla, y debe usar el mismo email al que se envió la invitación? (round 3)
- ¿Puede la propietaria volver a enviar una invitación que ha caducado o que ha cancelado al mismo email? (round 3)
- ¿Las invitaciones pendientes cuentan para el límite de 6 personas, o solo cuentan los miembros que ya se han unido? (round 3)

## Pending proposals and open questions

None.
