# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú semanal? -> Cualquiera de las dos personas del hogar puede generar la lista de la compra. Ambas ven la misma lista, porque es compartida. (round 1)
- ¿Qué puede hacer exactamente la persona al generar la lista? -> Al generarla, se crea una lista de la compra con los ingredientes de todas las recetas de la semana planificada. Los ingredientes iguales con la misma unidad se suman en una sola línea. Si las unidades son distintas, aparecen en líneas separadas, sin conversión. Los ingredientes sin cantidad, como "sal al gusto", aparecen una vez y sin número. Si el menú cambia, la lista se regenera a petición y se mantienen los productos ya marcados como comprados. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. (round 1)
- ¿Cuál es el beneficio buscado con esta funcionalidad? -> El objetivo es que las dos personas dejen de calcular a mano qué hay que comprar. (round 1)
- ¿Qué queda dentro del alcance de esta historia? ¿Solo generar la lista a partir del menú, o también modificarla después (añadir, quitar o marcar productos)? -> Esta historia cubre solo generar la lista a partir del menú. Añadir, marcar como comprado o vaciar la lista pertenece al elemento #40. Descontar lo que ya hay en casa queda fuera de alcance por ahora. (round 1)
- ¿Qué semana del menú se usa al generar la lista: la semana en curso, la siguiente o la que elija la persona? ¿Qué ocurre si hay varias semanas planificadas? -> La lista cubre todas las recetas de la semana planificada completa. Si hay varias semanas planificadas, queda fuera de alcance por ahora. (round 2)
- Al regenerar la lista, ¿qué pasa con un producto ya marcado como comprado si su cantidad cambia en el menú (por ejemplo, de 200 g a 500 g) o si ya no está en el menú? ¿Sigue marcado, se desmarca, se marca solo la diferencia, se conserva o se elimina? -> Los productos ya marcados como comprados se conservan al regenerar la lista. Qué pasa si cambia su cantidad o si deja de estar en el menú queda fuera de alcance por ahora. (round 2)

## Out of scope (chosen by the user)

- ¿Cuándo se consideran "iguales" dos ingredientes para sumarlos en una sola línea? ¿Solo si el nombre coincide exactamente, o también con diferencias de mayúsculas, singular o plural y acentos (por ejemplo, "tomate" y "Tomates")? (round 2)
- Cuando el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, "sal 5 g" y "sal al gusto"), ¿sale en una sola línea o en dos? (round 2)
- Al regenerar la lista, ¿qué pasa con las líneas que no vienen del menú, como las añadidas a mano? ¿Se conservan o se sustituyen? (round 2)

## Pending proposals and open questions

None.
