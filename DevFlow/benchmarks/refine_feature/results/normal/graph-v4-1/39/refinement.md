# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú semanal: solo la persona propietaria, o también su pareja? -> Cualquiera de las dos personas del hogar puede generar la lista, y ambas ven la misma lista compartida. (round 1)
- ¿Qué debe hacer exactamente la generación? ¿Debe reunir los ingredientes de todas las recetas del menú de una semana en una única lista? ¿De qué semana: la actual, la siguiente o la que se elija? -> La generación reúne en una sola lista los ingredientes de todas las recetas de la semana planificada. Los ingredientes iguales con la misma unidad se suman en una línea; las unidades distintas quedan en líneas separadas, sin conversión. Un ingrediente sin cantidad (p. ej. "sal al gusto") aparece una vez, sin número. Si el menú cambia después, se regenera la lista a petición, y los productos ya marcados como comprados se mantienen. Qué semana concreta (actual, siguiente o elegida) queda fuera de alcance por ahora. (round 1)
- ¿Qué beneficio buscan las personas del hogar con esta función? -> Que las dos personas dejen de calcular a mano qué hay que comprar. (round 1)
- ¿Cómo sabrán que la función funciona bien? ¿Qué debe ver la persona en la lista generada para darla por correcta? -> Lo darán por bueno si la lista compartida incluye todos los ingredientes de las recetas de la semana planificada, suma las cantidades de igual unidad y muestra una sola vez los ingredientes sin cantidad. Si el menú está vacío, debe aparecer un mensaje indicando que no hay nada que generar. (round 1)
- ¿Qué incluye esta historia y qué queda fuera? ¿Solo cubre generar la lista, o también modificarla, marcar productos comprados y añadir productos a mano? -> Esta historia cubre solo generar la lista a partir del menú semanal. Añadir productos a mano, marcarlos como comprados y vaciar la lista pertenecen a la historia #40. Restar lo que ya tienen en casa queda fuera de esta historia. (round 1)
- Si un producto ya está marcado como comprado y su receta se quita del menú, ¿qué ocurre con ese producto al regenerar la lista? -> El producto marcado como comprado se mantiene en la lista, como comprado, aunque su receta ya no esté en el menú. (round 2)

## Out of scope (chosen by the user)

- Al regenerar la lista tras cambiar el menú, ¿se conservan los productos que se hayan añadido a mano? (round 2)
- Si un producto ya estaba comprado pero tras cambiar el menú hace falta más cantidad, ¿se considera comprado todo o aparece la cantidad adicional como pendiente de comprar? (round 2)
- Si un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, «2 cdas de sal» y «sal al gusto»), ¿qué debe verse en la lista? (round 2)
- Si la misma receta está planificada varios días de la semana, ¿se suman sus ingredientes tantas veces como aparezca en el menú? (round 2)

## Pending proposals and open questions

None.
