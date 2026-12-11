# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: solo la persona propietaria del hogar, o también su pareja? -> Cualquiera de las dos personas del hogar puede generar la lista. (round 1)
- ¿Qué debe poder hacer exactamente quien genera la lista? ¿A partir de qué menú y qué contiene la lista resultante? -> The list covers every recipe of the whole planned week. Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 1)
- ¿Qué beneficio buscan las personas del hogar con esta función? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán que la función cumple su objetivo? ¿Qué resultado deben ver para darla por buena? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué entra en el alcance de esta historia y qué queda para la gestión de la lista (#40), por ejemplo editar o marcar productos? -> Esta historia cubre solo obtener la lista a partir del menú. Gestionar la lista queda en #40. (round 1)
- Si se genera la lista varias veces, ¿el hogar tiene una única lista que se sustituye o se conservan varias? ¿La lista pertenece al hogar y la ven ambas personas por igual? -> The household has a single shared shopping list. Either person can generate it and both see the same one. If the menu changes after the list was generated, the user regenerates it on request, and items already marked as bought are kept. (round 2)
- ¿Cómo se tratan los ingredientes con el mismo nombre escrito de forma distinta (mayúsculas, plural, por ejemplo "Tomate" y "tomates") y los que tienen la misma unidad escrita de forma distinta (por ejemplo "g" y "gramos")? ¿Se consideran iguales y se suman? -> Equal ingredients from different recipes are added up in one line when the unit is the same. Different units stay as separate lines; nothing is converted. (round 2)
- Al regenerar la lista, ¿qué pasa con los productos que ya no están en el menú actualizado y con los que cambian de cantidad pero ya estaban marcados como comprados? ¿Se borra la lista anterior cuando empieza una nueva semana? -> If the menu changes after the list was generated, the user regenerates it on request, and items already marked as bought are kept. Adding items by hand, marking as bought and clearing the list belong to sibling story #40. The reply does not say whether the list is deleted when a new week starts. (round 2)
- Si una receta se borra o se modifica después de generar la lista, ¿la lista ya generada cambia o se queda como estaba hasta que se regenere? -> La lista ya generada se queda como estaba y solo se actualiza cuando una de las dos personas la regenera. (round 2)
- ¿Qué debe ver la persona si intenta generar la lista con el menú semanal vacío o si la generación falla? -> If the menu is empty, the user sees a message saying there is nothing to generate. The reply does not cover the case where generation fails. (round 2)
- ¿Qué debe pasar si el menú tiene días sin recetas, si la misma receta aparece varias veces en la semana (¿se multiplican las cantidades?) o si un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity (e.g. "sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. The reply does not explicitly address days without recipes or the same recipe appearing several times. (round 2)
- Al regenerar la lista, ¿qué pasa con los productos que ya no están en el menú actualizado? Y si un producto ya marcado como comprado cambia de cantidad en el menú, ¿qué debe mostrar la lista? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 3)

## Out of scope (chosen by the user)

- ¿La lista generada debe poder consultarse desde el móvil en el supermercado como parte de esta historia? (round 1)
- Tras generar la lista, ¿dónde la ve la persona? ¿Entra en esta historia una visualización básica de la lista generada (aparte de la consulta desde el móvil en el supermercado, que queda fuera)? (round 2)
- Si la misma receta aparece varias veces en la semana, ¿se multiplican las cantidades de sus ingredientes? (round 3)
- Si un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, "2 tomates" y "tomate al gusto"), ¿cómo debe aparecer en la lista? (round 3)
- ¿Los ingredientes con el mismo nombre escrito de forma distinta ("Tomate" y "tomates") y las unidades escritas de forma distinta ("g" y "gramos") se consideran iguales y se suman? (round 3)
- Cuando empieza una nueva semana, ¿la lista anterior se conserva, se borra o se sustituye? (round 3)
- Si la generación de la lista falla, ¿qué debe ver la persona y qué debe pasar con la lista anterior? (round 3)
- ¿Qué debe pasar con los días del menú sin recetas y con las recetas que no tienen ingredientes? (round 3)

## Pending proposals and open questions

None.
