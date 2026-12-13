# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú: solo quien creó el menú, o cualquiera de las dos personas del hogar (la persona titular y su pareja)? -> Cualquiera de las dos personas del hogar puede generar la lista, con los mismos permisos. (round 1)
- ¿Qué debe hacer exactamente la persona al generar la lista? ¿De qué menú se toma: de la semana actual, de una semana que elija, o de varias? ¿Qué debe contener la lista resultante? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. (round 1)
- ¿Cómo sabrán las personas del hogar que la función funciona bien? ¿Qué resultado concreto da la historia por buena? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Hasta dónde llega esta historia? ¿Solo cubre generar la lista, o también incluye modificarla, marcar productos como comprados o añadir productos sueltos? -> Esta historia solo cubre generar la lista desde el menú. Modificarla y gestionarla queda en la historia #40. (round 1)
- ¿Qué beneficio buscan las personas del hogar con esta función? -> Ahorrar a las dos personas el trabajo de calcular a mano qué comprar para el menú de la semana. (round 2)
- ¿Qué semana se toma al generar la lista: siempre la semana actual del menú o la persona puede elegir otra? ¿Y se tienen en cuenta las raciones o personas de cada receta al sumar cantidades, o se suma la cantidad tal como está escrita en la receta? -> The list covers every recipe of the whole planned week. (round 3)
- Si ya existe una lista generada y la persona vuelve a generarla, ¿qué debe pasar: se reemplaza la anterior, se añade a ella o se conservan varias listas? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 3)
- Si el menú cambia después de generar la lista (se añade, quita o cambia una receta, o se borra el menú), ¿la lista se actualiza sola o se queda como estaba hasta que alguien la genere de nuevo? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 3)
- Al generar de nuevo la lista, ¿qué ocurre con lo que ya había en ella, como los productos añadidos a mano o los marcados como comprados: se conservan o se pierden? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 3)
- ¿Qué debe ver la persona si no se puede generar la lista, por ejemplo porque el menú de la semana está vacío o porque falla la generación? -> If the menu is empty, the user sees a message saying there is nothing to generate. (round 3)
- ¿Qué debe pasar cuando el mismo ingrediente está escrito con nombres ligeramente distintos (mayúsculas, plural), o cuando tiene cantidad en una receta y no la tiene en otra (por ejemplo «sal» y «sal al gusto»)? ¿Se unen en una línea o quedan como líneas separadas? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. (round 3)

## Out of scope (chosen by the user)

- ¿Cómo es el recorrido paso a paso? Tras pulsar «generar lista» desde el menú semanal, ¿qué ve la persona y puede revisar el resultado antes de usarlo en el supermercado? (round 3)
- Si una receta aparece varias veces en la semana, ¿sus ingredientes se cuentan cada vez que aparece (por ejemplo, si se cocina dos veces, se compra el doble)? (round 4)

## Pending proposals and open questions

None.
