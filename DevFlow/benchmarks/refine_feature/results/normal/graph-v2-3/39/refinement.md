# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú semanal? -> Cualquiera de las dos personas del hogar puede generar la lista, y ambas ven la misma. (round 1)
- ¿Qué puede hacer exactamente la persona al generar la lista? -> Obtiene una lista con los ingredientes de todas las recetas de la semana planificada. Los ingredientes iguales de recetas distintas se suman en una línea si la unidad es la misma. Si las unidades son distintas, aparecen en líneas separadas, sin convertir. Los ingredientes sin cantidad aparecen una sola vez, sin número. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. (round 1)
- ¿Qué beneficio busca la persona con esta lista? -> Dejar de calcular a mano, entre los dos, qué hay que comprar. (round 1)
- ¿Qué entra en el alcance de esta historia, en cuanto al trabajo posterior sobre la lista? -> Esta historia cubre solo la generación de la lista. Añadir ítems a mano, marcarlos como comprados y vaciar la lista corresponden a #40. Si el menú cambia después de generar la lista, el usuario la regenera a petición, y los ítems ya marcados como comprados se mantienen. (round 1)
- ¿De qué semana se genera la lista: de la semana en curso, de una semana que la persona elige, o de ambas posibilidades? -> La lista cubre la semana planificada completa. Elegir otra semana o la semana en curso queda fuera de alcance por ahora. (round 1)
- Si las dos personas generan o regeneran la lista a la vez, o ya existe una lista, ¿qué debe ocurrir para que ambas sigan viendo la misma? -> El hogar tiene una única lista y ambas personas ven siempre la misma, aunque cualquiera de las dos la genere o regenere. (round 2)
- Cuando el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, «sal al gusto» y «sal 1 cucharadita»), ¿cómo debe aparecer en la lista: en una sola línea, en dos líneas o de otra forma? -> El ingrediente aparece en dos líneas: una con su cantidad y unidad, y otra sin número, igual que las unidades distintas se muestran en líneas separadas sin convertir. (round 3)
- Al regenerar la lista tras cambiar el menú, ¿qué pasa con un ítem ya marcado como comprado si su cantidad aumenta, disminuye o el ingrediente desaparece del menú? -> Los ítems ya marcados como comprados se mantienen al regenerar la lista. Qué pasa si su cantidad aumenta o disminuye, o si el ingrediente desaparece del menú, está fuera de alcance por ahora. (round 3)

## Out of scope (chosen by the user)

- ¿Cuándo se consideran «iguales» dos ingredientes para sumarlos: se ignoran mayúsculas/minúsculas, tildes, singular/plural o sinónimos (por ejemplo, «Tomate» y «tomates»)? (round 3)
- Al regenerar la lista, ¿se sustituye la lista existente o se actualiza? ¿Qué pasa con los ítems añadidos a mano? (round 3)

## Pending proposals and open questions

None.
