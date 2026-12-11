# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién genera la lista de la compra a partir del menú semanal? -> Cualquiera de las dos personas del hogar puede generar la lista, y ambas ven la misma. (round 1)
- ¿Qué puede hacer exactamente esa persona con el menú semanal? -> Genera la lista de la compra con los ingredientes de todas las recetas del menú de la semana. Los ingredientes iguales se suman en una línea si la unidad es la misma; si no, quedan en líneas separadas, sin conversión. Los ingredientes sin cantidad aparecen una vez, sin número. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. (round 1)
- ¿Qué beneficio busca la persona con esta lista? -> Que las dos personas dejen de calcular a mano qué hay que comprar. Consultarla desde el móvil en el supermercado está fuera de alcance por ahora. (round 1)
- ¿Qué entra en el alcance de esta historia y qué queda fuera? -> Dentro del alcance: generar la lista a partir del menú semanal, y regenerarla cuando el menú cambie, manteniendo los productos ya marcados como comprados. Fuera de alcance por ahora: descontar lo que ya hay en casa (no entra en esta historia) y añadir productos a mano, marcarlos como comprados y vaciar la lista, que corresponden a la historia #40. (round 1)
- Si un ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo «sal al gusto» y «1 cucharadita de sal»), ¿cómo se muestra en la lista? -> Un ingrediente sin cantidad (por ejemplo «sal al gusto») aparece una sola vez, sin número. El caso mixto, con cantidad en otra receta, está fuera de alcance por ahora. (round 2)
- Al regenerar la lista porque el menú cambió, ¿qué ocurre con un producto ya marcado como comprado si ahora hace falta más cantidad o si ya no está en el menú? -> Los productos ya marcados como comprados se mantienen al regenerar la lista. Qué pasa si ahora hace falta más cantidad o si ya no está en el menú está fuera de alcance por ahora. (round 2)

## Out of scope (chosen by the user)

- Si una receta aparece varias veces en el menú de la semana, ¿sus ingredientes se suman una vez por cada aparición? (round 2)
- ¿Las cantidades de la lista se ajustan al número de personas o raciones planificadas, o se usan tal cual vienen en la receta? (round 2)
- ¿Cuándo se consideran «iguales» dos ingredientes para sumarlos en una línea? Por ejemplo, ¿«Tomate» y «tomates», o con y sin tildes o mayúsculas? (round 2)

## Pending proposals and open questions

None.
