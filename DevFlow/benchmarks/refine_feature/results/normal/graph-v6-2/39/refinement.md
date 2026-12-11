# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 5

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: tanto la persona propietaria como su pareja, con los mismos permisos? -> Ambas personas del hogar pueden generar la lista, con los mismos permisos. (round 1)
- ¿Qué debe poder hacer exactamente la persona usuaria en esta historia? -> Generar una lista de la compra con los ingredientes de todas las recetas del menú semanal. (round 1)
- ¿Cuál es el beneficio que busca la pareja al generar la lista a partir del menú? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán que la función funciona bien? ¿Qué debe ver la persona en la lista generada para darla por correcta? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué queda dentro de esta historia y qué fuera? ¿Marcar, añadir o borrar productos de la lista se trata en la historia de gestionar la lista? -> Esta historia solo cubre generar la lista. Gestionarla (marcar, añadir, borrar) queda en la historia #40. (round 1)
- Cuando el mismo ingrediente aparece en varias recetas, ¿cómo se junta en la lista? ¿Qué pasa si las unidades son distintas o si no tiene cantidad (por ejemplo, «sal al gusto»)? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. (round 1)
- Si el menú semanal cambia después de generar la lista, ¿qué ocurre con la lista ya generada y con lo que se haya añadido o marcado a mano? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 1)
- Si el menú de la semana está vacío, ¿qué debe ocurrir al intentar generar la lista? -> If the menu is empty, the user sees a message saying there is nothing to generate. (round 1)
- Al regenerar la lista, ¿qué pasa con los productos añadidos a mano y con los ya marcados como comprados cuya receta ya no está en el menú o cuya cantidad ha cambiado? ¿Se conservan, se actualizan o se eliminan? -> Al regenerar la lista, los productos ya marcados como comprados se conservan. (round 2)
- Si una misma receta aparece varias veces en el menú semanal (por ejemplo, en dos días distintos), ¿sus ingredientes se cuentan una vez por cada aparición? -> Los ingredientes iguales de recetas distintas se suman en una sola línea cuando la unidad es la misma; las unidades distintas se mantienen como líneas separadas, sin conversión. La lista cubre todas las recetas de toda la semana planificada. (round 2)
- Al regenerar la lista, para un producto ya marcado como comprado cuya receta ya no está en el menú o cuya cantidad ha cambiado, ¿qué debe verse: se conserva tal cual, se actualiza la cantidad o se elimina? ¿Y si la nueva cantidad necesaria es mayor que la ya comprada, se añade la diferencia? -> Si el menú cambia después de generar la lista, se regenera bajo petición del usuario y los productos ya marcados como comprados se mantienen tal cual. La cuestión de si la nueva cantidad necesaria mayor que la ya comprada añade la diferencia no queda respondida. (round 3)
- Al regenerar la lista tras cambiar el menú, ¿la lista anterior se sustituye por la nueva o se conserva? ¿Y los productos que se hayan añadido a mano se mantienen o se eliminan? -> Si el menú cambia después de generar la lista, el usuario la regenera a petición. Los productos ya marcados como comprados se conservan. La gestión de productos añadidos a mano (incluida su posible eliminación al regenerar) corresponde a la historia hermana #40 y no se decide aquí. (round 4)

## Out of scope (chosen by the user)

- Si el mismo ingrediente se escribe de forma ligeramente distinta en dos recetas (mayúsculas, singular/plural), ¿se considera el mismo y se junta en una sola línea? (round 2)
- Cuando un producto ya marcado como comprado sigue en el menú pero la nueva cantidad necesaria es mayor que la comprada, ¿se añade a la lista la diferencia que falta o se deja como está? (round 4)

## Pending proposals and open questions

None.
