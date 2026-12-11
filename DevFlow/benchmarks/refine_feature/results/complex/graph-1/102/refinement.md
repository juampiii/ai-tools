# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién puede invitar y gestionar el acceso de otras personas: solo quien creó el hogar (propietario), o cualquier miembro? ¿La pareja tiene los mismos permisos? -> Solo el propietario (quien creó el hogar) puede invitar y quitar miembros. Los demás miembros no pueden hacerlo, así que la pareja tampoco, salvo que sea quien creó el hogar. (round 1)
- ¿Qué significa «gestionar su acceso»? Por ejemplo: quitar a una persona, cambiar lo que puede hacer, cancelar una invitación pendiente. ¿Todas las personas invitadas tienen los mismos permisos sobre recetas, menú y lista de compra, o hay niveles distintos (p. ej. solo ver vs. editar)? -> Gestionar el acceso incluye invitar, quitar miembros y cancelar invitaciones pendientes que no se hayan aceptado. Cambiar permisos por persona queda fuera de alcance por ahora, porque solo existen los roles de propietario y miembro. El propietario y los miembros ven y gestionan las mismas recetas, menú y lista de compra, y el propietario no tiene más poder sobre el contenido. Los niveles de solo ver frente a editar quedan fuera de alcance por ahora. (round 1)
- ¿Con qué fin se amplía el hogar más allá de dos personas? ¿Quiénes son las personas que se quiere invitar (hijos, compañeros de piso, familiares) y hay un número máximo de miembros? -> El hogar admite como máximo 6 personas, incluido el propietario. El tipo de personas que se quieren invitar y para qué quedan fuera de alcance por ahora. (round 1)
- ¿Cómo se invita a una persona y cómo la acepta (p. ej. por correo o enlace), y qué ocurre si la invitación no se acepta, caduca o se envía a alguien que ya pertenece a otro hogar? -> La invitación se envía por correo electrónico e incluye un enlace. Caduca a los 7 días. Si no se acepta, sigue pendiente hasta que caduque o el propietario la cancele. Si la dirección ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro. Una persona solo puede pertenecer a un hogar a la vez. (round 1)
- Cuando se quita a una persona del hogar o abandona el hogar, ¿qué pasa con las recetas, el menú y la lista que ella aportó? ¿Y puede el propietario salir o ser quitado? -> En cuanto una persona es quitada o abandona el hogar, pierde el acceso de inmediato. Las recetas que creó se quedan en el hogar. Lo que pasa con el menú y la lista de compra que aportó queda fuera de alcance por ahora. El propietario no puede salir mientras haya otros miembros: primero debe ceder la propiedad a otro miembro. Si el propietario puede ser quitado por alguien más queda fuera de alcance por ahora. (round 1)
- ¿Qué debe ver quien abre un enlace de invitación caducado, cancelado o ya usado? ¿Y si la persona se unió a otro hogar después de recibir la invitación y antes de aceptarla? -> Para quien ya pertenece a otro hogar al aceptar: rechazar la aceptación con un mensaje claro, igual que al enviar la invitación. (round 2)

## Out of scope (chosen by the user)

None.

## Pending proposals and open questions

1. [blocking] ¿Las invitaciones pendientes cuentan para el máximo de 6 personas? ¿Qué ve el propietario si intenta invitar con el hogar completo, y qué ve quien acepta una invitación cuando el hogar se llenó entre el envío y la aceptación?
2. [blocking] ¿Cómo se cede la propiedad? ¿Quién la inicia, debe aceptarla el otro miembro y qué pasa con los permisos del propietario anterior? ¿Puede el propietario abandonar o disolver el hogar si es el único miembro?
3. [blocking] ¿Puede aceptar la invitación una persona que no tiene cuenta, o debe crearla antes? ¿Qué ocurre si acepta con una cuenta cuyo correo no coincide con la dirección invitada?
4. [blocking] ¿Qué debe pasar al invitar a alguien que ya es miembro de este hogar, a una dirección que ya tiene una invitación pendiente o al propio propietario?
5. [non-blocking] ¿Qué debe ver quien abre un enlace de invitación caducado, cancelado o ya usado?
