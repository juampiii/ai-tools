# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién usará esta función y qué rol tiene cada persona (por ejemplo, quien planifica el menú, quien hace la compra, otros miembros del hogar)? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 1)
- ¿Qué podrá hacer exactamente cada persona con la lista de la compra generada (solo verla, editarla, marcar productos como comprados, compartirla)? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 1)
- ¿Qué beneficio concreto se espera obtener al generar la lista automáticamente desde el menú semanal? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán los usuarios que la función funciona bien (por ejemplo, que la lista contenga todos los ingredientes del menú de la semana sin que haya que añadirlos a mano)? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué entra y qué queda fuera del alcance de esta historia (por ejemplo, ajustar cantidades por número de personas, descontar lo que ya hay en la despensa, agrupar por sección del supermercado, hacer el pedido en línea)? -> What the household already has at home is NOT subtracted in this story (out of scope). Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 1)
- ¿Qué reglas de negocio debe seguir la lista: se suman las cantidades de un mismo ingrediente repetido en varias comidas, se excluyen los ingredientes que ya se tienen, se puede generar para una semana distinta de la actual? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. What the household already has at home is NOT subtracted in this story (out of scope). (round 1)
- ¿Qué pasa con la lista cuando termina la semana o cuando el menú cambia después de generarla: se actualiza, se conserva como estaba o se archiva? ¿Quién puede seguir viéndola? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 1)
- ¿Qué debe ocurrir si el menú semanal está vacío o si alguna comida no tiene ingredientes definidos? -> If the menu is empty, the user sees a message saying there is nothing to generate. (round 1)
- ¿Cómo genera la lista una persona paso a paso: desde dónde la pide y qué ve al terminar? ¿Puede consultar la lista ya generada sin tener que regenerarla? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 2)
- ¿Existe una sola lista activa por hogar? -> El hogar tiene una única lista activa, compartida, que ven las dos personas. (round 2)
- Al regenerar la lista tras cambiar el menú, ¿qué pasa con los productos ya marcados como comprados cuyo ingrediente ya no está en el menú, o cuya cantidad ha cambiado? ¿Y con los productos añadidos a mano? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 2)
- ¿Desde dónde pide la lista cualquiera de las dos personas, qué ve al terminar de generarla y puede consultar más tarde la lista ya generada sin tener que regenerarla? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. The list covers every recipe of the whole planned week. (round 6)

## Out of scope (chosen by the user)

- ¿Qué pasa con la lista cuando termina la semana: se conserva, se sustituye por la de la nueva semana o desaparece? (round 2)
- ¿Qué ocurre con las comidas del menú que no tienen ingredientes definidos: se omiten sin más o se avisa al usuario de cuáles son? (round 2)
- Si la generación falla por un error, ¿qué debe ver el usuario y qué ocurre con la lista que ya existía? (round 2)
- Si dos personas generan o regeneran la lista a la vez, ¿qué resultado debe ver el hogar? (round 2)
- Si el mismo ingrediente aparece con nombres ligeramente distintos (mayúsculas, plural), ¿debe contarse como el mismo ingrediente y sumarse en una sola línea, o quedar como líneas separadas? (round 2)
- Al regenerar la lista, ¿qué pasa con los productos que una persona añadió a mano (la gestión de añadirlos pertenece a la historia #40)? ¿Se conservan o se eliminan? (round 3)

## Pending proposals and open questions

None.
