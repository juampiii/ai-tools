# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede invitar a una persona al hogar y quién puede ser invitado? ¿Existen roles distintos dentro del hogar, por ejemplo propietario y miembro? -> La persona propietaria del hogar invita a otras personas, y quien acepta pasa a ser miembro del hogar. (round 1)
- Además de invitar, ¿qué significa «gestionar su acceso»? ¿Qué puede hacer la persona propietaria con una persona ya invitada: quitarla del hogar, limitar lo que puede ver o modificar, u otra cosa? -> Solo la persona propietaria puede invitar y retirar miembros, y puede cancelar una invitación aún no aceptada. Propietario y miembros ven las mismas recetas, el mismo menú y la misma lista de la compra; el propietario no tiene más poderes sobre el contenido. (round 1)
- ¿Qué beneficio concreto busca quien invita? ¿Qué problema se resuelve al poder añadir personas al hogar? -> Propietario y miembros ven las mismas recetas, el mismo menú y la misma lista de la compra; el propietario no tiene más poderes sobre el contenido. Éxito: una persona nueva puede unirse con un solo enlace y el hogar puede cambiar sin perder recetas. (round 1)
- ¿Cómo sabrán las personas usuarias que esto funciona? ¿Qué debe poder ver o hacer una persona invitada, y qué debe dejar de poder hacer una persona a la que se le retira el acceso, para dar la historia por buena? -> Una persona retirada o que abandona el hogar pierde el acceso a todo de inmediato. Propietario y miembros ven las mismas recetas, el mismo menú y la misma lista de la compra. Éxito: una persona nueva puede unirse con un solo enlace y el hogar puede cambiar sin perder recetas. (round 1)
- ¿Qué entra y qué no entra en esta historia? Por ejemplo: ¿se permite que el hogar tenga más de dos personas, o solo sustituir a la pareja? ¿Entran la invitación, la retirada de personas y el cambio de permisos, o solo algunas de ellas? -> Entra: invitar, retirar miembros y cancelar invitaciones no aceptadas (solo propietario); un hogar puede tener como máximo 6 personas incluido el propietario; un miembro puede abandonar el hogar cuando quiera y sus recetas se quedan en el hogar; el propietario no puede salir mientras haya otros miembros y primero debe ceder la propiedad a otro miembro. No entra por ahora: notificaciones, historial de auditoría y roles distintos de propietario y miembro. (round 1)
- ¿La invitación es para una persona concreta (por ejemplo, por su correo) o es un enlace que cualquiera que lo reciba podría usar? ¿Puede usarse una sola vez? ¿Puede una persona pertenecer a más de un hogar a la vez? -> An invitation is sent to an email address and contains a link; it expires after 7 days. A person can belong to only one household at a time. (round 2)
- ¿Una invitación sin aceptar caduca pasado un tiempo o sigue válida hasta que la persona propietaria la cancele? ¿Puede la persona propietaria reenviar o renovar una invitación? -> An invitation is sent to an email address and contains a link; it expires after 7 days. The owner can cancel an invitation that was not accepted yet. (round 2)
- ¿Qué debe ver la persona que abre un enlace de invitación cancelado, caducado o ya usado, o de un hogar que ya tiene 6 personas? ¿Y qué debe ver la persona propietaria que intenta invitar con el hogar completo? -> A household can have at most 6 people, owner included. (round 2)
- Tras ceder la propiedad a otro miembro, ¿qué pasa con la persona propietaria anterior? ¿Queda como miembro del hogar? -> La persona propietaria anterior queda como miembro del hogar. (round 2)
- ¿Qué debe ver la persona propietaria cuando intenta invitar y el hogar ya tiene 6 personas, o cuando intenta salir sin ceder antes la propiedad? -> La persona propietaria no puede invitar si el hogar ya tiene 6 personas, y no puede salir mientras haya otros miembros sin ceder antes la propiedad a otro miembro. (round 3)
- Si la persona invitada ya pertenece a otro hogar cuando abre el enlace, ¿debe abandonar primero su hogar actual, se le rechaza la invitación, o puede elegir? -> A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message. (round 3)

## Out of scope (chosen by the user)

- ¿Las invitaciones pendientes (aún sin aceptar) cuentan para el máximo de 6 personas del hogar? (round 2)
- Si la persona propietaria es la única persona del hogar y quiere salir, ¿qué ocurre con el hogar y con sus recetas, menú y lista? (round 2)
- Hoy el hogar tiene dos personas (el propietario y su pareja). Cuando exista el nuevo modelo de propietario y miembro, ¿cuál de las dos pasa a ser propietaria y cuál miembro? (round 2)
- ¿Qué debe ver la persona que abre un enlace de invitación cancelado, caducado o ya usado, o de un hogar que ya tiene 6 personas? (round 3)
- Si abre el enlace una persona que no usa el correo al que se envió la invitación, ¿puede aceptarla igualmente o solo la puede aceptar quien tenga ese correo? (round 3)
- Si el correo al que se quiere invitar ya corresponde a un miembro del hogar, ¿se impide enviar la invitación o se permite? (round 3)

## Pending proposals and open questions

None.
