# Refinement of #52: Send a recipe to someone outside the household

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede enviar una receta fuera del hogar: solo el propietario, o también su pareja? -> Either person in the household can send any recipe from the shared recipe book. (round 1)
- ¿Quién es la persona que la recibe: alguien que no usa la aplicación, alguien que sí la usa en otro hogar, o ambos casos? -> The person who receives the link does not need an account or the app to see the recipe. Importing a received recipe into another household's book is out of scope for this story. (round 1)
- ¿Qué recibe exactamente la persona destinataria: la receta completa (título, ingredientes, pasos y foto opcional) o solo una parte? -> The receiver sees a read-only copy with the title, ingredients, steps and photo; they cannot edit it or see anything else from the household. Private notes the household added to the recipe are never included in what is sent. (round 1)
- ¿Qué beneficio busca quien envía la receta con esta función? -> Success is: the household can share a recipe with family or friends without copying it out by hand. (round 1)
- ¿Qué queda dentro del alcance? Por ejemplo: ¿se puede enviar a una sola persona o a varias a la vez, y la persona destinataria puede guardar la receta en su propio recetario? -> Importing a received recipe into another household's book is out of scope for this story. Sending a whole weekly menu or a shopping list to outsiders is out of scope. (round 1)
- ¿Hay límites o reglas de privacidad? Por ejemplo: si luego se edita o se borra la receta en el hogar, ¿lo que recibió la otra persona cambia o permanece como estaba, y el acceso de esa persona caduca o es permanente? -> Private notes the household added to the recipe are never included in what is sent. The link shows the recipe as it was when it was sent; later changes in the household's recipe are not reflected. A link stops working 30 days after it was sent, and the receiver then sees a message saying the recipe is no longer available. If the recipe is deleted from the household's book, its sent links stop working too. (round 1)
- Paso a paso, ¿cómo envía la receta quien la envía: elige la receta, obtiene un enlace y lo comparte por el medio que quiera (mensajería, copiar el enlace), o la app lo envía a una persona concreta? -> Quien envía elige la receta, obtiene un enlace y lo comparte por el medio que quiera, como mensajería o copiando el enlace. (round 2)

## Out of scope (chosen by the user)

- ¿Cómo sabrá quien envía que el envío funcionó: por ejemplo, un aviso de que se envió, o la confirmación de que la otra persona la recibió o la abrió? (round 1)
- ¿Puede el hogar anular un enlace enviado antes de los 30 días? ¿Puede ver qué recetas ha enviado y cuáles siguen activas? (round 2)
- ¿Qué ve quien recibe el enlace si la receta no tiene foto? (round 2)
- Si el hogar deja de existir, ¿qué pasa con los enlaces ya enviados: siguen funcionando hasta los 30 días o dejan de funcionar al momento? (round 2)

## Pending proposals and open questions

1. [blocking] ¿Se puede enviar la misma receta varias veces o a varias personas? Si se envía de nuevo, ¿se crea un enlace nuevo con sus propios 30 días que refleja la versión actual de la receta? Proposal, pending confirmation: Cada vez que se envía una receta se crea un enlace nuevo, con sus propios 30 días de vigencia, que muestra la receta tal como está en ese momento. Los enlaces enviados antes no cambian y siguen su propia caducidad.
2. [blocking] Si quien recibe el enlace lo reenvía a otras personas, ¿está bien que cualquiera que tenga el enlace pueda ver la receta durante los 30 días?
