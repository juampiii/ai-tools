# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: solo la persona propietaria, solo su pareja, o ambas? -> Ambas personas del hogar pueden generar la lista, y las dos ven la misma. (round 1)
- ¿Qué obtiene exactamente la persona al generar la lista? ¿Una lista con los ingredientes de todas las recetas del menú de la semana? -> La lista incluye los ingredientes de todas las recetas de la semana planificada. Si dos recetas usan el mismo ingrediente con la misma unidad, aparece en una sola línea sumada. Si las unidades son distintas, aparece en líneas separadas, sin conversión. Los ingredientes sin cantidad aparecen una vez, sin número. (round 1)
- ¿Cuál es el beneficio que buscan las personas con esta función? -> El beneficio es que las dos personas dejen de calcular a mano qué comprar. Llevar la lista en el móvil queda fuera de alcance por ahora. (round 1)
- ¿Cómo sabrán que la función cumple su objetivo? ¿Qué resultado deben ver para darla por buena? -> Se dará por buena si las dos personas ya no tienen que calcular a mano qué comprar. Si el menú está vacío, deben ver un mensaje indicando que no hay nada que generar. (round 1)
- ¿Hasta dónde llega esta historia? ¿Solo incluye generar la lista, o también editarla, marcar productos comprados y añadir artículos propios? -> Solo cubre generar la lista desde el menú semanal. Si el menú cambia después, la lista se regenera a petición, y los artículos ya marcados como comprados se mantienen. Añadir artículos a mano, marcar como comprado y vaciar la lista pertenecen a la historia #40. (round 1)
- Al regenerar la lista tras cambiar el menú, ¿qué pasa con los artículos ya marcados como comprados cuya cantidad ha cambiado o cuyo ingrediente ya no está en el menú? ¿Se mantienen tal cual, se quitan o se ajusta la cantidad? -> Los artículos ya marcados como comprados se mantienen tal cual, aunque cambie su cantidad o su ingrediente ya no esté en el menú. Cómo mostrar la diferencia si la cantidad nueva es mayor queda fuera de alcance por ahora. (round 2)
- Cuando un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, sal), ¿qué debe verse en la lista? -> El ingrediente aparece una sola vez, sin cantidad numérica. Cómo se muestra si otra receta sí le da cantidad queda fuera de alcance por ahora. (round 2)
- Si las dos personas generan la lista a la vez, ¿qué deben ver? ¿Una única lista compartida resultante? -> La lista es compartida: las dos personas ven la misma, y los ingredientes iguales con la misma unidad aparecen en una sola línea. Qué pasa si la generan a la vez queda fuera de alcance por ahora. (round 2)

## Out of scope (chosen by the user)

- ¿De qué menú se genera la lista: siempre de la semana en curso o la persona puede elegir la semana? (round 1)
- Al regenerar la lista, ¿qué pasa con los artículos no marcados que ya no hacen falta porque el ingrediente salió del menú? ¿Se quitan o se mantienen? (round 2)
- Si una misma receta aparece varias veces en el menú de la semana, ¿sus ingredientes se suman en cada aparición? (round 2)
- Si el mismo ingrediente está escrito de forma distinta en dos recetas (mayúsculas, plural, etc.), ¿debe considerarse el mismo ingrediente y sumarse en una sola línea, o como ingredientes distintos? (round 2)

## Pending proposals and open questions

None.
