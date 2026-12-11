# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: solo el titular, o también su pareja? ¿Tienen ambos los mismos permisos? -> Ambos miembros del hogar (el titular y su pareja) pueden generar la lista, con los mismos permisos. La lista es compartida, así que ambos ven la misma. (round 1)
- ¿Qué debe poder hacer exactamente la persona al generar la lista? Por ejemplo: ¿de qué menú parte (la semana completa o solo ciertos días o comidas) y qué debe contener la lista resultante? -> La lista se genera a partir de todas las recetas de la semana planificada. Los ingredientes iguales de distintas recetas se suman en una línea si la unidad es la misma. Si las unidades son distintas, aparecen en líneas separadas, sin convertir. Los ingredientes sin cantidad (por ejemplo, "sal al gusto") aparecen una sola vez, sin número. (round 1)
- ¿Cuál es el beneficio que buscan las personas con esta función? ¿Qué problema les resuelve hoy? -> Hoy las dos personas calculan a mano qué hay que comprar. La función les evita ese trabajo. (round 1)
- ¿Cómo sabrán las personas que la función cumple su objetivo? ¿Qué resultado concreto tendrían que ver en la lista para darla por buena? -> Lo sabrán cuando dejen de calcular a mano qué comprar. En concreto, la lista debe cubrir todas las recetas de la semana, con los ingredientes repetidos sumados (misma unidad), las unidades distintas en líneas separadas y los ingredientes sin cantidad una sola vez. Si el menú está vacío, verán un mensaje indicando que no hay nada que generar. (round 1)
- ¿Qué incluye esta historia y qué queda fuera? En concreto: ¿solo cubre generar la lista, o también modificarla, marcar lo comprado y añadir productos a mano? -> Esta historia incluye generar la lista a partir del menú semanal. Si el menú cambia después, la lista se regenera a petición y se mantienen los productos ya marcados como comprados. Queda fuera (en #40) añadir productos a mano, marcar lo comprado y vaciar la lista. También queda fuera descontar lo que ya hay en casa. (round 1)
- Al regenerar la lista tras cambiar el menú, ¿qué pasa con un producto ya marcado como comprado si su ingrediente ya no está en el menú? -> Se mantiene marcado como comprado, porque los productos ya comprados se conservan al regenerar la lista. (round 2)

## Out of scope (chosen by the user)

- Al regenerar la lista, si un producto ya marcado como comprado cambia de cantidad (por ejemplo, ya se compraron 2 y ahora hacen falta 3), ¿qué debe ver la persona: el producto con la cantidad total como pendiente, solo la diferencia pendiente, o el producto sigue marcado como comprado? (round 2)
- Al regenerar la lista, ¿los productos añadidos a mano (#40) se conservan o se sustituyen? (round 2)
- Cuando el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, "sal 1 cucharada" y "sal al gusto"), ¿cómo debe aparecer en la lista? (round 2)
- Cuando una misma receta está planificada varias veces en la semana, ¿sus ingredientes se cuentan cada vez que aparece? (round 2)
- Cuando el mismo ingrediente se escribe de forma ligeramente distinta ("tomate" / "Tomates"), ¿debe considerarse el mismo ingrediente y sumarse en una sola línea, o tratarse como ingredientes distintos? (round 2)
- ¿Qué semana se usa al generar la lista: solo la semana planificada actual, o la persona puede elegir otra semana? Y si genera la lista de otra semana, ¿sustituye a la lista anterior? (round 3)
- Aparte del menú vacío, ¿qué debe ver la persona si la lista no se puede generar o regenerar por otro motivo, por ejemplo si la generación falla o si hay recetas del menú que ya no existen? (round 3)

## Pending proposals and open questions

None.
