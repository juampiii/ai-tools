# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quién puede invitar a personas al hogar y gestionar su acceso: solo la persona propietaria, o también su pareja y otros miembros? -> Solo la persona propietaria, quien creó el hogar. El resto son miembros. Solo la propietaria puede invitar personas y retirar miembros. (round 1)
- ¿Qué puede hacer exactamente quien gestiona el acceso: invitar, retirar a una persona, cambiar lo que cada una puede hacer, o varias de estas cosas? -> Solo la propietaria puede invitar personas y retirar miembros, y puede cancelar una invitación que aún no fue aceptada. Notificaciones, historial de auditoría y roles distintos de propietaria y miembro quedan fuera de alcance por ahora. (round 1)
- ¿Qué pueden hacer las personas invitadas en el hogar? ¿Trabajan con las mismas recetas, el mismo menú y la misma lista de la compra que la persona propietaria, o tienen un acceso distinto? -> Las personas invitadas al hogar trabajan sobre las mismas recetas, el mismo menú y la misma lista de la compra que el resto del hogar. (round 1)
- ¿Cómo sabrá el hogar que la funcionalidad funciona? ¿Qué situación concreta debe poder verse al terminar (por ejemplo, que una persona invitada entre en el hogar y vea sus recetas, menú y lista)? -> Éxito: una nueva persona puede unirse con un solo enlace y el hogar puede cambiar sin perder recetas. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Solo invitar a nuevas personas, o también retirarlas y cambiar su acceso? ¿Hay un número máximo de personas por hogar? -> Entra en alcance invitar personas y retirar miembros, solo para la propietaria. Un hogar puede tener como máximo 6 personas, incluida la propietaria. Notificaciones, historial de auditoría y roles distintos de propietaria y miembro quedan fuera de alcance por ahora. (round 1)
- ¿Cómo es paso a paso el proceso? ¿Cómo invita la propietaria, qué hace la persona invitada para unirse y cómo retira la propietaria a un miembro? -> Only the owner can invite people and remove members. An invitation is sent to an email address and contains a link; it expires after 7 days. (round 2)
- ¿Cuánto tiempo es válida una invitación? ¿Su enlace sirve para una sola persona o para varias? ¿Puede una persona pertenecer a más de un hogar a la vez? ¿Se puede invitar de nuevo a alguien ya invitado o que ya es miembro? -> An invitation is sent to an email address and contains a link; it expires after 7 days. A person can belong to only one household at a time. Invitations for an address that already belongs to another household are rejected with a clear message. (round 2)
- ¿Qué ocurre con una invitación cuando caduca, se cancela o se acepta? ¿Puede un miembro dejar el hogar por sí mismo? ¿Qué pasa si la propietaria quiere dejar el hogar o traspasar la propiedad a otra persona? -> An invitation is sent to an email address and contains a link; it expires after 7 days. The owner can cancel an invitation that was not accepted yet. A member can leave the household whenever they want, and the recipes they created stay in the household. The owner cannot leave while the household has other members; they must first hand the ownership to another member. (round 2)
- Cuando se retira a un miembro, ¿pierde el acceso de inmediato? ¿Qué pasa con las recetas, menús y listas que esa persona creó o editó? ¿Conserva alguna copia? -> A member can leave the household whenever they want, and the recipes they created stay in the household. A removed or departed person loses access to everything immediately. (round 2)
- ¿Las invitaciones pendientes cuentan para el máximo de 6 personas? ¿Qué debe pasar si dos personas aceptan a la vez la última plaza, o si se retira a un miembro mientras usa la aplicación? -> A removed or departed person loses access to everything immediately. (round 2)
- Cuando una persona es retirada o se va, ¿los menús y las listas de la compra que creó o editó se quedan en el hogar, igual que las recetas? ¿Conserva ella alguna copia de algo? -> Una persona puede abandonar el hogar cuando quiera y las recetas que creó se quedan en el hogar. Una persona retirada o que se ha ido pierde el acceso a todo de inmediato. Los miembros y el propietario ven las mismas recetas, el mismo menú y la misma lista de la compra, y el propietario no tiene más poderes sobre el contenido. (round 3)
- Si se retira a un miembro mientras está usando la aplicación, ¿qué debe ocurrir en ese momento? -> El miembro retirado pierde el acceso de inmediato y no puede seguir trabajando con las recetas, el menú ni la lista del hogar. (round 3)

## Out of scope (chosen by the user)

- ¿Cuál es el beneficio principal que se busca con esta funcionalidad? (round 1)
- ¿La persona invitada necesita tener una cuenta previa o se crea al unirse? ¿Qué datos se le piden para identificarla? (round 2)
- ¿Qué mensaje debe ver quien abre un enlace caducado, cancelado o ya usado, o quien intenta unirse a un hogar que ya tiene 6 personas? ¿Qué ve una persona retirada que intenta entrar? (round 2)
- ¿Las invitaciones pendientes, aún no aceptadas, cuentan para el máximo de 6 personas del hogar? (round 3)
- ¿El enlace de una invitación sirve solo para la persona a la que se envió el correo o para cualquiera que lo abra? (round 3)
- Si dos personas aceptan a la vez la última plaza libre, ¿quién entra y qué se le dice a la otra? (round 3)
- ¿Se puede invitar de nuevo a una dirección que ya tiene una invitación pendiente o que ya es miembro de este hogar? ¿Qué debe ocurrir en cada caso? (round 3)
- Si la propietaria es la única persona del hogar y quiere irse, ¿qué pasa con el hogar y su contenido (recetas, menú y lista)? (round 4)

## Pending proposals and open questions

None.
