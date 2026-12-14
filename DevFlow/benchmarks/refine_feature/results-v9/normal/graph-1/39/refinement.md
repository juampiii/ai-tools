# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú semanal: solo la persona propietaria, o también su pareja? -> Tanto la persona propietaria como su pareja pueden generar la lista, porque comparten un mismo hogar. (round 1)
- ¿Qué debe poder hacer exactamente la persona usuaria al generar la lista? Por ejemplo, ¿se genera con todo el menú de la semana o puede elegir solo algunos días o comidas? -> The list covers every recipe of the whole planned week. (round 1)
- ¿Qué beneficio concreto se busca con esta función? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán la pareja y quien la promueve que la función está bien resuelta? ¿Qué resultado debe ver la persona usuaria para darla por buena? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Solo la generación de la lista a partir del menú, dejando para #40 su gestión posterior (añadir, quitar o marcar productos)? -> Esta historia cubre solo la generación de la lista desde el menú semanal. La gestión posterior de la lista queda en #40. (round 1)
- Paso a paso, ¿cómo obtiene la persona la lista desde el menú semanal y qué ve en cada línea? -> La lista de la compra es compartida por todo el hogar: cualquiera de las dos personas puede generarla y ambas ven la misma. Un ingrediente sin cantidad («sal al gusto») aparece una sola vez, sin número. La lista cubre todas las recetas de la semana planificada completa. (round 2)
- Si el mismo ingrediente aparece en varias recetas, ¿se reúne en una sola línea sumando las cantidades? ¿Qué se hace con los ingredientes sin cantidad (como «sal al gusto»), con unidades distintas (g y kg, cucharadas y gramos) y con el número de raciones de cada receta? -> Los ingredientes iguales de distintas recetas se suman en una sola línea cuando la unidad es la misma; las unidades distintas quedan en líneas separadas, sin conversiones. Un ingrediente sin cantidad («sal al gusto») aparece una sola vez, sin número. (round 2)
- Si se genera la lista otra vez, o si el menú cambia después de generarla, ¿la lista anterior se reemplaza, se actualiza o se crea una nueva? ¿Se conservan las listas de semanas pasadas? ¿Qué pasa si los dos miembros del hogar la generan a la vez? -> La lista es compartida por todo el hogar: cualquiera de las dos personas puede generarla y ambas ven la misma. Si el menú cambia después de generarla, la persona la regenera cuando lo pide; los productos ya marcados como comprados se conservan. (round 2)
- Si ya existe una lista con productos añadidos a mano o marcados como comprados (gestión de #40) y se vuelve a generar, ¿qué ocurre con ese contenido? ¿La lista es una sola, compartida por ambos miembros del hogar? -> La lista es única y compartida por todo el hogar; ambas personas ven la misma. Si el menú cambia tras generarla, la persona la regenera a petición y los productos ya marcados como comprados se conservan. Añadir productos a mano, marcarlos como comprados y vaciar la lista pertenece a la historia hermana #40. (round 2)
- ¿Qué debe ver la persona si intenta generar la lista con el menú semanal vacío, si alguna receta no tiene ingredientes o si la generación falla? -> Si el menú está vacío, la persona ve un mensaje que indica que no hay nada que generar. (round 2)
- Si ambas personas generan la lista a la vez, ¿qué debe ocurrir? Por ejemplo, ¿queda una sola lista con el mismo resultado, sin líneas duplicadas? -> La lista de la compra es compartida por todo el hogar; cualquiera de las dos personas puede generarla y ambas ven la misma. (round 3)
- Al regenerar la lista, si un producto ya marcado como comprado ya no aparece en el menú, ¿se conserva su línea o se elimina? Y si su cantidad cambia, ¿qué cantidad se muestra? -> Los productos ya marcados como comprados se conservan al regenerar la lista. (round 3)

## Out of scope (chosen by the user)

- ¿Se descuentan de la lista los productos que el hogar ya tiene en casa (despensa), o la lista incluye siempre todos los ingredientes del menú? (round 2)
- Si la misma receta aparece varias veces en la semana, ¿sus ingredientes se cuentan una vez por cada aparición? Y si una receta del menú se ha borrado o modificado, ¿qué ingredientes se usan? (round 2)
- ¿Qué debe ver la persona si alguna receta del menú no tiene ingredientes? ¿Se genera la lista con el resto de recetas y se avisa de cuál no aporta nada, o no se genera? (round 3)
- Si la generación de la lista falla, ¿qué mensaje debe ver la persona y puede reintentarlo? (round 3)
- Al regenerar la lista, ¿qué ocurre con los productos añadidos a mano? ¿Se conservan siempre? (round 3)

## Pending proposals and open questions

None.
