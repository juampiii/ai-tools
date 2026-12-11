# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: el propietario y su pareja con los mismos permisos, o hay diferencias entre ellos? -> Tanto el propietario como su pareja pueden generar la lista, con los mismos permisos. (round 1)
- ¿A partir de qué parte del menú se genera la lista: de todo el menú de la semana o de los días o comidas que se elijan? -> La lista se genera a partir de todas las recetas del menú de la semana. (round 1)
- ¿Qué beneficio concreto esperan obtener las personas del hogar con esta función? -> El beneficio es que los dos dejen de calcular a mano qué hay que comprar. No incluiría lo de llevarla en el móvil al supermercado. (round 1)
- ¿Cómo sabrán que la función cumple su objetivo? ¿Qué resultado deben ver en la lista para darla por buena? -> Lo damos por bueno si los dos dejan de calcular a mano qué comprar. En la lista, los ingredientes iguales de distintas recetas aparecen en una sola línea cuando la unidad es la misma; las unidades distintas van en líneas separadas, sin convertir. Un ingrediente sin cantidad, como "sal al gusto", aparece una vez sin número. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. (round 1)
- ¿Esta historia se limita a generar la lista, o también incluye modificarla después (añadir, quitar o marcar productos)? -> Esta historia solo cubre generar la lista desde el menú. Gestionarla después queda en #40. (round 1)
- ¿Cómo es el paso a paso? ¿La persona pulsa un botón desde el menú semanal y ve la lista al instante? ¿Qué ve en cada línea y en qué orden aparecen las líneas? -> Cualquiera de los dos puede generar la lista y ambos ven la misma. Cubre todas las recetas de la semana planificada. Los ingredientes iguales con la misma unidad se suman en una sola línea. Con unidades distintas, aparecen en líneas separadas sin convertir. Un ingrediente sin cantidad aparece una vez, sin número. Fuera de alcance por ahora: el punto de partida desde el menú semanal, la rapidez de la visualización y el orden de las líneas. (round 2)
- ¿Cuándo se consideran 'iguales' dos ingredientes, por ejemplo 'tomate' y 'tomates', o con distintas mayúsculas? Si una receta aparece varias veces en el menú, ¿se suman sus ingredientes cada vez? Si un ingrediente tiene cantidad en una receta y no en otra, ¿cómo se muestra? -> Los ingredientes iguales de distintas recetas se suman cuando la unidad coincide. Fuera de alcance por ahora: la comparación de ingredientes ("tomate" frente a "tomates", mayúsculas), las recetas que aparecen varias veces en el menú y los ingredientes con cantidad en una receta y sin cantidad en otra. (round 2)
- Si se genera la lista otra vez, o el menú o las recetas cambian después de generarla, ¿la lista anterior se sustituye, se conserva o se actualiza? ¿La lista generada queda guardada o se calcula de nuevo cada vez que se consulta? -> Si el menú cambia después de generar la lista, el usuario la regenera cuando lo pide. Los productos ya marcados como comprados se conservan. Fuera de alcance por ahora: si la lista anterior se sustituye o se guarda, y si se calcula de nuevo en cada consulta. (round 2)
- Si ya existía una lista con cambios o productos añadidos y se vuelve a generar, ¿qué pasa con ese contenido? ¿Qué pasa con la lista ya generada si después se borra una receta o se cambia el menú? ¿Los dos ven siempre la misma lista? -> Al regenerar, los productos marcados como comprados se conservan. Sí, el propietario y su pareja ven siempre la misma lista del hogar. Fuera de alcance por ahora: los productos añadidos a mano (historia #40) y qué pasa si se borra una receta o se cambia el menú después de generar la lista, salvo que el usuario la regenere. (round 2)
- ¿Qué debe pasar si una receta del menú ya no existe, si no tiene ingredientes, o si el menú tiene recetas pero ninguna con ingredientes? -> Si el menú está vacío, el usuario ve un mensaje indicando que no hay nada que generar. Fuera de alcance por ahora: si una receta ya no existe, si no tiene ingredientes, o si ninguna receta del menú tiene ingredientes. (round 2)

## Out of scope (chosen by the user)

- ¿Debe la lista tener en cuenta lo que ya tienen en casa, o incluye todos los ingredientes del menú? (round 1)
- ¿Qué debe pasar si los dos generan la lista a la vez? (round 2)

## Pending proposals and open questions

None.
