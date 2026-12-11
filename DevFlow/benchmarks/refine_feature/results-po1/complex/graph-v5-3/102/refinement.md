# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso, y qué otros roles existen (por ejemplo, la persona invitada o la pareja)? -> Solo la persona que creó el hogar (propietaria) puede invitar a personas y gestionar su acceso. Los roles son propietaria y miembro; no hay otros roles por ahora. (round 1)
- ¿Qué puede hacer exactamente cada rol: invitar a una persona, retirarla del hogar, cambiar lo que puede hacer dentro del hogar? -> Solo la propietaria puede invitar y retirar personas. Cambiar lo que puede hacer cada rol dentro del hogar queda fuera del alcance por ahora, porque la propietaria no tiene más poder sobre el contenido que el resto. (round 1)
- ¿Qué beneficio busca obtener el hogar con esta funcionalidad? -> Que una persona nueva pueda unirse con un solo enlace y que el hogar pueda cambiar de integrantes sin perder recetas. (round 1)
- ¿Cómo sabrán los usuarios que funciona? ¿Qué debe poder verse o hacerse para dar la historia por buena? -> Se dará por buena cuando una persona nueva se una con un enlace y el hogar cambie de integrantes sin perder recetas. Las notificaciones y el historial de auditoría quedan fuera del alcance por ahora. (round 1)
- ¿Qué entra en el alcance? ¿El hogar puede pasar de dos personas a más, o solo se trata de poder cambiar a quién hay en él? -> Entra en el alcance que el hogar pueda pasar de dos personas a más, hasta un máximo de 6 incluida la propietaria, además de poder cambiar a quién hay en él: invitar, salir, retirar a alguien y traspasar la propiedad. (round 1)
- ¿Hay distintos niveles de acceso (por ejemplo, ver solo o editar) o todas las personas del hogar tienen el mismo acceso a recetas, menú y lista? -> Todas las personas del hogar tienen el mismo acceso a recetas, menú y lista de la compra. No hay niveles como ver o editar, porque la propietaria no tiene más poderes sobre el contenido. (round 1)
- ¿Cómo es paso a paso el proceso? ¿Cómo genera la propietaria el enlace de invitación y cómo se lo hace llegar a la persona nueva? ¿Necesita esa persona una cuenta previa para aceptarlo? ¿Cómo sale un miembro por su cuenta, cómo retira la propietaria a alguien y cómo traspasa la propiedad (a quién y cómo lo acepta)? -> Solo la propietaria puede invitar y retirar miembros. La invitación se envía por correo electrónico y contiene un enlace. Un miembro puede salir cuando quiera. La propietaria no puede salir mientras haya otros miembros y antes debe traspasar la propiedad. Fuera de alcance por ahora: si la persona necesita cuenta previa y quién acepta el traspaso. No se acepta que la propietaria comparta el enlace por su cuenta. (round 2)
- ¿Cuánto tiempo es válido un enlace de invitación? ¿Se puede usar una sola vez o varias? ¿Cuántas invitaciones pendientes puede haber a la vez y cuentan para el máximo de 6 personas? ¿Una persona puede pertenecer a más de un hogar a la vez? -> El enlace caduca a los 7 días. Una persona no puede pertenecer a más de un hogar a la vez. Fuera de alcance por ahora: si el enlace se puede usar una o varias veces, si las invitaciones pendientes cuentan para el máximo de 6 y si se pueden renovar. (round 2)
- ¿Puede la propietaria anular un enlace ya enviado o renovarlo? ¿Cómo caduca una invitación? -> La propietaria puede anular una invitación mientras no haya sido aceptada. La invitación caduca a los 7 días. Fuera de alcance por ahora: renovar una invitación. (round 2)
- Si la propietaria quiere salir del hogar, ¿debe traspasar antes la propiedad? ¿Qué pasa con el hogar si no hay nadie más? ¿A quién se puede traspasar la propiedad y debe aceptarlo esa persona? -> Sí. Si hay otros miembros, la propietaria debe traspasar antes la propiedad. Fuera de alcance por ahora: qué pasa con el hogar si no queda nadie más, a quién se puede traspasar y si esa persona debe aceptarlo. (round 2)
- Cuando una persona sale o es retirada, ¿las recetas, menús y listas que creó se quedan en el hogar? ¿Pierde el acceso de inmediato? Tras traspasar la propiedad, ¿qué contenido y qué acceso conserva la propietaria anterior? -> Las recetas, menús y listas se quedan en el hogar y la persona pierde el acceso de inmediato. La propietaria anterior pasa a ser miembro, con el mismo acceso al contenido que los demás. (round 2)
- ¿Qué debe ocurrir si dos personas usan el mismo enlace a la vez con una sola plaza libre? ¿Y si se invita a alguien que ya está en el hogar? ¿Y si la propietaria intenta salir sin traspasar la propiedad? ¿Y si se retira a alguien mientras está editando? -> Cubierto: la propietaria no puede salir sin traspasar la propiedad, y una persona retirada pierde el acceso de inmediato. Si la invitación es para una dirección que ya pertenece a otro hogar, se rechaza con un mensaje claro. Fuera de alcance por ahora: dos personas usando el mismo enlace con una sola plaza libre, invitar a alguien que ya está en el hogar, y retirar a alguien mientras edita. (round 2)

## Out of scope (chosen by the user)

- ¿Qué debe ver la persona cuando el enlace está caducado, ya usado o anulado, cuando el hogar ya tiene 6 personas, o cuando intenta una acción que no le corresponde (por ejemplo, un miembro intentando invitar)? (round 2)

## Pending proposals and open questions

None.
