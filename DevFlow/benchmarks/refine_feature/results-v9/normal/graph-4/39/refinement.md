# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: tanto la persona propietaria como su pareja, o solo una de ellas? -> Ambas personas del hogar, la propietaria y su pareja, pueden generar la lista de la compra. (round 1)
- ¿Qué debe hacer exactamente la función de generar? ¿De qué menú y de qué semana sale la lista, y qué contiene? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 1)
- ¿Qué beneficio buscan las dos personas con esta función? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán que la función es correcta? ¿Qué resultado concreto tiene que ver la persona usuaria para darla por buena? -> Success is: the two people no longer work out by hand what to buy. If the menu is empty, the user sees a message saying there is nothing to generate. (round 1)
- ¿Qué entra en el alcance de este elemento? ¿Solo se genera la lista, o también se incluye editarla, marcar lo comprado o añadir productos sueltos? -> Este elemento solo cubre generar la lista a partir del menú. Gestionar la lista queda en #40. (round 1)
- Si ya existe una lista generada y se vuelve a generar (por ejemplo, tras cambiar el menú), ¿qué ocurre? ¿Reemplaza a la anterior, se añade a ella o se pregunta antes? ¿Y cuándo caduca o se elimina la lista de una semana? -> Si el menú cambia después de generar la lista, la persona usuaria la regenera cuando lo pida; los productos ya marcados como comprados se conservan. (round 2)
- Si la lista ya tenía cambios (productos marcados como comprados o añadidos a mano) y se vuelve a generar, ¿qué debe pasar con ese contenido? Y si después se cambia una receta o el menú, ¿la lista ya generada se actualiza sola o se queda como estaba? -> Si el menú cambia después de generar la lista, la persona usuaria la regenera cuando lo pida (la lista no se actualiza sola); los productos ya marcados como comprados se conservan. Añadir productos a mano, marcar como comprado y vaciar la lista pertenecen a la historia hermana #40. (round 2)

## Out of scope (chosen by the user)

- Cuando una persona genera la lista, ¿qué ve exactamente al terminar? ¿Aparece directamente en pantalla, con qué orden y con qué datos por línea (nombre, cantidad y unidad)? (round 2)
- ¿Cuándo se consideran iguales dos ingredientes para sumarlos? ¿Basta con que el nombre coincida exactamente, o deben ignorarse mayúsculas, plurales y acentos (por ejemplo, 'tomate' y 'Tomates')? (round 2)
- Si la misma receta aparece varias veces en la semana, ¿se suman sus ingredientes cada vez? ¿Y qué debe pasar si el menú está solo parcialmente planificado o si alguna receta no tiene ingredientes? (round 2)
- Aparte del menú vacío, ¿qué debe ver la persona si no se puede generar la lista (por ejemplo, si una receta del menú ya no existe o falla la generación)? Y si las dos personas generan la lista a la vez, ¿qué debe ocurrir? (round 2)
- Si el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, '2 cebollas' y 'cebolla al gusto'), ¿cómo se muestra en la lista? (round 3)
- ¿Se puede generar la lista de una semana distinta de la actual (por ejemplo, la próxima semana), o solo de la semana en curso? (round 3)

## Pending proposals and open questions

None.
