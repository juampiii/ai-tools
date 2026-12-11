# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede invitar a personas nuevas al hogar: solo la persona propietaria, o también las demás personas del hogar, como la pareja? -> Solo la persona propietaria puede invitar a personas nuevas y quitar miembros. Las demás personas del hogar no pueden hacerlo. (round 1)
- Una vez dentro del hogar, ¿qué puede hacer una persona invitada? ¿Puede ver y editar las recetas, el menú semanal y la lista de la compra, o solo ver alguno de ellos? -> Las personas miembros y la propietaria ven las mismas recetas, el mismo menú y la misma lista de la compra. La propietaria no tiene más poderes sobre el contenido. Si cualquier persona puede editar no está definido y queda fuera de alcance por ahora. (round 1)
- ¿Qué significa «gestionar su acceso»? ¿Incluye quitar a una persona del hogar, cambiar su rol o limitar lo que puede hacer, o solo invitar y quitar? -> «Gestionar su acceso» incluye solo invitar y quitar personas, y solo la propietaria puede hacerlo. Cambiar roles o limitar lo que una persona puede hacer queda fuera de alcance por ahora. (round 1)
- ¿Cómo sabremos que la historia funciona? ¿Qué debe poder comprobar el propietario al terminar (por ejemplo, que una persona invitada ve y usa las recetas, el menú y la lista del hogar)? -> El propietario debería poder comprobar que una persona nueva entra con un solo enlace, que ve las mismas recetas, el mismo menú y la misma lista de la compra, y que al salir o ser quitada alguien pierde el acceso de inmediato, sin que se pierdan recetas. (round 1)
- ¿Qué entra en el alcance de esta historia y qué queda fuera? Por ejemplo: invitar, quitar, cambiar roles, que haya más de dos personas en el hogar, o que una persona pertenezca a varios hogares. -> Dentro del alcance: invitar por email con un enlace que caduca a los 7 días; cancelar una invitación que aún no se ha aceptado; quitar miembros (solo la propietaria); salir del hogar cuando se quiera (las recetas creadas se quedan en el hogar); traspasar la propiedad antes de que la propietaria pueda salir si hay más miembros; máximo 6 personas por hogar, incluida la propietaria; una persona solo puede pertenecer a un hogar a la vez, y las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. Fuera del alcance por ahora: notificaciones, historial de auditoría y roles más allá de propietario y miembro. (round 1)

## Out of scope (chosen by the user)

- ¿Quiénes son las personas que se invitarán (pareja, familiares, compañeros de piso u otras) y qué roles distintos habrá en el hogar, además de propietario y pareja? (round 1)
- ¿Qué beneficio concreto espera obtener el hogar al poder invitar y gestionar a las personas? (round 1)
- ¿Qué mensaje debe ver la persona en cada uno de estos casos: enlace caducado, enlace ya usado, invitación cancelada, hogar que ya tiene 6 personas, y propietaria que intenta salir sin traspasar antes la propiedad? (round 2)
- Cuando el hogar ya tiene 6 personas contando las invitaciones pendientes, ¿puede la propietaria enviar otra invitación o debe bloquearse? ¿Cuentan las invitaciones pendientes para el máximo de 6? (round 2)
- Si la propietaria invita dos veces al mismo email, ¿qué debe pasar: se rechaza la segunda invitación, se reenvía y sustituye a la anterior, o se permiten ambas? (round 2)
- Si el enlace de invitación lo abre una persona con un email distinto al invitado, ¿debe poder entrar al hogar o debe rechazarse? (round 2)
- Si la propietaria quiere salir siendo la única persona del hogar, ¿qué debe pasar: no puede salir, o puede salir y el hogar con sus recetas, menú y lista desaparece? (round 2)

## Pending proposals and open questions

None.
