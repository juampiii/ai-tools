# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: tanto el titular como su pareja con los mismos permisos, o solo uno de los dos? -> Tanto el titular como su pareja pueden generar la lista a partir del menú semanal del hogar, con los mismos permisos. (round 1)
- ¿Qué debe hacer exactamente la generación de la lista? ¿Qué menú cubre y qué contiene la lista resultante? -> The list covers every recipe of the whole planned week. Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. (round 1)
- ¿Qué beneficio concreto buscan las personas del hogar con esta función? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán el titular y su pareja que la función funciona bien? ¿Qué resultado dan por aceptable? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Solo la generación de la lista, o también editarla, marcar productos comprados y compartirla? -> Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. What the household already has at home is NOT subtracted in this story (out of scope). (round 1)
- ¿Cómo genera la lista cada persona, paso a paso (dónde la pide y qué ve al terminar)? Y si ya existe una lista generada antes, ¿se reemplaza, se añade a ella o se pregunta qué hacer? -> The shopping list is shared by the whole household. Either person can generate it, and both see the same list. If the menu changes after the list was generated, the user regenerates it on request, and items already marked as bought are kept. The reply does not say whether a new generation replaces the list, adds to it, or asks first. (round 2)
- ¿Cuándo se consideran iguales dos ingredientes: mismo nombre exacto, sin distinguir mayúsculas, con plurales? Si un ingrediente aparece con cantidad en una receta y sin cantidad en otra, ¿cómo se muestra? Si una receta aparece varias veces en la semana, ¿sus ingredientes cuentan cada vez? -> Equal ingredients from different recipes are added up into one line when the unit is the same. Different units stay as separate lines, with no conversion. An ingredient without a quantity (e.g. 'sal al gusto') appears once, without a number. The reply does not address exact-name matching, case sensitivity, plurals, or whether a recipe appearing several times in the week counts its ingredients each time. (round 2)
- Si el menú semanal o una receta cambian después de generar la lista, ¿la lista se actualiza sola, se regenera solo a petición o queda como estaba? ¿Cuándo se considera terminada o caducada la lista? -> The list is not updated automatically. If the menu or a recipe changes after the list was generated, the user regenerates it on request. Items already marked as bought are kept. The reply does not say when the list is considered finished or expired. (round 2)
- Al regenerar la lista o al cambiar de semana, ¿qué pasa con los productos añadidos a mano y con los ya marcados como comprados: se conservan, se descartan o se avisa antes? -> When the list is regenerated (e.g. after a menu change), items already marked as bought are kept. Adding items by hand, marking items as bought, and clearing the list belong to sibling story #40. The reply does not state what happens to manually added items on regeneration. (round 2)
- ¿La lista generada es una sola para todo el hogar y la ven ambas personas, incluso desde sus propios teléfonos? -> La lista es única para el hogar y tanto el titular como su pareja la ven y trabajan sobre la misma. (round 2)
- ¿Qué debe ver la persona si el menú de la semana está vacío o si la lista no se puede generar? -> If the weekly menu is empty, the user sees a message saying there is nothing to generate. (round 2)
- ¿Dónde y cómo pide cada persona generar la lista (por ejemplo, un botón en el menú semanal) y qué ve al terminar? Si hay varias semanas planificadas, ¿qué semana cubre: la actual o la que se está viendo? -> The shopping list is shared by the whole household. Either person can generate it, and both see the same list. It covers every recipe of the whole planned week. If the menu is empty, the user sees a message saying there is nothing to generate. (round 3)
- Si un ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, "sal" y "sal al gusto"), ¿cómo se muestra en la lista? -> An ingredient without a quantity (e.g., "sal al gusto") appears once, without a number. (round 3)
- Al regenerar la lista, ¿la nueva reemplaza a la anterior, se añade a ella o se pregunta a la persona qué hacer antes? -> Regenerating is done on request, after the menu changes. The new list replaces the previous one, and items already marked as bought are kept. (round 3)
- Al regenerar la lista, ¿qué pasa con un producto ya marcado como comprado cuyo ingrediente ya no está en el menú o cuya cantidad ha cambiado? -> Regenerating is done on request, after the menu changes. Items already marked as bought are kept, including when their ingredient is no longer in the menu or its quantity has changed. (round 3)

## Out of scope (chosen by the user)

- ¿Qué debe pasar si el menú tiene días sin receta, si una receta no tiene ingredientes, o si las dos personas generan la lista a la vez? (round 2)
- ¿Cuándo se consideran iguales dos ingredientes para sumarlos: mismo nombre exacto, sin distinguir mayúsculas y minúsculas, o también singular y plural? (round 3)
- Si una misma receta aparece varias veces en la semana, ¿sus ingredientes se cuentan cada vez que aparece? (round 3)
- ¿Cuándo se considera terminada o caducada la lista (por ejemplo, al cambiar de semana), y qué pasa con su contenido en ese momento? (round 3)
- Al regenerar la lista, ¿qué pasa con los productos añadidos a mano: se conservan, se descartan o se avisa antes? (round 3)

## Pending proposals and open questions

None.
