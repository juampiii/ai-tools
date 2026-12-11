# Refinement of #102: Invite people to the household and manage their access

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Cuál es el beneficio buscado con esta historia? -> Las personas que viven juntas trabajan sobre las mismas recetas, el mismo menú y la misma lista de la compra. (round 1)
- ¿Quién puede invitar personas al hogar y gestionar su acceso: solo la persona propietaria, o también su pareja y cualquier otro miembro? -> Solo la persona propietaria puede invitar personas al hogar y quitar a miembros. Los demás miembros no pueden hacerlo. (round 2)
- ¿Qué puede hacer exactamente esa persona? Además de invitar, ¿qué significa «gestionar el acceso»: quitar a un miembro del hogar, limitar lo que puede hacer cada miembro, u otra cosa? -> Además de invitar y quitar miembros, la persona propietaria puede cancelar invitaciones que aún no se hayan aceptado. No tiene más poderes sobre el contenido: ve las mismas recetas, menú y lista de la compra que el resto. Limitar qué puede hacer cada miembro queda fuera del alcance por ahora. (round 2)
- ¿Cuál es el alcance? ¿El hogar sigue limitado a dos personas, o puede tener más miembros? ¿Entra en esta historia la salida o eliminación de miembros? -> El hogar puede tener hasta 6 personas, incluida la propietaria. Sí entran en el alcance la salida y la eliminación de miembros: un miembro puede salir cuando quiera y sus recetas se quedan en el hogar; la propietaria no puede salir mientras haya otros miembros, por lo que antes debe ceder la propiedad a otro miembro. Quien sale o es eliminado pierde el acceso de inmediato. (round 2)
- ¿Cómo se invita a una persona al hogar (por qué dato se dirige la invitación, por ejemplo correo o enlace) y cómo la acepta o la rechaza la persona invitada? -> Las invitaciones se envían a una dirección de correo electrónico e incluyen un enlace. Cómo acepta o rechaza la persona invitada queda fuera de alcance por ahora. (round 3)
- ¿Las invitaciones caducan? Si es así, ¿a los cuántos días, y qué ocurre cuando la persona invitada rechaza una invitación o intenta aceptar una que está cancelada o caducada? -> Sí, las invitaciones caducan a los 7 días. La propietaria puede cancelar una invitación que aún no se haya aceptado. Qué ocurre si la persona invitada rechaza una invitación o intenta aceptar una cancelada o caducada queda fuera de alcance por ahora. (round 3)
- ¿Las invitaciones pendientes cuentan para el límite de 6 personas? ¿Qué debe ocurrir si la propietaria intenta invitar, o una persona intenta aceptar, cuando el hogar ya está completo? -> El límite de 6 personas incluye a la propietaria. Cuánto cuentan las invitaciones pendientes para ese límite, y qué ocurre si el hogar ya está completo, queda fuera de alcance por ahora. (round 3)
- ¿Cómo cede la propietaria la propiedad a otro miembro? ¿Debe aceptarla el nuevo propietario y qué pasa con los poderes de la propietaria anterior? -> La propietaria debe ceder la propiedad a otro miembro antes de poder salir del hogar mientras queden otros miembros. Si el nuevo propietario debe aceptarla, y qué pasa con los poderes de la propietaria anterior, queda fuera de alcance por ahora. (round 3)
- Además de las recetas, ¿qué pasa con el resto de lo que aportó quien sale o es eliminado (menú y elementos de la lista de la compra)? -> Las recetas creadas por quien sale se quedan en el hogar. Qué ocurre con el menú y los elementos de la lista de la compra que aportó queda fuera de alcance por ahora. (round 3)

## Out of scope (chosen by the user)

- ¿Qué debe ocurrir cuando la propietaria escribe una dirección de correo electrónico no válida o mal formada al invitar? (round 4)
- ¿Qué debe ocurrir cuando la propietaria invita a una dirección de correo que ya pertenece a un miembro del hogar? (round 4)

## Pending proposals and open questions

None.
