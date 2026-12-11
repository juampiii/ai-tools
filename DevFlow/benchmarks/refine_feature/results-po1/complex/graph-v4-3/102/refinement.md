# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede invitar personas al hogar y gestionar su acceso: solo el titular, o también su pareja y otros miembros? -> Solo el titular (quien creó el hogar) puede invitar personas y quitar miembros. El resto son miembros y no tienen esa capacidad. (round 1)
- ¿Qué tipos de miembro o niveles de acceso habrá en el hogar (por ejemplo, titular y miembro) y qué puede hacer cada uno? -> Hay dos tipos: titular y miembro. Ambos ven las mismas recetas, el menú y la lista de la compra, y el titular no tiene más poderes sobre el contenido. Otros niveles de acceso están fuera de alcance por ahora. (round 1)
- ¿Qué significa «gestionar su acceso» en esta historia: solo invitar y quitar personas, o también cambiar lo que cada persona puede hacer? -> Significa invitar personas, que reciben un enlace por email que caduca a los 7 días, y quitar miembros. El titular también puede cancelar una invitación no aceptada. Cambiar lo que puede hacer cada persona está fuera de alcance por ahora. (round 1)
- ¿Cómo sabrán el titular y la persona invitada que la función ha funcionado? -> Se sabrá que funciona si una nueva persona puede unirse con un solo enlace y el hogar puede cambiar de integrantes sin perder recetas. (round 1)
- ¿A qué contenido del hogar da acceso una persona incorporada: recetas, menú semanal y lista de la compra, o solo a una parte? -> A las recetas, al menú semanal y a la lista de la compra del hogar. (round 1)
- ¿El hogar sigue limitado a dos personas, o esta historia permite que haya más? Si hay límite, ¿cuál es? -> El límite es de 6 personas, incluido el titular. (round 1)
- ¿Cómo es el recorrido paso a paso? El titular invita introduciendo un email. La persona invitada recibe el enlace, ¿necesita crear una cuenta o ya tenerla para unirse? ¿Cómo quita el titular a un miembro? -> El titular invita introduciendo un email y la persona recibe un enlace que caduca a los 7 días. Solo el titular puede quitar miembros. Fuera de alcance por ahora: si la persona invitada necesita cuenta previa para unirse y el paso a paso para quitar un miembro. (round 2)
- ¿Puede una misma persona pertenecer a más de un hogar a la vez? ¿Se puede invitar a un email ya invitado o que ya es miembro? ¿Las invitaciones pendientes cuentan para el límite de 6 personas? ¿Hay un máximo de invitaciones pendientes? -> Una persona solo puede pertenecer a un hogar a la vez. Si el email ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro. Fuera de alcance por ahora: invitar a un email ya invitado o ya miembro, si las invitaciones pendientes cuentan para el límite de 6 y el máximo de invitaciones pendientes. (round 2)
- ¿Qué pasa cuando una invitación caduca o se cancela? ¿Puede el titular reenviarla o renovarla? ¿Puede un miembro abandonar el hogar por sí mismo? ¿Puede el titular transferir su rol o dejar de ser titular? -> Una invitación caduca a los 7 días y el titular puede cancelarla mientras no haya sido aceptada. Un miembro puede abandonar el hogar cuando quiera y las recetas que creó se quedan en el hogar. El titular no puede salir mientras haya otros miembros; antes debe traspasar la titularidad a otro miembro. Fuera de alcance por ahora: reenviar o renovar una invitación. (round 2)
- Cuando se quita a un miembro, ¿pierde el acceso de inmediato? ¿Qué pasa con las recetas, menús y listas que esa persona creó o editó: se quedan en el hogar? ¿Conserva alguna copia? -> Al quitar a un miembro, pierde el acceso de inmediato. Las recetas que creó se quedan en el hogar. Fuera de alcance por ahora: qué ocurre con menús y listas que creó o editó, y si conserva alguna copia. (round 2)
- ¿Qué ocurre si el enlace lo abre una persona distinta del email invitado, si la persona invitada ya está en otro hogar, o si el hogar llega a 6 personas mientras hay invitaciones pendientes? -> Si la persona ya está en otro hogar, la invitación se rechaza con un mensaje claro. Fuera de alcance por ahora: si el enlace lo abre alguien distinto del email invitado, y si el hogar llega a 6 con invitaciones pendientes. (round 2)

## Out of scope (chosen by the user)

- ¿Cuál es el beneficio buscado al incorporar a más personas al hogar? (round 1)
- ¿Quedan fuera de esta historia los cambios en recetas, menú y lista de la compra, y se incluye o no la incorporación al nuevo modelo del hogar actual de dos personas (la pareja actual pasa a ser miembro automáticamente) y la eliminación del hogar entero? (round 2)
- ¿Qué ve la persona que abre un enlace caducado, cancelado o ya usado, o que intenta unirse con el hogar completo (6 personas)? ¿Y qué ve el titular si intenta invitar con el hogar completo o con un email no válido? (round 2)
- ¿En qué idioma y con qué contenido se envía el email de invitación? ¿Se avisa al titular cuando se acepta la invitación y a la persona cuando se la quita del hogar? (round 2)
- ¿Cómo se traspasa la titularidad a otro miembro? Concretamente: ¿el titular elige al nuevo titular y el traspaso es inmediato, o el miembro elegido debe aceptarlo? ¿El titular anterior pasa a ser miembro del hogar? (round 3)

## Pending proposals and open questions

None.
