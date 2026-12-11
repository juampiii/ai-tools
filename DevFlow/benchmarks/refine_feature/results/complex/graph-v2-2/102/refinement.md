# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso: solo la persona propietaria, o también su pareja y otros miembros? -> Solo la persona propietaria del hogar puede invitar y gestionar el acceso de los demás miembros. (round 1)
- ¿Qué significa exactamente «gestionar el acceso»? Por ejemplo: ¿solo invitar y quitar a personas del hogar, o también dar a cada miembro permisos distintos? -> «Gestionar el acceso» significa invitar por email (la invitación caduca a los 7 días), cancelar invitaciones aún no aceptadas y quitar miembros. Dar permisos distintos a cada miembro queda fuera de alcance por ahora: solo existen propietario y miembro. (round 1)
- ¿Qué beneficio concreto se busca con esta historia? -> Que una persona nueva pueda unirse con un solo enlace y que el hogar pueda cambiar de miembros sin perder las recetas. (round 1)
- ¿Qué entra en el alcance? ¿El hogar puede pasar de dos personas a más? Si es así, ¿hay un máximo de miembros? ¿Entra también quitar a una persona del hogar? -> Entra en el alcance que el hogar pase de dos personas a más, con un máximo de 6 miembros incluido el propietario, y también quitar a una persona. La persona que sale pierde el acceso de inmediato, pero sus recetas se quedan en el hogar. El propietario no puede salir mientras haya otros miembros; antes debe ceder la propiedad a otro miembro. Una persona solo puede pertenecer a un hogar a la vez, y las invitaciones a direcciones que ya pertenecen a otro hogar se rechazan con un mensaje claro. Quedan fuera de alcance las notificaciones, el historial de auditoría y los roles distintos de propietario y miembro. (round 1)
- ¿La cesión de la propiedad forma parte de esta historia? Si es así, ¿quién la inicia, el nuevo propietario debe aceptarla y qué rol tiene después el antiguo propietario? -> El propietario debe ceder la propiedad a otro miembro antes de poder salir del hogar. Fuera de alcance por ahora: quién inicia la cesión, si el nuevo propietario debe aceptarla y qué rol tiene el antiguo propietario después. (round 2)
- ¿Un miembro que no es propietario puede abandonar el hogar por sí mismo, o solo el propietario puede quitarlo? -> Sí. Un miembro que no es propietario puede abandonar el hogar cuando quiera, y sus recetas se quedan en el hogar. Solo el propietario puede quitar miembros. (round 2)

## Out of scope (chosen by the user)

- ¿Las invitaciones pendientes cuentan para el máximo de 6 miembros? ¿Qué ocurre si el propietario intenta invitar, o alguien intenta aceptar, cuando el hogar ya está completo? (round 2)
- ¿Una persona invitada que aún no tiene cuenta puede crear su cuenta y unirse al hogar en el mismo flujo con el enlace, o debe tener ya una cuenta? (round 2)
- ¿Qué debe ver la persona que abre un enlace de invitación caducado, cancelado o ya usado? ¿Puede el propietario enviar una nueva invitación al mismo email? (round 2)

## Pending proposals and open questions

None.
