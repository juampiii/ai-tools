# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú semanal: solo la persona propietaria, o también su pareja? ¿Tienen los dos el mismo papel? -> Cualquiera de las dos personas puede generar la lista, y ambas ven la misma lista compartida del hogar. (round 1)
- ¿Qué debe poder hacer exactamente la persona usuaria con esta función? Por ejemplo, ¿obtener una lista con todos los ingredientes de las recetas del menú de la semana elegida? -> La persona usuaria obtiene una lista con los ingredientes de todas las recetas del menú de la semana planificada. (round 1)
- ¿Qué beneficio concreto se busca con esta función? -> Que las dos personas dejen de calcular a mano qué hay que comprar. (round 1)
- ¿Cómo sabrán la persona propietaria y su pareja que la función cumple lo esperado? ¿Qué debe ver en la lista para darla por buena? -> Debe verse que los ingredientes repetidos aparecen en una sola línea con las cantidades sumadas (si la unidad es la misma), que las unidades distintas aparecen en líneas separadas sin convertir, que los ingredientes sin cantidad aparecen una vez sin número y que la lista cubre toda la semana. (round 1)
- ¿Qué entra en este elemento y qué queda para #40 «Gestionar la lista de la compra del hogar»? Por ejemplo, ¿marcar productos comprados, añadir o quitar productos a mano y vaciar la lista se tratan en #40? -> Sí. Añadir productos a mano, marcarlos como comprados y vaciar la lista son parte de #40. (round 1)
- Cuando varias recetas llevan el mismo ingrediente, ¿se muestra una sola línea con las cantidades sumadas? ¿Qué se hace si las unidades son distintas (por ejemplo, gramos y cucharadas) o si un ingrediente no tiene cantidad (como «sal al gusto»)? -> Sí, se muestra una sola línea con las cantidades sumadas cuando la unidad es la misma. Si las unidades son distintas, cada una aparece en su propia línea sin conversión. Si un ingrediente no tiene cantidad, aparece una vez sin número. (round 1)
- Si el menú semanal cambia después de generar la lista, o ya existe una lista con productos, ¿qué debe pasar al volver a generarla? ¿Se sustituye, se añade o se pregunta a la persona usuaria? ¿Qué pasa con lo que ya estaba en la lista? -> La persona usuaria regenera la lista cuando lo pide, y los productos ya marcados como comprados se conservan. Cómo se combina el resto de la lista anterior (sustituir, añadir o preguntar) está fuera de alcance por ahora. (round 1)
- ¿Qué debe ocurrir si la semana elegida no tiene menú o si sus recetas no tienen ingredientes? -> Si el menú está vacío, la persona usuaria ve un mensaje indicando que no hay nada que generar. Qué pasa si una receta no tiene ingredientes está fuera de alcance por ahora. (round 1)
- Si un ingrediente ya marcado como comprado vuelve a aparecer al regenerar la lista, ¿qué debe ocurrir: se conserva como comprado, aparece de nuevo como pendiente o se añade una línea nueva con lo que falte? -> Se conserva como comprado: al regenerar la lista, los ingredientes ya marcados como comprados se mantienen. (round 2)

## Out of scope (chosen by the user)

- Si un mismo ingrediente aparece en una receta con cantidad y en otra sin cantidad (por ejemplo, «200 g de sal» y «sal al gusto»), ¿se muestra una línea con cantidad y otra sin número, o solo una línea? (round 2)
- ¿Cuándo se considera que dos ingredientes escritos distinto son el mismo (mayúsculas, singular y plural, por ejemplo «tomate» y «tomates»), de modo que se junten en una sola línea? (round 2)

## Pending proposals and open questions

None.
