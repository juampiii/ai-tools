# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién usa esta funcionalidad y qué rol tiene cada persona? Por ejemplo, ¿quién planifica el menú y quién hace la compra? ¿Pueden ser personas distintas, y comparten el menú y la lista? -> La lista de la compra es compartida por toda la casa; cualquiera de las dos personas puede generarla y ambas ven la misma lista. (round 1)
- ¿Qué debe poder hacer exactamente el usuario con la lista? Por ejemplo, ¿generarla a partir del menú de la semana, revisarla, editarla, marcar productos como comprados o compartirla? -> La lista es compartida por toda la casa y cualquiera de las dos personas puede generarla; ambas ven la misma. La lista cubre todas las recetas de toda la semana planificada. Si el menú cambia después de generarla, el usuario la regenera a petición propia y los productos ya marcados como comprados se mantienen. Añadir productos a mano, marcarlos como comprados y vaciar la lista corresponden a la historia hermana #40. (round 1)
- ¿Qué beneficio busca el usuario con esta lista? Por ejemplo, ahorrar tiempo, evitar olvidos o evitar compras innecesarias. -> El éxito es que las dos personas dejan de calcular a mano qué comprar. (round 1)
- ¿Cómo sabrá el usuario que la funcionalidad cumple su objetivo? ¿Qué resultado concreto debe ver al generar la lista? -> El éxito es que las dos personas dejan de calcular a mano qué comprar. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta primera versión? Por ejemplo, ¿se incluyen cantidades, precios, productos que ya hay en casa o varias semanas? -> Dentro: los ingredientes iguales de recetas distintas se suman en una sola línea cuando la unidad es la misma; las unidades distintas se muestran como líneas separadas, sin convertir nada. La lista cubre todas las recetas de toda la semana planificada. Fuera (en esta historia): restar lo que la casa ya tiene en casa; añadir productos a mano, marcarlos como comprados y vaciar la lista (historia #40). (round 1)
- ¿Cómo debe tratarse un ingrediente que aparece en varias comidas del menú? ¿Se suman las cantidades en una sola línea o se muestra por separado? -> Los ingredientes iguales de recetas distintas se suman en una sola línea cuando la unidad es la misma; las unidades distintas se muestran en líneas separadas, sin conversión. Un ingrediente sin cantidad (p. ej. «sal al gusto») aparece una sola vez, sin número. (round 1)
- ¿Qué pasa con la lista si el menú semanal cambia después de generarla? ¿Se actualiza sola, se regenera a petición del usuario o se mantiene como estaba? -> Si el menú cambia después de generar la lista, el usuario la regenera a petición propia; los productos ya marcados como comprados se mantienen. (round 1)
- ¿Qué debe ocurrir si el menú de la semana está vacío o tiene comidas sin ingredientes definidos? -> Si el menú de la semana está vacío, el usuario ve un mensaje indicando que no hay nada que generar. (La respuesta no cubre el caso de comidas sin ingredientes definidos.) (round 1)
- Si ya existe una lista y el usuario la regenera, ¿la nueva lista sustituye a la anterior o se conserva la anterior? ¿Qué pasa con un producto marcado como comprado cuando su receta se quita del menú o cambia su cantidad (se elimina, se mantiene, se ajusta la cantidad)? -> Si el menú cambia después de generar la lista, el usuario la regenera a petición propia; los productos ya marcados como comprados se mantienen. (round 2)
- Al regenerar la lista, si un producto ya marcado como comprado deja de estar en el menú porque se quitó su receta, ¿se elimina de la lista o se mantiene? Y si su cantidad cambia, ¿se mantiene la cantidad anterior, se ajusta a la nueva o se muestra la diferencia pendiente? -> Los productos ya marcados como comprados se mantienen como comprados en la lista regenerada. (round 3)

## Out of scope (chosen by the user)

- ¿Qué semana se considera «la semana planificada» al generar la lista: la semana en curso, la siguiente, o la que el usuario elija? ¿Desde qué día se cuenta (por ejemplo, desde hoy o desde el lunes)? (round 2)
- Si algunas comidas del menú no tienen ingredientes definidos, ¿se ignoran sin avisar, se avisa al usuario de cuáles son, o se impide generar la lista? (round 2)
- Si la lista no se puede generar por un fallo, ¿qué debe ver el usuario y qué puede hacer a continuación? (round 2)
- Si una receta aparece varias veces en la misma semana, ¿sus ingredientes se suman cada vez que aparece? (round 2)
- Si el mismo ingrediente está escrito con nombres ligeramente distintos (por ejemplo «tomate» y «tomates»), ¿deben aparecer en una sola línea o en líneas separadas? (round 2)
- Si las dos personas generan o regeneran la lista a la vez, ¿qué resultado debe ver cada una (prevalece la última, se avisa del cambio, se impide la segunda)? (round 2)
- Al regenerar la lista, ¿la nueva lista sustituye a la anterior o se conserva la anterior para poder consultarla? (round 3)

## Pending proposals and open questions

None.
