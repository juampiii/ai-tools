# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: solo la persona titular del hogar, o también su pareja? -> Tanto la persona titular como su pareja pueden generar la lista. Es una lista compartida: ambos ven la misma. (round 1)
- ¿Qué debe hacer exactamente la generación de la lista? ¿De qué menú y de qué periodo toma los datos, y qué contiene la lista resultante? -> La lista cubre todas las recetas de toda la semana planificada. Los ingredientes iguales de distintas recetas se suman en una sola línea si tienen la misma unidad. Si las unidades son distintas, aparecen en líneas separadas, sin conversión. Los ingredientes sin cantidad (como "sal al gusto") aparecen una vez, sin número. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. (round 1)
- ¿Qué beneficio concreto buscan los usuarios con esta función? Por ejemplo, ahorrar tiempo al preparar la compra o no olvidar ingredientes. -> El beneficio es que las dos personas dejan de calcular a mano qué hay que comprar. (round 1)
- ¿Cómo sabrán la persona titular y su pareja que la función cumple su propósito? ¿Qué resultado aceptarían al generar la lista de un menú? -> Lo sabrán si ya no tienen que calcular a mano qué comprar. Si cambia el menú después de generar la lista, la regeneran al pedirlo, y los productos ya marcados como comprados se mantienen. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Solo la generación de la lista a partir del menú, o también modificarla, marcar productos comprados y consultarla en el móvil dentro del supermercado? -> Esta historia cubre solo la generación de la lista a partir del menú. Añadir productos a mano, marcarlos como comprados y vaciar la lista quedan en la historia #40. No se descuenta lo que ya hay en casa, porque está fuera de alcance en esta historia. Consultar la lista en el móvil no está cubierto por ahora, así que queda fuera de alcance por el momento. (round 1)
- ¿El hogar tiene una única lista de la compra que se actualiza al generar, o se pueden conservar varias listas (por ejemplo, de semanas distintas)? Al regenerar, ¿qué pasa con los productos añadidos a mano que ya estén en la lista y con los ingredientes de recetas que se hayan quitado del menú? -> Hay una única lista compartida por el hogar. Cualquiera de los dos puede generarla y ambos ven la misma. Al regenerarla, los productos ya marcados como comprados se mantienen. Lo que pasa con los productos añadidos a mano y con los ingredientes de recetas quitadas del menú queda fuera de alcance por ahora. (round 2)

## Out of scope (chosen by the user)

- ¿Cuándo se considera que dos ingredientes son «iguales» para sumarlos en una sola línea (por ejemplo, «tomate» y «tomates», o mayúsculas y minúsculas)? Y si el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra, ¿se muestra una sola línea con la cantidad o dos líneas? (round 2)
- Si después de generar la lista se modifica o se elimina una receta, ¿qué ocurre con las líneas ya generadas hasta que se regenere? Y al regenerar, ¿qué pasa con una línea marcada como comprada cuya cantidad cambia o cuyo ingrediente ya no está en el menú? (round 2)
- Además del menú vacío, ¿qué debe ver el usuario si la generación falla, si alguna receta del menú no tiene ingredientes o si tiene datos incompletos (por ejemplo, una cantidad sin unidad)? (round 2)
- Si la misma receta aparece varias veces en la semana, ¿sus ingredientes se suman en cada aparición? Si la persona titular y su pareja generan o regeneran la lista a la vez, ¿qué resultado debe verse? Y si el menú tiene solo algunos días planificados, ¿se genera la lista con esos días? (round 2)
- La consulta de la lista en el móvil queda fuera de alcance por ahora, aunque el épico dice que se usa en el supermercado. ¿Qué historia la cubrirá? ¿La lista generada debe poder verse de alguna forma en esta historia para comprobar el resultado? (round 2)
- Como la consulta de la lista en el móvil queda fuera de alcance, ¿cómo verán la persona titular y su pareja la lista una vez generada, y en qué historia se cubre? Si ninguna otra historia lo cubre, ¿debe poder verse al menos en pantalla justo después de generarla, para comprobar el resultado? (round 3)

## Pending proposals and open questions

1. [blocking] Ahora mismo ninguna historia permite a la persona titular ni a su pareja ver la lista una vez generada: la consulta en el móvil queda fuera de alcance y la #40 solo cubre añadir productos, marcarlos como comprados y vaciar la lista. ¿Debe mostrarse la lista en pantalla justo después de generarla, o qué historia les permitirá verla?
