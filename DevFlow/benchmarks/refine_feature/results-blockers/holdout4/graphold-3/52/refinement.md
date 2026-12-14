# Refinement of #52: Send a recipe to someone outside the household

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede enviar una receta a una persona de fuera del hogar: cualquiera de los dos miembros (el titular y su pareja) o solo el titular? -> Cualquiera de los dos miembros del hogar puede enviar una receta. (round 1)
- ¿Quién es la persona que recibe la receta? ¿Tiene que usar la aplicación o puede ser alguien que no la use? -> The person who receives the link does not need an account or the app to see the recipe. (round 1)
- ¿Qué recibe exactamente la persona de fuera: la receta completa (título, ingredientes, pasos y foto) o solo una parte? -> The receiver sees a read-only copy with the title, ingredients, steps and photo; they cannot edit it or see anything else from the household. Private notes the household added to the recipe are never included in what is sent. (round 1)
- ¿Qué beneficio busca el hogar al enviar una receta fuera? Por ejemplo, compartirla con familiares o amistades, o que la otra persona la guarde o la cocine. -> Success is: the household can share a recipe with family or friends without copying it out by hand. (round 1)
- ¿Cómo sabrá el usuario que el envío funcionó? Por ejemplo, ¿la persona recibe la receta y puede leerla, o el usuario ve una confirmación del envío? -> Success is: the household can share a recipe with family or friends without copying it out by hand. (round 1)
- ¿Qué queda dentro del alcance de esta historia? ¿Solo enviar una receta a una persona, o también enviar varias a la vez, recibir recetas de fuera o que la persona de fuera pueda guardarla en su propio libro de recetas? -> Importing a received recipe into another household's book is out of scope for this story. Sending a whole weekly menu or a shopping list to outsiders is out of scope. (round 1)
- ¿La persona de fuera recibe una copia que no cambia aunque el hogar edite o borre después la receta, o sigue viendo la versión actualizada? ¿Hay algún límite de tiempo, o el hogar puede dejar de compartirla? -> The link shows the recipe as it was when it was sent; later changes in the household's recipe are not reflected. A link stops working 30 days after it was sent, and the receiver then sees a message saying the recipe is no longer available. If the recipe is deleted from the household's book, its sent links stop working too. (round 1)
- ¿Cómo envía la receta, paso a paso, el miembro del hogar desde el móvil y qué ve la persona receptora al abrir el enlace en su móvil? -> El miembro del hogar genera un enlace de la receta y lo comparte con la persona que elija. Al abrirlo en el móvil, la persona ve el título, los ingredientes, los pasos y la foto en solo lectura. (round 2)
- Si el hogar edita la receta después de enviarla y la vuelve a enviar, ¿la versión editada se ve solo en el enlace nuevo y el enlace anterior sigue mostrando la versión original? -> El enlace nuevo muestra la versión editada y el enlace anterior sigue mostrando la versión original hasta que caduque. (round 3)

## Out of scope (chosen by the user)

- Si el miembro que envió la receta deja el hogar, ¿siguen funcionando los enlaces que envió? (round 2)
- ¿Qué ve el miembro del hogar si el envío falla, por ejemplo por falta de conexión o porque la receta ya no está disponible? (round 3)
- ¿Qué ve la persona receptora si la receta no tiene foto? (round 3)
- ¿Hay algún límite en las veces que se puede enviar la misma receta o en el número de enlaces activos a la vez de una misma receta? (round 4)
- ¿Puede el hogar dejar de compartir un enlace antes de que pasen los 30 días? (round 4)

## Pending proposals and open questions

1. [blocking] ¿Puede cualquier persona que tenga el enlace abrirlo y reenviarlo a otras personas, o el hogar quiere limitar quién puede verlo? Proposal, pending confirmation: Cualquier persona que tenga el enlace puede abrir la receta y reenviarlo, sin necesidad de cuenta ni de la aplicación.
2. [blocking] Si el hogar vuelve a enviar una receta, ¿se genera siempre un enlace nuevo con su propio plazo de 30 días, sin afectar al plazo del enlace anterior? Proposal, pending confirmation: Cada envío genera un enlace nuevo con su propio plazo de 30 días desde su envío, y el plazo del enlace anterior no cambia.
3. [non-blocking] ¿Qué ve la persona receptora si el enlace no es válido (por ejemplo, está mal escrito) o si la receta ya no existe, además del caso de caducidad? Proposal, pending confirmation: Ve el mismo mensaje que al caducar: que la receta ya no está disponible.
