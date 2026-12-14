# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 6

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: tanto la persona titular como su pareja, con los mismos permisos, o solo una de ellas? -> Tanto la persona titular como su pareja pueden generar la lista, con los mismos permisos, a partir del menú de su hogar compartido. (round 1)
- ¿Qué debe contener la lista generada? -> La lista reúne los ingredientes de todas las recetas incluidas en el menú semanal. (round 1)
- ¿De qué semana se genera la lista: solo de la semana en curso, de la próxima o de cualquier semana que elijan? -> The list covers every recipe of the whole planned week. (round 1)
- ¿Cómo sabrán la persona titular y su pareja que la función cumple lo esperado? ¿Qué resultado concreto consideran aceptable? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Esta historia cubre solo la generación de la lista, o también modificarla y marcar lo comprado? -> Esta historia cubre solo generar la lista desde el menú; gestionarla (añadir, quitar, marcar) pertenece a #40. (round 1)
- ¿Qué beneficio buscan la persona titular y su pareja al generar la lista a partir del menú, en lugar de escribirla a mano? -> Que las dos personas ya no tengan que calcular a mano qué comprar. La lista cubre todas las recetas de toda la semana planificada. (round 2)
- Paso a paso, ¿qué hace la persona para generar la lista (por ejemplo, pulsar un botón desde el menú semanal) y qué ve como resultado inmediato? ¿Debe poder consultar la lista generada, aunque su uso desde el móvil quede fuera de esta historia? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. The list covers every recipe of the whole planned week. (round 3)
- Si un mismo ingrediente aparece en varias recetas, ¿debe aparecer una sola vez con las cantidades sumadas? ¿Qué se muestra si las unidades son distintas (por ejemplo, gramos y cucharadas) o si el ingrediente no tiene cantidad (por ejemplo, "sal al gusto")? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity (e.g. "sal al gusto") appears once, without a number. (round 3)
- Si el menú semanal cambia después de generar la lista, ¿se puede volver a generar? Al hacerlo, ¿la nueva lista sustituye a la anterior, se añade a ella o se crea otra lista aparte? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 3)
- Al volver a generar la lista, ¿qué ocurre con lo que ya existía en ella (elementos añadidos a mano o ya marcados como comprados)? ¿Y qué pasa con una lista ya generada si después se modifica o elimina una receta? -> Regenerating on request keeps items already marked as bought. Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 3)
- ¿Qué debe ver la persona si el menú de la semana está vacío, si alguna receta del menú no tiene ingredientes o si la lista no se puede generar? -> If the menu is empty, the user sees a message saying there is nothing to generate. (round 3)
- Si la pareja y la persona titular generan la lista a la vez, ¿qué resultado esperan ver: una sola lista o dos? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 3)
- Si se modifica o elimina una receta, o cambia el menú, después de generar la lista, ¿qué debe mostrar la lista ya generada hasta que alguien la regenere? -> La lista permanece tal como se generó hasta que la persona titular o su pareja la regeneren. (round 4)
- Si un elemento ya marcado como comprado deja de estar en el menú al regenerar la lista, ¿se conserva o se quita? -> Se conserva, porque los elementos ya marcados como comprados se mantienen al regenerar. (round 4)
- Si la lista no se puede generar por algún motivo, ¿qué debe ver la persona y qué puede hacer a continuación? Además, si una receta del menú no tiene ingredientes, ¿se ignora sin avisar o se avisa de cuál es? -> If the menu is empty, the user sees a message saying there is nothing to generate. (round 5)

## Out of scope (chosen by the user)

- ¿Se espera poder ver y usar la lista generada desde el móvil dentro del alcance de esta historia? (round 1)
- Si la misma receta se repite varias veces en la semana, ¿se multiplican las cantidades de sus ingredientes? (round 3)
- Si un mismo ingrediente está escrito de forma distinta en dos recetas (por ejemplo, "tomate" y "tomates"), ¿debe tratarse como el mismo ingrediente o como dos distintos? (round 3)
- Al volver a generar la lista, ¿qué pasa con los elementos que se hubieran añadido a mano? ¿Se conservan junto a los ingredientes del menú o se quitan? (round 4)
- Si un elemento ya marcado como comprado cambia de cantidad al regenerar la lista (por ejemplo, porque se añade otra receta con ese ingrediente), ¿qué debe ver la persona? (round 4)
- Si un mismo ingrediente aparece en una receta con cantidad y en otra sin cantidad (por ejemplo, "1 cucharadita de sal" y "sal al gusto"), ¿cómo debe aparecer en la lista? (round 4)
- Si la lista no se puede generar por un motivo distinto a que el menú esté vacío, ¿qué debe ver la persona y qué puede hacer a continuación (por ejemplo, reintentar)? (round 6)
- Si una receta del menú no tiene ingredientes, ¿se ignora sin avisar o se avisa a la persona de cuál es? (round 6)

## Pending proposals and open questions

None.
