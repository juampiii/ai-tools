# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú semanal: solo quien es titular del hogar, o también su pareja? ¿Los dos ven y usan la misma lista? -> Tanto la persona titular como su pareja pueden generar la lista, y los dos ven y usan la misma lista del hogar. (round 1)
- ¿Qué debe poder hacer exactamente la persona usuaria? Por ejemplo, ¿pedir la lista del menú de una semana y obtener los ingredientes de todas sus recetas reunidos en una sola lista? -> The list covers every recipe of the whole planned week. (round 1)
- ¿Qué beneficio concreto buscan con esto? ¿Qué problema resuelve hoy a la pareja? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán que funciona bien? ¿Qué tiene que ver la persona en la lista para darla por buena? -> Success is: the two people no longer work out by hand what to buy. Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. (round 1)
- ¿Qué entra y qué no entra en este elemento? ¿Solo se genera la lista desde el menú, o también se incluyen la edición y el seguimiento de la lista (marcar lo comprado, añadir artículos a mano)? -> Este elemento cubre solo la generación de la lista desde el menú. La gestión posterior de la lista queda en el elemento #40. (round 1)
- ¿Cómo genera la lista la persona usuaria paso a paso? ¿Siempre se usa la semana planificada actual, la siguiente o una semana a elegir? Al terminar, ¿qué ve: la lista completa en pantalla, lista para usar en el móvil? ¿La lista debe conservar de qué receta viene cada ingrediente? -> The shopping list is shared by the whole household. Either person can generate it and both see the same one. The list covers every recipe of the whole planned week. (round 2)
- Si un ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, 'sal' con 5 g y 'sal al gusto'), ¿cómo debe aparecer en la lista? Y si una misma receta aparece varias veces en la semana, ¿se cuentan sus ingredientes una vez por cada aparición? -> An ingredient without quantity ("sal al gusto") appears once, without a number. (round 2)
- Si una misma unidad está escrita de formas distintas (por ejemplo 'g' y 'gramos'), ¿se consideran la misma unidad y se suman, o se tratan como unidades distintas en líneas separadas? -> Equal ingredients from different recipes are added up in one line when the unit is the same. Different units stay as separate lines; nothing is converted. (round 2)
- Si se vuelve a generar la lista para la misma semana, ¿la lista anterior se sustituye, se actualiza o se conserva? ¿Qué pasa con las listas de semanas pasadas: se guardan o se descartan? -> If the menu changes after the list was generated, the user regenerates it on request. Items already marked as bought are kept. (round 2)
- Si después de generar la lista se cambia el menú, o se modifica o elimina una receta, ¿qué pasa con la lista ya generada? Y si la pareja deja el hogar, ¿mantiene el acceso a la lista? -> If the menu changes after the list was generated, the user regenerates it on request. Items already marked as bought are kept. (round 2)
- ¿Qué debe ver la persona si intenta generar la lista y la semana no tiene recetas planificadas? ¿Y si la generación falla? -> If the menu is empty, the user sees a message saying there is nothing to generate. (round 2)
- ¿Qué semana se usa al generar la lista: siempre la semana planificada actual, la siguiente, o la persona elige cuál? -> La lista cubre todas las recetas de la semana planificada completa. (round 3)
- Si un ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo 'sal' 5 g y 'sal al gusto'), ¿cómo debe aparecer en la lista: una línea con la cantidad, una línea con la cantidad y otra sin número, o de otra forma? -> Los ingredientes iguales de recetas distintas se suman en una sola línea cuando la unidad es la misma; con unidades distintas, cada una va en su propia línea, sin convertir nada. Un ingrediente sin cantidad ("sal al gusto") aparece una sola vez, sin número. (round 3)
- Al regenerar la lista de una semana, ¿la lista anterior se sustituye por la nueva, conservando lo ya marcado como comprado? ¿Y qué pasa con las listas de semanas pasadas: se guardan o se descartan? -> Si el menú cambia después de generar la lista, el usuario la regenera cuando lo pida, y se conservan los elementos ya marcados como comprados. (La respuesta no indica qué ocurre con las listas de semanas pasadas.) (round 3)
- ¿De qué semana se genera la lista: siempre la semana actual, siempre la siguiente, o la persona elige la semana al generarla? -> The list covers every recipe of the whole planned week. (round 5)

## Out of scope (chosen by the user)

- ¿Cuándo se consideran 'iguales' dos ingredientes para sumarlos? Por ejemplo, ¿se ignoran mayúsculas y minúsculas, y se tratan como el mismo 'tomate' y 'tomates' o nombres parecidos? (round 2)
- ¿Qué debe ocurrir si una receta del menú no tiene ingredientes? ¿Y si las dos personas generan la lista a la vez para la misma semana? (round 2)
- Al terminar de generar la lista, ¿qué debe ver exactamente la persona en el móvil? Por ejemplo, ¿la lista completa en pantalla, lista para usar en el supermercado? (round 3)
- Si la generación de la lista falla, ¿qué mensaje debe ver la persona y qué puede hacer a continuación? (round 3)
- Si una misma receta aparece varias veces en la semana (por ejemplo, la misma comida el lunes y el jueves), ¿sus ingredientes se cuentan una vez por cada aparición o solo una vez en total? (round 4)
- ¿Qué ocurre con la lista de una semana ya pasada cuando se genera la de una semana nueva: se conserva, se archiva o se descarta? (round 4)
- Si la pareja deja el hogar, ¿mantiene el acceso a la lista compartida o lo pierde? ¿Qué pasa con la lista en ese caso? (round 5)

## Pending proposals and open questions

None.
