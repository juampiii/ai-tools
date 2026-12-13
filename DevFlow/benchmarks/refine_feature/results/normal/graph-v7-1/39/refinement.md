# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: solo el titular, o también su pareja? -> Tanto el titular como su pareja pueden generar la lista de la compra del hogar. (round 1)
- ¿Qué debe poder hacer exactamente la persona con esta función? Por ejemplo, ¿generar la lista de toda la semana con un solo gesto, o elegir qué días o comidas incluir? -> The list covers every recipe of the whole planned week. (round 1)
- ¿Qué beneficio concreto se espera? Por ejemplo, ahorrar tiempo al preparar la compra, no olvidar ingredientes o evitar compras duplicadas. -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán el titular y su pareja que la función funciona bien? ¿Qué resultado deben ver en la lista para darla por buena? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué entra en el alcance de esta historia y qué queda para la gestión de la lista (#40)? Por ejemplo, ¿añadir o quitar artículos a mano, marcar lo comprado y vaciar la lista quedan fuera de esta historia? -> What the household already has at home is NOT subtracted in this story (out of scope). Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 1)
- Cuando el mismo ingrediente aparece en varias recetas del menú, ¿cómo debe quedar en la lista? Por ejemplo, ¿se suman las cantidades cuando la unidad es la misma y qué se hace cuando las unidades son distintas? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. (round 1)
- ¿Cómo debe aparecer en la lista un ingrediente sin cantidad ni unidad, como «sal al gusto»? ¿Y si el mismo ingrediente aparece en una receta con cantidad y en otra sin ella? -> An ingredient without quantity ("sal al gusto") appears once, without a number. (round 1)
- Si ya existe una lista y el menú cambia o se vuelve a generar, ¿qué debe pasar con la lista actual y con lo que ya se haya añadido o marcado como comprado? ¿Y qué debe ocurrir si el menú de la semana está vacío? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. If the menu is empty, the user sees a message saying there is nothing to generate. (round 1)
- Si el mismo ingrediente aparece en una receta con cantidad y en otra sin ella (por ejemplo, «sal» con 1 cucharadita y «sal al gusto»), ¿cómo debe quedar en la lista: una sola línea con cantidad o dos líneas? Y si una receta aparece varias veces en la semana, ¿se cuentan sus ingredientes cada vez que aparece? -> Equal ingredients from different recipes are added up into one line when the unit is the same. Different units stay as separate lines, with no conversion. An ingredient without a quantity (e.g. "sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. (round 2)
- Al regenerar la lista, ¿qué pasa con los artículos añadidos a mano (de #40) y con los marcados como comprados cuando el menú ya no necesita ese ingrediente o su cantidad cambia? ¿Se conserva la marca de comprado si la cantidad aumenta? -> If the menu changes after the list was generated, the user regenerates the list on request, and items already marked as bought are kept. Adding items by hand, marking items as bought and clearing the list belong to sibling story #40. (round 2)
- ¿Qué semana se toma al generar la lista: siempre la semana actual o una que elija la persona? ¿Se conserva el historial de listas anteriores o solo existe la lista vigente? -> The shopping list is shared by the whole household. Either person can generate it, and both see the same list. The list covers every recipe of the whole planned week. (round 2)
- Si el titular y su pareja generan o regeneran la lista a la vez, ¿qué resultado debe ver cada uno? -> The shopping list is shared by the whole household. Either person can generate it, and both see the same list. (round 2)
- Si una misma receta aparece varias veces en la semana, ¿se cuentan sus ingredientes cada vez que aparece? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. The list covers every recipe of the whole planned week. (round 3)
- Si el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, «sal» con 1 cucharadita y «sal al gusto»), ¿queda una sola línea con cantidad o dos líneas? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. (round 3)
- ¿Existe solo una lista vigente del hogar, o se conserva el historial de listas anteriores? -> Existe una única lista vigente, compartida por todo el hogar. (round 3)
- Al regenerar la lista, ¿qué pasa con un artículo ya marcado como comprado cuando el menú deja de necesitar ese ingrediente o cuando su cantidad cambia? Por ejemplo, si la cantidad aumenta, ¿se conserva la marca de comprado? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 3)

## Out of scope (chosen by the user)

- ¿Cómo debe tratarse que dos ingredientes se escriban distinto pero sean el mismo (mayúsculas, plural, «tomate» y «tomates»): se unifican en una línea o quedan separados? (round 2)
- Si la lista no se puede generar por un motivo distinto del menú vacío (por ejemplo, una receta del menú borrada, una receta sin ingredientes o un fallo del servicio), ¿qué debe ver la persona y qué debe pasar con la lista actual? (round 2)
- ¿Cómo debe ordenarse o agruparse la lista para usarla cómodamente en el móvil dentro del supermercado (por ejemplo, por orden alfabético, por sección o por receta)? (round 2)
- ¿Qué semana se toma al generar la lista: siempre la semana actual o una que elija la persona? (round 3)
- Al regenerar la lista, ¿qué pasa con los artículos que la persona añadió a mano? (round 3)
- Si una misma receta aparece varias veces en la semana, ¿se cuentan sus ingredientes cada vez que aparece (por ejemplo, si la receta está planificada dos veces, se duplican las cantidades)? (round 4)

## Pending proposals and open questions

None.
