# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Qué tipos de persona intervienen (por ejemplo, quien invita, quien es invitado) y quién puede invitar y gestionar el acceso de los demás? -> Hay dos tipos de persona: el propietario (quien creó el hogar) y los miembros (el resto). Solo el propietario puede invitar y quitar miembros. (round 1)
- ¿Qué puede hacer cada tipo de persona del hogar con las recetas, el menú semanal y la lista de la compra (ver, añadir, modificar, borrar)? ¿Todas tienen los mismos permisos o hay diferencias? -> Propietario y miembros ven las mismas recetas, menú y lista de la compra. El propietario no tiene más poderes sobre el contenido. El detalle de añadir, modificar o borrar no está definido: fuera de alcance por ahora. (round 1)
- ¿Qué personas se pueden invitar al hogar y cuántas como máximo? -> Se invita por email con un enlace que caduca a los 7 días. El hogar admite como máximo 6 personas, incluido el propietario. (round 1)
- ¿Cuál es el beneficio buscado con esta historia para el hogar? -> Que el hogar comparta las mismas recetas, menú y lista de la compra, y que se pueda cambiar quién forma parte sin perder recetas. (round 1)
- ¿Cómo sabrán las personas usuarias que esto funciona? ¿Qué resultado concreto daría la historia por buena? -> Una persona nueva puede unirse con un solo enlace, y el hogar puede cambiar de miembros sin perder ninguna receta. (round 1)
- ¿Qué entra en el alcance de esta historia: solo invitar, o también quitar a personas del hogar y cambiar su acceso? -> Incluye invitar a personas y quitarlas del hogar. Una persona que sale o es quitada pierde el acceso de inmediato. El propietario solo puede salir cuando traspasa la propiedad a otro miembro. Cambiar roles distintos de propietario y miembro está fuera de alcance por ahora. (round 1)
- Paso a paso: ¿cómo invita el propietario (introduce el email y se envía el enlace)? ¿La persona invitada necesita crear una cuenta o ya tenerla para aceptar? ¿Cómo quita el propietario a un miembro y cómo sale un miembro por su cuenta? -> El propietario introduce el email y se envía una invitación con un enlace que caduca a los 7 días. Solo el propietario puede quitar miembros, y cualquier miembro puede salir cuando quiera. Fuera de alcance por ahora: si la persona necesita cuenta para aceptar. (round 2)
- ¿Una misma persona puede pertenecer a más de un hogar a la vez? ¿Puede haber varias invitaciones pendientes al mismo email? ¿Las invitaciones pendientes cuentan para el máximo de 6 personas? -> Una persona solo puede pertenecer a un hogar a la vez. Fuera de alcance por ahora: si las invitaciones pendientes cuentan para el máximo de 6 personas. (round 2)
- ¿Puede el propietario cancelar o reenviar una invitación pendiente? ¿Qué ocurre cuando el enlace ha caducado o ya se ha usado? ¿Puede volver a ser invitada una persona que fue quitada o que salió? -> El propietario puede cancelar una invitación que aún no se haya aceptado. Fuera de alcance por ahora: reenviar invitaciones, qué pasa con enlaces caducados o usados, y si se puede volver a invitar a alguien que salió o fue quitado. (round 2)
- Cuando un miembro sale o es quitado, ¿las recetas, menús y listas que aportó se quedan en el hogar? ¿Se lleva alguna copia? Al traspasar la propiedad, ¿el antiguo propietario pasa a ser miembro? -> Las recetas que creó un miembro que sale se quedan en el hogar. Fuera de alcance por ahora: si se quedan las recetas de un miembro quitado, qué pasa con menús y listas, si se lleva copia, y si el antiguo propietario pasa a ser miembro al traspasar la propiedad. (round 2)
- Casos límite: ¿qué ocurre si el email invitado ya pertenece a otro hogar? ¿Y si la persona abre el enlace con una cuenta o email distinto al invitado? ¿Y si el hogar se llena mientras hay invitaciones pendientes? ¿Y si el propietario es el único miembro y quiere salir? -> Si el email invitado ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro. Fuera de alcance por ahora: email distinto al invitado, invitaciones pendientes si el hogar se llena, y el caso de un propietario único que quiere salir. (round 2)
- ¿Qué mensaje debe ver la persona cuando el enlace ha caducado o ya se usó, cuando el hogar está lleno (6 personas), cuando el email es inválido o la persona ya es miembro, y cuando el propietario intenta salir sin traspasar la propiedad? -> Solo está definido que el propietario no puede salir mientras haya otros miembros, sin traspasar antes la propiedad. Fuera de alcance por ahora: el texto exacto de los mensajes para enlace caducado o usado, hogar lleno, email inválido y persona ya miembro. (round 2)
- ¿En qué idioma y con qué contenido se envía el email de invitación a la persona invitada? -> La invitación se envía a un correo electrónico y contiene un enlace que caduca a los 7 días. El idioma y el resto del contenido del email quedan fuera de alcance por ahora. (round 3)
- El criterio de éxito dice que el hogar puede cambiar de miembros sin perder ninguna receta, pero solo está definido qué pasa con las recetas de quien sale. Cuando el propietario quita a un miembro, ¿las recetas que ese miembro creó se quedan en el hogar? -> Sí. Las recetas que creó un miembro quitado se quedan en el hogar, y esa persona pierde el acceso de inmediato. (round 4)

## Out of scope (chosen by the user)

- ¿Se avisa a alguien cuando cambia la composición del hogar? En concreto: ¿se notifica a la persona quitada, y al propietario cuando alguien acepta la invitación o sale del hogar? (round 3)
- Hoy el hogar ya tiene dos personas (el propietario y su pareja). ¿La pareja ya cuenta como miembro del hogar desde el principio o tiene que ser invitada con el enlace como cualquier otra persona? (round 4)

## Pending proposals and open questions

None.
