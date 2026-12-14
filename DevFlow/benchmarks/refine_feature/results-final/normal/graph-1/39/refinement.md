# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: tanto la persona propietaria como su pareja, con los mismos permisos? -> Ambas personas del hogar pueden generar la lista, con los mismos permisos. (round 1)
- ¿Qué debe obtener exactamente la persona al generar la lista a partir del menú semanal? -> Una lista con los ingredientes de todas las recetas planificadas en el menú de la semana. (round 1)
- ¿Qué beneficio busca la pareja con esta función? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán que la función cumple su objetivo? ¿Qué resultado concreto deben ver para darla por buena? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Qué periodo del menú cubre la lista (la semana completa u otro)? ¿La edición posterior de la lista queda fuera? -> Esta historia cubre solo la generación de la lista desde el menú semanal. La gestión posterior de la lista queda para la historia #40. (round 1)
- ¿Qué semana cubre la lista: la semana actual, la siguiente o la que la persona elija? Y al terminar, ¿qué ve la persona y se guarda la lista para que ambas la vean? -> There is a single shared household list. Either person can generate it and both see the same one. It covers every recipe of the whole planned week. (round 2)
- Si un mismo ingrediente aparece en varias recetas, o la misma receta está varias veces en el menú, ¿se suman las cantidades en una sola línea? ¿Qué se hace cuando el mismo ingrediente viene en unidades distintas? -> Equal ingredients from different recipes (or the same recipe repeated in the menu) are added up into one line when the unit is the same. Different units stay as separate lines; nothing is converted. (round 2)
- ¿Cómo se muestran los ingredientes sin cantidad, como "sal al gusto"? ¿Aparecen en la lista como una línea sin cantidad? -> Los ingredientes sin cantidad aparecen en la lista como una línea solo con su nombre, sin número. (round 2)
- Si se genera la lista otra vez, o el menú cambia después de generarla, ¿la lista anterior se reemplaza, se añade a ella o se crea otra? -> If the menu changes after the list was generated, the user regenerates the list on request. Items already marked as bought are kept. (round 2)
- Si se modifica o elimina una receta, o cambia el menú, después de generar la lista, ¿la lista ya generada cambia o se queda tal cual? ¿Qué pasa con los elementos que ya estuvieran marcados o añadidos a mano? -> The generated list does not change on its own when a recipe is edited or deleted or the menu changes; the user regenerates it on request. Items already marked as bought are kept. Adding items by hand, marking items as bought and clearing the list belong to story #40. (round 2)
- ¿Qué debe ver la persona si el menú de la semana está vacío o si no se puede generar la lista? -> If the weekly menu is empty, the user sees a message saying there is nothing to generate. (round 2)
- Si ambas personas generan la lista a la vez, ¿qué debe ocurrir? ¿Se excluyen de la lista los ingredientes que ya se tienen en casa? -> Both people share the same list, so simultaneous generation is covered by the single shared list (see question 1). Subtracting ingredients the household already has at home is NOT done in this story; it is out of scope. (round 2)
- Al volver a generar la lista, ¿qué pasa con los elementos que no están marcados como comprados y con los añadidos a mano: se sustituyen por el nuevo resultado o se conservan? -> On regeneration, the list is only rebuilt when the user asks for it after the menu changes. Items already marked as bought are kept. Adding items by hand, marking items as bought, and clearing the list belong to sibling story #40. (round 3)
- Si un ingrediente ya marcado como comprado sigue en el menú al regenerar la lista, ¿aparece otra vez como una línea nueva o se queda solo la línea ya comprada? -> Regeneration only happens on the user's request after the menu changes. An ingredient already marked as bought is kept, so its bought line stays and is not added again as a new line. (round 3)
- Si un ingrediente sin cantidad (como "sal al gusto") aparece en varias recetas, ¿sale en una sola línea con su nombre? -> Un ingrediente sin cantidad que aparece en varias recetas sale en una sola línea, solo con su nombre. (round 3)

## Out of scope (chosen by the user)

- ¿Qué debe ocurrir si una receta planificada no tiene ingredientes? (round 2)
- Si el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra, ¿se muestran como dos líneas o como una sola? (round 3)
- ¿Se consideran el mismo ingrediente los nombres que solo difieren en mayúsculas o en singular y plural (por ejemplo "Tomate" y "tomates")? (round 3)

## Pending proposals and open questions

None.
