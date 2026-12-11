# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Quién puede invitar a otras personas al hogar: solo la persona propietaria, o también su pareja y las demás personas que se unan? -> Solo la persona propietaria del hogar puede invitar a otras personas. (round 1)
- ¿Qué beneficio busca la persona propietaria al invitar y gestionar el acceso? -> Que las personas que viven juntas trabajen sobre las mismas recetas, el mismo menú y la misma lista de la compra. (round 1)
- ¿Qué incluye el alcance de esta historia? ¿El hogar pasa a admitir más de dos personas o sigue con dos, y el acceso afecta a las recetas, el menú y la lista de la compra? -> El hogar pasa a admitir más de dos personas, y las personas invitadas acceden a las recetas, el menú semanal y la lista de la compra del hogar. (round 2)
- ¿Cómo sabremos que la funcionalidad funciona? ¿Qué debe poder comprobar la persona propietaria al terminar, por ejemplo que una persona invitada ve y edita las recetas, el menú y la lista del hogar? -> La persona propietaria invita a alguien y, una vez que esa persona se une, ve las mismas recetas, el mismo menú y la misma lista de la compra que el resto del hogar. (round 2)
- ¿Qué roles o niveles de acceso existen para las personas del hogar? ¿Todas pueden hacer lo mismo con las recetas, el menú y la lista de la compra (consultar y editar), o algunas solo pueden consultar? -> Solo existen dos roles: propietario y miembro. Ambos ven las mismas recetas, el menú y la lista de la compra, y el propietario no tiene más poderes sobre el contenido, así que ambos pueden hacer lo mismo. Roles intermedios, como "solo consulta", quedan fuera de alcance por ahora. (round 3)
- Además de invitar, ¿qué puede hacer la persona propietaria para gestionar el acceso? Por ejemplo: quitar a alguien del hogar, cambiar lo que puede hacer una persona o cancelar una invitación pendiente. -> La persona propietaria puede invitar a personas, quitar a miembros y cancelar invitaciones que todavía no se hayan aceptado. Cambiar los permisos de una persona queda fuera de alcance por ahora. (round 3)
- Cuando una persona deja de formar parte del hogar (porque la quitan o porque se va), ¿pierde de inmediato el acceso a las recetas, el menú y la lista? ¿Qué pasa con lo que había creado o editado: se queda en el hogar o se va con ella? -> Sí, pierde el acceso de inmediato, tanto si la quitan como si se va. Las recetas que creó se quedan en el hogar. Lo que solo editó (menú o lista de la compra) no está definido todavía, así que queda fuera de alcance por ahora. (round 3)
- ¿Cómo se invita a alguien al hogar (por qué medio y con qué datos de la persona) y cómo se une la persona invitada (acepta la invitación, debe crear una cuenta, etc.)? -> Se invita por correo electrónico a una dirección, y la invitación contiene un enlace que caduca a los 7 días. Lo que debe hacer la persona al unirse (crear cuenta, etc.) está fuera de alcance por ahora. (round 4)
- ¿Puede una persona miembro irse por sí misma del hogar y cómo lo hace? -> Cualquier persona miembro puede irse por sí misma del hogar y pierde el acceso de inmediato. (round 4)
- ¿Hay un número máximo de personas en el hogar o de invitaciones pendientes a la vez? Si lo hay, ¿cuál es? -> El hogar tiene un máximo de 6 personas, contando a la persona propietaria. El límite de invitaciones pendientes está fuera de alcance por ahora. (round 4)
- ¿Caduca una invitación y tras cuánto tiempo? ¿Se puede invitar dos veces a la misma persona, o invitar a alguien que ya pertenece a otro hogar? -> La invitación caduca a los 7 días. Invitar dos veces a la misma persona está fuera de alcance por ahora. Si la dirección ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro. (round 4)
- ¿Qué ocurre con una invitación cuando caduca, se rechaza o se cancela? ¿Se puede volver a invitar a una persona que fue quitada o que se fue? -> Una invitación pendiente que aún no se aceptó puede cancelarla la persona propietaria. Qué pasa al rechazarse o caducar, y si se puede volver a invitar a alguien que fue quitado o que se fue, está fuera de alcance por ahora. (round 4)
- ¿Puede la persona propietaria dejar el hogar o transferir la propiedad a otro miembro? ¿Qué pasa con el hogar y su contenido si la persona propietaria se va o deja de estar? -> La persona propietaria no puede dejar el hogar mientras haya otros miembros. Antes debe transferir la propiedad a otro miembro. Las recetas que creó se quedan en el hogar. (round 4)
- ¿Qué debe ver la persona propietaria o la invitada si la invitación falla, es inválida, ha caducado o fue cancelada, o si se alcanzó el límite? ¿Qué debe pasar si alguien intenta aceptar una invitación cancelada, si se quita a una persona mientras edita, o si la persona invitada ya tiene su propio hogar? -> Solo está definido que, si la dirección ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro. El resto (mensajes por invitación caducada o cancelada, límite alcanzado, aceptar una invitación cancelada, quitar a alguien mientras edita) está fuera de alcance por ahora. (round 4)

## Out of scope (chosen by the user)

- Cuando una persona deja el hogar, ¿qué pasa con lo que solo editó en el menú semanal y en la lista de la compra: se queda en el hogar o se va con ella? (round 4)

## Pending proposals and open questions

None.
