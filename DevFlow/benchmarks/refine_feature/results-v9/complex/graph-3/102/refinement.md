# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede invitar a personas nuevas al hogar: solo la persona propietaria, o también las demás personas del hogar? -> Solo la persona propietaria puede invitar a personas y quitar miembros. La persona que creó el hogar es su propietaria; el resto son miembros. (round 1)
- ¿Qué roles o niveles de acceso habrá entre las personas del hogar y qué puede hacer cada uno, por ejemplo ver, editar o gestionar quién forma parte del hogar? -> Hay dos roles: propietaria (quien creó el hogar) y miembro. Solo la propietaria puede invitar y quitar miembros. Ambos ven las mismas recetas, el mismo menú y la misma lista de la compra; la propietaria no tiene permisos extra sobre el contenido. Notificaciones, historial de auditoría y roles más allá de propietaria y miembro quedan fuera de alcance por ahora. (round 1)
- ¿Qué puede hacer una persona invitada una vez dentro del hogar? -> Las personas miembro y la propietaria ven las mismas recetas, el mismo menú y la misma lista de la compra; la propietaria no tiene permisos extra sobre el contenido. (round 1)
- ¿Cómo sabrá el equipo de negocio que esto funciona? Por ejemplo, ¿qué debe poder hacer una persona invitada y la persona propietaria al terminar? -> Éxito: una persona nueva puede unirse con un solo enlace y el hogar puede cambiar sin perder recetas. (round 1)
- ¿Qué entra en el alcance de esta historia: solo invitar, o también cambiar el acceso de alguien y quitar a una persona del hogar? -> Solo invitar y quitar miembros, y solo la propietaria puede hacerlo. Un miembro puede salir del hogar cuando quiera y las recetas que creó se quedan en el hogar. Notificaciones, historial de auditoría y roles más allá de propietaria y miembro quedan fuera de alcance por ahora. (round 1)
- ¿Hay un número máximo de personas en un hogar (propietaria incluida)? -> Un hogar puede tener como máximo 6 personas, propietaria incluida. (round 2)
- ¿Cuánto tiempo es válido un enlace de invitación y puede usarlo una sola persona o varias? -> La invitación se envía a una dirección de correo electrónico y contiene un enlace; caduca a los 7 días. (round 2)
- ¿Puede la propietaria cancelar una invitación enviada antes de que se use? ¿Qué pasa con el enlace cuando caduca, se cancela o ya se ha usado? -> La propietaria puede cancelar una invitación que aún no se haya aceptado. La invitación se envía a una dirección de correo y contiene un enlace que caduca a los 7 días. (round 2)
- Cuando una persona es quitada del hogar o sale, ¿pierde de inmediato todo acceso a las recetas, el menú y la lista de la compra? -> La persona pierde el acceso de inmediato a las recetas, el menú y la lista de la compra, y las recetas que creó se quedan en el hogar. (round 2)
- ¿Puede la propietaria salir del hogar o traspasar la propiedad a otra persona? ¿Qué pasa entonces con el hogar y su contenido? ¿Puede quitarse a sí misma? -> La propietaria no puede salir del hogar mientras haya otros miembros; antes debe traspasar la propiedad a otro miembro. Solo la propietaria puede invitar a personas y quitar miembros. (round 2)
- ¿Qué ocurre si la persona invitada ya pertenece a otro hogar? ¿Y si se quita a un miembro mientras está editando el menú o la lista de la compra? -> Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. Una persona solo puede pertenecer a un hogar a la vez. (round 2)
- Si se quita a un miembro mientras está editando el menú o la lista de la compra, ¿qué pasa con los cambios que aún no había guardado y qué debe ver esa persona? -> Una persona quitada del hogar o que sale pierde de inmediato el acceso a todo. (round 3)

## Out of scope (chosen by the user)

- ¿Cuál es el beneficio principal que se busca con poder invitar y gestionar el acceso? (round 1)
- ¿Cómo se identifica a la persona invitada al unirse: necesita tener cuenta previa o se crea al abrir el enlace? ¿En qué idioma se le muestra la invitación? (round 2)
- ¿Qué debe ver quien abre un enlace caducado, ya usado o inválido, o intenta unirse a un hogar completo? ¿Y qué ve un miembro que intenta invitar o quitar a alguien sin ser propietaria? (round 2)
- ¿Las invitaciones pendientes cuentan para el máximo de 6 personas? Por ejemplo, con 5 personas en el hogar y 1 invitación pendiente, ¿se puede enviar otra invitación? (round 3)
- ¿Se puede invitar dos veces a la misma dirección de correo mientras la primera invitación sigue pendiente? Si se puede, ¿qué pasa con la invitación anterior y con su enlace? (round 3)

## Pending proposals and open questions

None.
