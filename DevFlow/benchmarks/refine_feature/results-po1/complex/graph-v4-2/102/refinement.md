# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quién puede invitar a una persona nueva al hogar: solo la persona propietaria, o cualquier miembro del hogar? -> Solo la persona propietaria puede invitar a nuevas personas al hogar. Los demás miembros no pueden. (round 1)
- ¿Qué roles o niveles de acceso habrá en el hogar además de propietaria y pareja? Por ejemplo, ¿todos los miembros pueden hacer lo mismo con recetas, menú y lista, o algunos solo pueden consultar? -> Por ahora solo existen los roles de propietaria y miembro. Otros niveles de acceso quedan fuera de alcance. Ambos ven el mismo contenido y la propietaria no tiene más poderes sobre él. (round 1)
- ¿Qué significa exactamente «gestionar su acceso»? ¿Incluye solo invitar y quitar a personas, o también cambiar el nivel de acceso de una persona ya incluida? -> Incluye invitar y quitar personas, que solo puede hacer la propietaria, y que cada persona pueda salir del hogar cuando quiera. Cambiar el nivel de acceso de una persona ya incluida queda fuera de alcance por ahora. (round 1)
- ¿Cómo sabrán las personas usuarias que la función está lograda? ¿Qué debe poder ver o hacer una persona invitada para considerar que funciona? -> Está logrado cuando una persona nueva puede unirse con un solo enlace y el hogar puede cambiar de integrantes sin perder recetas. (round 1)
- ¿Qué contenido del hogar queda compartido con la persona invitada: el recetario, el menú semanal y la lista de la compra, o solo una parte? -> La persona invitada accede al recetario, al menú semanal y a la lista de la compra del hogar, igual que el resto de miembros. (round 1)
- ¿Entra en el alcance poner un número máximo de personas por hogar, o el hogar puede crecer sin límite? ¿Se mantiene la idea de que hoy son dos personas? -> El límite es de 6 personas por hogar, contando a la propietaria. Hoy son dos, pero el hogar puede crecer hasta 6. (round 1)
- ¿Cuánto tiempo es válido el enlace de invitación, puede usarlo una sola persona o varias, y puede la propietaria cancelarlo? -> El enlace caduca a los 7 días. La propietaria puede cancelarlo mientras no haya sido aceptado. Fuera de alcance por ahora: si lo pueden usar una o varias personas. (round 2)
- ¿Cómo se gestiona una invitación pendiente: puede la propietaria reenviarla o sustituirla por otra? Y una persona que fue quitada del hogar o que salió por su cuenta, ¿puede volver a ser invitada? -> La propietaria puede cancelar una invitación pendiente. Fuera de alcance por ahora: reenviar o sustituir una invitación, y volver a invitar a una persona que salió o fue quitada del hogar. (round 2)
- Cuando una persona sale o es quitada del hogar, ¿las recetas, menús y listas que creó se quedan en el hogar, pierde de inmediato todo el acceso y se lleva alguna copia? -> Las recetas que creó la persona se quedan en el hogar. La persona pierde el acceso de inmediato en caso de salida o expulsión. Fuera de alcance por ahora: qué pasa con menús y listas, y si se lleva alguna copia. (round 2)
- ¿Qué ocurre si la propietaria quiere salir del hogar: se transfiere la propiedad a otro miembro o se cierra el hogar? -> La propietaria no puede salir mientras haya otros miembros. Primero debe transferir la propiedad a otro miembro. Fuera de alcance por ahora: cerrar el hogar. (round 2)
- ¿La persona invitada necesita tener ya una cuenta o puede crearla al abrir el enlace? ¿Puede una persona pertenecer a más de un hogar a la vez? -> Una persona solo puede pertenecer a un hogar a la vez. Fuera de alcance por ahora: si la persona invitada necesita cuenta previa o puede crearla al abrir el enlace. (round 2)
- Si la persona invitada ya pertenece a otro hogar o ya es miembro de este mismo hogar, ¿qué debe pasar al abrir el enlace? -> Si la invitación es para una dirección que ya pertenece a otro hogar, se rechaza con un mensaje claro. Fuera de alcance por ahora: el caso de alguien que ya es miembro de este mismo hogar. (round 2)
- ¿Cómo se transfiere la propiedad del hogar a otro miembro? ¿Quién puede iniciarla, tiene que aceptarla el miembro que la recibe y qué pasa con la antigua propietaria? -> Solo la propietaria puede transferir la propiedad a otro miembro del hogar. Al completarse la transferencia, la antigua propietaria pasa a ser miembro. (round 3)

## Out of scope (chosen by the user)

- ¿Cuál es el beneficio principal que se busca con esta historia? (round 1)
- ¿Qué debe ver la persona que abre un enlace caducado, ya usado, cancelado o inválido, o que lo abre cuando el hogar ya tiene 6 personas? (round 2)
- ¿Qué debe ver la propietaria cuando intenta invitar a alguien y el hogar ya tiene 6 personas? (round 2)
- ¿Las invitaciones pendientes cuentan para el límite de 6 personas? Por ejemplo, si el hogar tiene 5 personas y la propietaria envía dos invitaciones, ¿se permite enviarlas? Si se permite, ¿qué ocurre cuando ambas se aceptan? (round 4)
- Cuando la propietaria transfiere la propiedad a otro miembro, ¿el miembro tiene que aceptarla para que se complete, o se aplica directamente? Si tiene que aceptarla, ¿qué pasa si no responde o la rechaza? (round 5)

## Pending proposals and open questions

None.
