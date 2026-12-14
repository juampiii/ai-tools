# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú semanal: tanto la persona propietaria como su pareja, o solo una de ellas? -> Ambas personas del hogar pueden generar la lista, con los mismos permisos. (round 1)
- ¿Qué debe obtener exactamente la persona al generar la lista? Por ejemplo, ¿todos los ingredientes de todas las recetas del menú de la semana, y qué debe pasar cuando un mismo ingrediente aparece en varias recetas? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. (round 1)
- ¿Cuál es el beneficio principal que buscan con esta función? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán las personas usuarias que la función funciona bien? ¿Qué resultado concreto tendrían que ver en la lista para darla por buena? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué semana del menú se usa para generar la lista (la actual, otra a elegir)? ¿Y esta historia cubre solo la generación de la lista, dejando su gestión posterior (editar, marcar productos, etc.) para #40? -> The list covers every recipe of the whole planned week. Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 1)
- Si la persona genera la lista más de una vez o ya existe una lista, ¿la nueva sustituye a la anterior, se añade o se pregunta qué hacer? ¿Qué pasa con lo añadido a mano o marcado como comprado? ¿Se actualiza la lista si el menú o las recetas cambian después de generarla? ¿Es una única lista compartida por ambas personas? -> La lista de la compra es única y compartida por todo el hogar: cualquiera de las dos personas puede generarla y ambas ven la misma. Si el menú cambia después de generarla, la persona la regenera cuando lo solicite; los productos ya marcados como comprados se mantienen. Añadir productos a mano, marcarlos como comprados y vaciar la lista corresponde a la historia hermana #40. (round 2)
- ¿Qué debe ver la persona si el menú de la semana está vacío o si no se puede generar la lista? -> Si el menú está vacío, la persona ve un mensaje indicando que no hay nada que generar. (round 2)

## Out of scope (chosen by the user)

- ¿Qué semana del menú se usa para generar la lista: siempre la semana actual o la persona puede elegir otra semana? (round 2)
- ¿Cuáles son los pasos de la persona usuaria: desde dónde pide generar la lista, qué ve al terminar y puede usarla de inmediato en el móvil dentro del supermercado? (round 2)
- ¿Qué debe pasar si una receta del menú no tiene ingredientes, si un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra, o si una receta se borra o se modifica después de planificarla? (round 2)
- ¿Cómo debe tratarse un mismo ingrediente escrito de forma distinta en recetas diferentes (por ejemplo, mayúsculas o minúsculas, singular o plural, sinónimos)? ¿Se suma en una sola línea o quedan líneas separadas? (round 3)
- Si una misma receta aparece varias veces en el menú de la semana, ¿se cuentan sus ingredientes cada vez que aparece o solo una vez? (round 3)
- ¿La lista debe seguir algún orden o agrupación al mostrarse (por ejemplo, alfabético o por sección del supermercado), o basta con mostrarla sin un orden concreto? (round 3)

## Pending proposals and open questions

None.
