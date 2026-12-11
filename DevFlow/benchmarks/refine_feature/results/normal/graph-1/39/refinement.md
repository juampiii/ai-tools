# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: solo la persona titular del hogar, o también su pareja? -> Tanto la persona titular como su pareja pueden generar la lista, porque comparten el mismo hogar. (round 1)
- ¿Qué debe contener la lista generada? ¿Se hace con todas las comidas del menú de una semana? ¿Qué debe pasar con los ingredientes que se repiten en varias recetas y con los que no tienen cantidad, como "sal al gusto"? -> Se suman los ingredientes iguales de distintas recetas en una sola línea cuando la unidad es la misma; las unidades distintas se mantienen como líneas separadas, sin convertir nada. Un ingrediente sin cantidad ("sal al gusto") aparece una sola vez, sin número. La lista cubre todas las recetas de toda la semana planificada. (round 1)
- ¿Qué beneficio buscan con esta función? Por ejemplo, ¿ahorrar tiempo al preparar la compra o no olvidar ingredientes en el supermercado? -> El éxito es: las dos personas ya no calculan a mano qué comprar. (round 1)
- ¿Cómo sabrán la persona titular y su pareja que la función cumple lo esperado? ¿Qué resultado concreto deben ver tras generar la lista? -> El éxito es: las dos personas ya no calculan a mano qué comprar. (round 1)
- ¿Qué entra en esta historia y qué queda fuera? ¿Esta historia solo genera la lista, y la gestión posterior (añadir, quitar o marcar productos) queda para la historia #40 "Manage the household shopping list"? -> Esta historia solo cubre la generación de la lista a partir del menú. La gestión posterior de la lista queda en la historia #40. (round 1)
- ¿Qué semana se usa al generar la lista: siempre la semana actual, la siguiente, o la elige la persona usuaria? ¿Y dónde ve el resultado, por ejemplo en el móvil dentro del supermercado? -> The list covers every recipe of the whole planned week. The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 2)
- ¿Cuándo se consideran iguales dos ingredientes (por ejemplo 'tomate' y 'Tomates', con distintas mayúsculas o en plural)? Si un ingrediente aparece con cantidad en una receta y sin cantidad en otra, ¿se muestra solo el total con número, o también una línea sin número? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity (e.g. "sal al gusto") appears once, without a number. (round 2)
- Si se genera la lista otra vez, ¿la nueva lista reemplaza a la anterior, se conserva la anterior o se actualiza? ¿Se pierden los productos que alguien haya añadido o marcado a mano? ¿Ambas personas ven la misma lista guardada? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 2)
- Si después de generar la lista se cambia o se elimina una receta o el menú, ¿la lista ya generada se mantiene tal cual o debe reflejar el cambio? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 2)
- ¿Qué debe ver la persona usuaria si intenta generar la lista y el menú de la semana está vacío o no existe? ¿Y si una receta del menú no tiene ingredientes? -> If the menu is empty, the user sees a message saying there is nothing to generate. (round 2)
- ¿Qué semana se usa al generar la lista: siempre la semana actual, la siguiente, o la elige la persona usuaria? -> La lista cubre todas las recetas de toda la semana planificada. (round 3)
- Si un ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo «sal» y «sal al gusto»), ¿se muestra solo el total con número, o también una línea sin número? -> Un ingrediente sin cantidad ("sal al gusto") aparece una sola vez, sin número. (round 3)
- Al regenerar la lista, si un producto ya marcado como comprado cambia de cantidad o ya no está en el menú, ¿se mantiene tal cual, se ajusta la cantidad o se elimina? -> Los productos ya marcados como comprados se mantienen tal cual al regenerar la lista. (round 3)

## Out of scope (chosen by the user)

- Si la misma receta aparece varias veces en la semana, ¿se cuentan sus ingredientes cada vez que aparece, multiplicando las cantidades? (round 2)
- Si las dos personas generan la lista a la vez, ¿qué debe pasar para que no haya duplicados ni confusión? (round 2)
- ¿Importa el orden o la agrupación de la lista para usarla en el supermercado (por ejemplo, por tipo de producto u orden alfabético)? (round 2)
- ¿Cuándo se consideran iguales dos ingredientes de distintas recetas (por ejemplo «tomate» y «Tomates», con distintas mayúsculas o en plural)? (round 3)
- ¿Qué debe ver la persona usuaria si una receta del menú no tiene ingredientes: se ignora esa receta sin avisar o se le muestra un aviso? (round 3)

## Pending proposals and open questions

None.
