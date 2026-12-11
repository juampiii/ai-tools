# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso: solo la persona propietaria, o cualquier miembro del hogar? -> Solo la persona propietaria puede invitar a personas y retirar a miembros. (round 1)
- ¿Qué diferencia de acceso debe existir entre los miembros? Por ejemplo, ¿todos pueden ver y editar recetas, menú y lista de compra por igual, o algunos solo pueden consultar? -> Todas las personas miembros ven las mismas recetas, menú y lista de compra, y la propietaria no tiene permisos extra sobre el contenido. Los roles distintos de propietaria y miembro están fuera de alcance por ahora, incluida la diferencia entre solo consultar y editar. (round 1)
- ¿Hay un número máximo de personas en el hogar, o la historia debe permitir más de dos sin límite? -> Sí, el hogar tiene un máximo de 6 personas, incluida la propietaria. (round 1)
- ¿Qué debe pasar cuando se retira a alguien del hogar o cuando una persona se va por su cuenta? ¿Qué ocurre con lo que esa persona creó (recetas, menú, lista) y se puede retirar a la persona propietaria o a la última persona que quede? -> Una persona miembro puede irse cuando quiera y las recetas que creó se quedan en el hogar. Al ser retirada o al irse, pierde el acceso a todo de inmediato. La propietaria no puede irse mientras queden otros miembros; antes debe traspasar la propiedad a otra persona miembro. Qué pasa con el menú y la lista creados por esa persona, y si se puede retirar a la propietaria, está fuera de alcance por ahora. (round 1)
- ¿Cómo debe funcionar la invitación desde el punto de vista del negocio: la persona invitada debe aceptarla, puede caducar o cancelarse, y qué ocurre si la persona invitada ya pertenece a otro hogar? -> La invitación se envía a un correo y contiene un enlace. Caduca a los 7 días, y la propietaria puede cancelarla mientras no haya sido aceptada. Si la dirección ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro, porque una persona solo puede estar en un hogar a la vez. (round 1)
- ¿Cómo funciona el traspaso de propiedad? ¿Quién lo confirma, debe aceptarlo la persona receptora y qué permisos conserva la propietaria anterior tras el traspaso? -> La propietaria no puede salir del hogar mientras haya otros miembros; antes debe ceder la propiedad a otro miembro. Quién confirma el traspaso, si la persona receptora debe aceptarlo y qué permisos conserva la anterior propietaria están fuera de alcance por ahora. (round 2)
- Cuando la dirección invitada ya pertenece a otro hogar, ¿en qué momento se comprueba (al enviar la invitación, al aceptarla o en ambos) y a quién se muestra el mensaje de rechazo? -> Si la dirección invitada ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro. El momento en que se comprueba y a quién se muestra el mensaje están fuera de alcance por ahora. (round 2)
- ¿Qué debe ver la persona invitada al abrir un enlace de invitación caducado o cancelado? Y si la propietaria invita a una dirección que ya tiene una invitación pendiente o que ya es miembro del hogar, ¿qué debe ocurrir? -> Las invitaciones caducan a los 7 días y la propietaria puede cancelar una invitación no aceptada. Qué ve la persona al abrir un enlace caducado o cancelado, y qué ocurre si se invita a una dirección con invitación pendiente o que ya es miembro, están fuera de alcance por ahora. (round 2)

## Out of scope (chosen by the user)

- ¿Puede aceptar la invitación una persona que todavía no tiene cuenta, y qué debe hacer para unirse? Si acepta con una cuenta cuyo correo es distinto al invitado, ¿se permite o se rechaza? (round 2)

## Pending proposals and open questions

1. [blocking] ¿Las invitaciones pendientes cuentan para el máximo de 6 personas? Y si el hogar ya está completo, ¿qué debe pasar y qué mensaje se muestra al intentar invitar y al intentar aceptar una invitación?
