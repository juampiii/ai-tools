# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: solo la persona propietaria del hogar, o también su pareja? -> Tanto la persona propietaria como su pareja pueden generar la lista de la compra del hogar compartido. (round 1)
- ¿Qué debe contener exactamente la lista generada? -> The list covers every recipe of the whole planned week. Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. (round 1)
- ¿Qué se busca con esta funcionalidad? ¿Cuál es el beneficio principal para el hogar? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán la pareja y el propietario que la funcionalidad funciona correctamente? ¿Qué resultado concreto aceptarían? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Esta historia cubre solo la generación de la lista a partir del menú, y la gestión posterior de la lista (por ejemplo, editarla o ir marcando lo comprado) queda para la historia #40? -> Esta historia cubre solo la generación de la lista desde el menú; la gestión de la lista queda en #40. (round 1)
- ¿La lista se genera siempre con todo el menú de la semana, o se puede elegir solo algunos días o comidas? -> The list covers every recipe of the whole planned week. (round 1)
- ¿Qué semana del menú se usa al generar la lista (la actual o la próxima, y desde qué día)? -> The list covers every recipe of the whole planned week. Whether it is the current or the next week, and from which day, was not stated. (round 2)
- ¿Cómo genera la lista cada persona, paso a paso, y qué ve al terminar? Si ya existe una lista generada, ¿la nueva sustituye a la anterior, se añade a ella o se conserva la anterior? -> The shopping list is shared by the whole household. Either person can generate it and both see the same list. Regenerating replaces the list on request, and items already marked as bought are kept. (round 2)
- ¿Cuándo se considera que dos ingredientes son el mismo (por ejemplo, con mayúsculas, plural o acentos distintos)? Si una receta aparece varias veces en la semana, ¿se cuentan sus ingredientes cada vez? Si un ingrediente aparece con cantidad en una receta y sin cantidad en otra, ¿cómo se muestra? -> Equal ingredients from different recipes are added up into one line when the unit is the same. Different units stay as separate lines, with no conversion. An ingredient without a quantity (e.g. 'sal al gusto') appears once, without a number. The reply does not say whether a recipe repeated in the week has its ingredients counted each time, so that part is not confirmed. (round 2)
- Si el menú cambia después de generar la lista, ¿la lista se actualiza sola, hay que regenerarla o queda como estaba? ¿Cuánto tiempo se conserva la lista generada? -> The list is not updated automatically. If the menu changes, the user regenerates the list on request, and items already marked as bought are kept. How long a generated list is kept was not stated. (round 2)
- Si se regenera la lista, ¿qué pasa con lo que ya tenía (ediciones o elementos marcados como comprados)? Si se modifica o se elimina una receta o el menú, ¿qué pasa con las listas ya generadas? -> Regenerating the list keeps items already marked as bought. Menu changes take effect only when the user regenerates the list on request. What happens to existing lists when a recipe is modified or deleted was not stated. (round 2)
- ¿Qué mensaje debe ver la persona si la semana no tiene recetas planificadas, si las recetas no tienen ingredientes o si la generación falla? ¿Y qué se hace con las comidas del menú sin receta asignada? -> If the menu is empty, the user sees a message saying there is nothing to generate. The messages for recipes without ingredients and for generation failures, and how meals without an assigned recipe are handled, were not stated. (round 2)
- Si una misma receta aparece varias veces en la semana, ¿se cuentan sus ingredientes cada vez que aparece? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. The list covers every recipe of the whole planned week. (round 3)
- Si un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, "sal" y "sal al gusto"), ¿cómo debe verse en la lista? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. (round 3)
- Si se modifica o se elimina una receta usada en una lista ya generada, ¿qué pasa con los elementos de esa lista, incluidos los ya marcados como comprados? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 3)
- Cuando un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, «sal» con 1 cucharada y «sal al gusto»), ¿cómo debe verse en la lista: una sola línea con la cantidad, o una línea con cantidad y otra sin número? -> Los ingredientes iguales de recetas distintas se suman en una sola línea cuando la unidad es la misma. Si las unidades son distintas, van en líneas separadas y no se convierten. Un ingrediente sin cantidad ("sal al gusto") aparece una sola vez, sin número. (round 4)
- Al regenerar la lista, ¿qué ocurre con un elemento ya marcado como comprado que ya no corresponde a ninguna receta del menú, o cuya cantidad necesaria ha cambiado? ¿Se mantiene tal cual, se elimina o se ajusta la cantidad? -> Si el menú cambia después de generar la lista, se regenera a petición del usuario. Los elementos ya marcados como comprados se mantienen. (round 4)
- Si se modifica o se elimina una receta que ya forma parte de una lista generada, ¿la lista ya generada se queda como estaba hasta que alguien la regenere? -> La lista de la compra es compartida por todo el hogar: cualquiera de las dos personas puede generarla y ambas ven la misma. Si el menú cambia después de generar la lista, se regenera a petición del usuario. Los elementos ya marcados como comprados se mantienen. (round 4)
- Si se modifica o se elimina una receta que forma parte de una lista ya generada, ¿qué pasa con los elementos de esa lista? Y al regenerar, ¿qué ocurre con un elemento ya marcado como comprado que ya no corresponde a ninguna receta del menú o cuya cantidad necesaria ha cambiado: se mantiene tal cual, se elimina o se ajusta la cantidad? -> La lista ya generada no cambia cuando se modifica o se elimina una receta; solo cambia al regenerarla a petición. Al regenerar, los elementos ya marcados como comprados se mantienen tal cual, aunque ya no correspondan al menú o cambie la cantidad necesaria. (round 5)

## Out of scope (chosen by the user)

- ¿Es parte de esta historia que la lista se pueda consultar cómodamente desde el móvil en el supermercado? (round 1)
- Si las dos personas generan la lista a la vez, ¿qué debe ocurrir? (round 2)
- ¿Qué pasa con las comidas del menú que no tienen receta asignada? ¿Se ignoran o se avisa a la persona? (round 3)
- ¿Cuánto tiempo se conserva la lista generada? (round 3)
- ¿Qué mensaje debe ver la persona si las recetas de la semana no tienen ingredientes? (round 3)
- ¿Qué mensaje debe ver la persona si la generación de la lista falla, y qué debe poder hacer entonces? (round 3)
- Si una misma receta aparece varias veces en la semana (por ejemplo, dos cenas con la misma receta), ¿se cuentan sus ingredientes cada vez que aparece, de modo que las cantidades se multipliquen? (round 4)
- ¿Qué criterio decide que dos ingredientes son el mismo? Por ejemplo, ¿«Tomate», «tomate» y «tomates» son el mismo ingrediente, y también «azúcar» y «azucar» sin tilde? (round 4)
- ¿Qué semana del menú se usa al generar la lista (la actual o la próxima) y desde qué día se cuenta (por ejemplo, desde hoy o desde el lunes)? (round 5)

## Pending proposals and open questions

None.
