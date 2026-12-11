# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso, y qué tipos de persona (roles) habrá en el hogar? -> Solo la persona propietaria (quien creó el hogar) puede invitar a personas y quitar miembros. Por ahora solo hay dos tipos: propietario y miembro. (round 1)
- ¿Qué significa «gestionar su acceso»? Por ejemplo: quitar a una persona del hogar, cambiar lo que puede hacer, o ambas cosas. -> «Gestionar su acceso» significa invitar a personas, cancelar invitaciones pendientes y quitar miembros. Cambiar lo que puede hacer cada persona (roles adicionales) queda fuera de alcance. Además, un miembro puede salir del hogar cuando quiera, y el propietario debe traspasar la propiedad antes de poder salir si hay otros miembros. (round 1)
- ¿Cuál es el beneficio buscado para el hogar al poder invitar a más personas? -> Que más personas que viven juntas puedan compartir las mismas recetas, el menú y la lista de la compra, con un máximo de 6 personas incluido el propietario. (round 1)
- ¿Cómo sabremos desde el negocio que esta historia funciona? ¿Qué debería poder comprobar una persona del hogar al terminar? -> Lo sabremos si una nueva persona puede unirse al hogar con un solo enlace de invitación, y si el hogar puede cambiar de miembros sin perder ninguna receta. (round 1)
- ¿Qué entra y qué queda fuera de esta historia? Por ejemplo, ¿hay un número máximo de personas en el hogar, o la historia incluye solo invitar y quitar personas? -> Entra: invitar por email con enlace (caduca a los 7 días), cancelar invitaciones no aceptadas, quitar miembros, salir del hogar, traspasar la propiedad, el límite de 6 personas, que cada persona esté en un solo hogar y el rechazo de invitaciones a direcciones que ya pertenecen a otro hogar. Queda fuera: notificaciones, historial de auditoría y roles distintos de propietario y miembro. (round 1)
- Cuando una persona sale del hogar o el propietario la quita, ¿pierde de inmediato el acceso a las recetas, el menú y la lista de la compra? ¿Lo que creó se queda en el hogar o se lleva una copia? -> La persona pierde el acceso de inmediato, todo lo que creó se queda en el hogar y no se lleva ninguna copia. (round 2)
- ¿Qué mensaje debe ver el propietario si intenta invitar a un email que ya pertenece a otro hogar o si el hogar ya tiene 6 personas? -> Si el email ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro. El mensaje cuando el hogar ya tiene 6 personas está fuera de alcance por ahora. (round 3)
- ¿Qué debe ver la persona invitada si abre un enlace caducado, cancelado o ya usado, o si ya pertenece a otro hogar? -> Si el email invitado ya pertenece a otro hogar, la invitación se rechaza con un mensaje claro. Qué ve la persona al abrir un enlace caducado, cancelado o ya usado está fuera de alcance por ahora. (round 3)
- ¿Qué ocurre si el propietario invita a un email que ya es miembro de su propio hogar, o que es el suyo? ¿Se rechaza la invitación y con qué mensaje? -> La invitación se rechaza con un mensaje claro que indica que esa persona ya forma parte del hogar. (round 4)

## Out of scope (chosen by the user)

- Una vez dentro del hogar, ¿qué puede hacer una persona invitada con las recetas, el menú semanal y la lista de la compra: solo verlos o también modificarlos? (round 1)
- ¿Cómo elige el propietario a la persona que recibe la propiedad en un traspaso, y debe esa persona aceptarlo antes de que sea efectivo? (round 3)
- Si el propietario quiere salir del hogar y no hay otros miembros, o quiere eliminar el hogar, ¿qué ocurre con el hogar y con sus recetas, menú y lista de la compra? (round 3)
- ¿Las invitaciones pendientes (enviadas y aún no aceptadas ni caducadas) cuentan para el límite de 6 personas? (round 3)
- Si la persona que abre el enlace de invitación usa un email distinto al invitado, ¿puede unirse al hogar o se rechaza? (round 3)
- ¿Se puede invitar dos veces al mismo email mientras hay una invitación pendiente? ¿Puede el propietario reenviar una invitación, por ejemplo cuando ha caducado? (round 3)

## Pending proposals and open questions

None.
