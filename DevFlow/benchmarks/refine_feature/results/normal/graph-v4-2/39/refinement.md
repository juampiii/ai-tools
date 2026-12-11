# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: cualquiera de los dos miembros del hogar con los mismos permisos, o solo la persona propietaria? -> Cualquiera de los dos miembros del hogar puede generar la lista, y ambos ven la misma. (round 1)
- ¿La lista se genera a partir de todo el menú de la semana, o se pueden elegir días o comidas concretas? -> La lista cubre todas las recetas de toda la semana planificada. (round 1)
- ¿Qué beneficio buscan con esta función y cómo sabrán que funciona bien? -> Sabrán que funciona cuando las dos personas dejen de calcular a mano qué comprar. (round 1)
- ¿Esta historia cubre solo la generación de la lista, o también modificarla (añadir, quitar o marcar productos)? -> Esta historia cubre solo generar la lista a partir del menú. Añadir productos, marcarlos como comprados y vaciar la lista pertenecen a la historia #40. (round 1)
- Si el mismo ingrediente aparece en varias recetas del menú, ¿cómo debe verse en la lista? ¿Se suman las cantidades cuando la unidad es la misma? ¿Qué pasa si las unidades son distintas? -> Si un mismo ingrediente aparece en varias recetas con la misma unidad, se suma en una sola línea. Si las unidades son distintas, aparece en líneas separadas y no se convierte nada. (round 1)
- Los ingredientes sin cantidad ni unidad, como «sal al gusto», ¿deben aparecer en la lista? -> Aparecen en la lista una sola vez, solo con su nombre y sin número. (round 1)
- Si ya existe una lista y se vuelve a generar, o si el menú cambia después de generarla, ¿qué debe pasar con la lista existente? ¿Se reemplaza, se actualiza o se conserva y se crea otra? -> Si el menú cambia después de generar la lista, el usuario la regenera cuando lo pida. Los productos ya marcados como comprados se conservan. (round 1)
- Al regenerar la lista, ¿qué pasa con los productos que ya no están en el menú y con los que se añadieron a mano (historia #40)? ¿Existe una sola lista activa por hogar? -> Cada hogar tiene una sola lista activa, y los dos miembros ven la misma. (round 2)
- Paso a paso, ¿cómo genera la lista una persona (qué acción realiza y qué ve después)? Y si el menú de la semana está vacío o no tiene recetas, ¿qué debe ocurrir? -> Cualquiera de las dos personas puede generar la lista y ambas ven la misma. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. El paso a paso exacto de la acción y el caso de una receta sin ingredientes quedan fuera de alcance por ahora. (round 3)
- Al regenerar la lista, si un producto ya marcado como comprado cambia de cantidad en el menú o desaparece de él, ¿se conserva tal cual, se actualiza la cantidad o se elimina? ¿Y si se borra o se cambia una receta que ya está en la lista? -> Los productos ya marcados como comprados se conservan al regenerar la lista. (round 3)
- Si el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra, ¿cómo debe verse en la lista? ¿Y los nombres casi iguales (mayúsculas, plural, tildes) se consideran el mismo ingrediente? -> Un ingrediente sin cantidad aparece una sola vez, sin número. Cómo se muestra si aparece con cantidad en una receta y sin cantidad en otra, y si los nombres casi iguales se consideran el mismo ingrediente, queda fuera de alcance por ahora. (round 3)
- Si una misma receta se repite varias veces en la semana, ¿se multiplica la cantidad de sus ingredientes? ¿La cantidad de la lista depende del número de raciones planificadas de cada receta o se usa la cantidad de la receta tal cual? -> La lista cubre todas las recetas de la semana planificada. Si una receta repetida multiplica sus cantidades, y en qué se basa esa cantidad, queda fuera de alcance por ahora. (round 3)
- ¿Qué debe ver la persona si no se puede generar la lista: menú vacío, receta sin ingredientes o fallo del sistema? -> Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. Qué se muestra con una receta sin ingredientes o ante un fallo del sistema queda fuera de alcance por ahora. (round 3)
- Si las dos personas regeneran la lista a la vez o casi a la vez, ¿qué resultado deben ver? -> Ambas ven la misma lista compartida del hogar. Qué resultado concreto aparece si las dos regeneran a la vez queda fuera de alcance por ahora. (round 3)

## Out of scope (chosen by the user)

- ¿Qué debe pasar con la lista de una semana cuando esa semana termina? ¿Se conserva para consultarla o se elimina? (round 1)
- Al regenerar la lista, ¿qué pasa con los productos NO marcados como comprados que ya no están en el menú y con los productos añadidos a mano (historia #40)? ¿Se eliminan, se conservan o se actualizan? (round 4)

## Pending proposals and open questions

None.
