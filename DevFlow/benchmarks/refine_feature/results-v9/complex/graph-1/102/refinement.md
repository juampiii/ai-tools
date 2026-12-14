# Refinement of #102: Invite people to the household and manage their access

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Qué personas intervienen y con qué papel? En concreto, ¿quién puede invitar a alguien al hogar y quién puede gestionar o retirar el acceso de los demás: solo la persona propietaria o cualquier miembro? -> The person who created the household is its owner. Everyone else is a member. Only the owner can invite people and remove members. (round 1)
- ¿Qué significa concretamente «gestionar su acceso»? Por ejemplo, ¿retirar a un miembro, limitar lo que puede hacer, o ambas cosas? -> Only the owner can invite people and remove members. Members and the owner see the same recipes, menu and shopping list; the owner has no extra powers over the content. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now. (round 1)
- Una vez dentro del hogar, ¿qué puede hacer la persona invitada con las recetas, el menú semanal y la lista de la compra? ¿Lo mismo que la persona propietaria, o menos? -> Toda persona del hogar trabaja sobre las mismas recetas, el mismo menú y la misma lista. (round 1)
- ¿Cuál es el beneficio buscado para el hogar con esta funcionalidad? -> A member can leave the household whenever they want, and the recipes they created stay in the household. Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Cómo sabrán las personas usuarias que la funcionalidad cumple su objetivo? ¿Qué debe poder hacer una persona invitada, y qué deja de poder hacer una persona a la que se le retira el acceso, para dar la historia por buena? -> An invitation is sent to an email address and contains a link; it expires after 7 days. A removed or departed person loses access to everything immediately. Success is: a new person can join with one link and the household can change without losing recipes. (round 1)
- ¿Qué entra en el alcance de esta historia: solo invitar y retirar personas, o también cambiar el papel de alguien ya incluido? ¿Qué queda fuera? -> Only the owner can invite people and remove members. The owner can cancel an invitation that was not accepted yet. The owner cannot leave while the household has other members; they must first hand the ownership to another member. Everything else (notifications, audit history, roles beyond owner and member) is out of scope for now. (round 1)
- ¿Hay un número máximo de personas en un hogar (contando las invitaciones pendientes)? ¿Se puede invitar más de una vez a la misma dirección de correo mientras haya una invitación pendiente, o invitar a alguien que ya es miembro? -> Un hogar puede tener como máximo 6 personas, contando a la propietaria. (round 2)
- ¿Qué ocurre si la persona invitada ya pertenece a otro hogar? ¿Y si abre el enlace con una cuenta o un correo distinto al invitado? -> Una persona solo puede pertenecer a un hogar a la vez. Las invitaciones a una dirección que ya pertenece a otro hogar se rechazan con un mensaje claro. (round 2)

## Out of scope (chosen by the user)

- ¿A qué tipo de personas se va a invitar: solo a quienes viven en el hogar, o también a otras, como familiares o invitados ocasionales? (round 1)
- ¿Qué debe ver la persona invitada si el enlace ha caducado, ya se usó o la propietaria lo canceló? ¿Y qué ve la propietaria si la invitación no puede enviarse, por ejemplo por un correo incorrecto? (round 2)
- ¿Puede volver a ser invitada más adelante una persona que fue retirada o que salió del hogar? (round 2)
- ¿Puede salir del hogar la propietaria si es la única persona que queda? ¿Qué pasa entonces con el hogar y con sus recetas, menú y lista de la compra? (round 3)
- ¿Las invitaciones pendientes cuentan para el máximo de 6 personas? ¿Se puede invitar de nuevo a una dirección que ya tiene una invitación pendiente o que ya es miembro del hogar? (round 5)
- ¿Qué ocurre si alguien abre el enlace de invitación con una cuenta o un correo distinto del invitado? ¿Puede aceptar la invitación igualmente? (round 5)

## Pending proposals and open questions

1. [blocking] ¿Cómo se traspasa la propiedad del hogar? ¿Puede la propietaria traspasarla a cualquier miembro, el miembro debe aceptarla y la antigua propietaria pasa a ser miembro? Proposal, pending confirmation: La propietaria puede traspasar la propiedad a cualquier miembro del hogar; la antigua propietaria pasa a ser miembro y puede salir del hogar después.
