# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú: solo la persona propietaria, solo su pareja, o las dos? -> Tanto la persona propietaria como su pareja pueden generar la lista del hogar. (round 1)
- ¿Qué debe poder hacer exactamente la persona usuaria? Por ejemplo, ¿qué menú se usa (la semana actual, otra semana elegida) y qué contiene la lista resultante? -> The list covers every recipe of the whole planned week. Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. (round 1)
- ¿Qué beneficio buscan con esta funcionalidad? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán la pareja y el producto que la funcionalidad funciona? ¿Qué resultado concreto debe verse al generar la lista? -> Success is: the two people no longer work out by hand what to buy. Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. If the menu is empty, the user sees a message saying there is nothing to generate. (round 1)
- ¿Qué entra y qué no entra en esta historia? ¿Se limita a generar la lista desde el menú, o también incluye editarla, marcar productos como comprados o añadir productos sueltos? -> Esta historia solo cubre generar la lista desde el menú. Editarla y gestionarla queda para la historia #40 «Manage the household shopping list». (round 1)
- Si ya existe una lista generada y se vuelve a generar, ¿se crea una lista nueva, se sustituye la anterior o se actualiza? ¿Qué pasa con lo que la pareja haya editado o marcado en la lista anterior? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 2)
- Si el menú semanal cambia después de generar la lista, ¿la lista se actualiza sola o hay que volver a generarla? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 2)
- ¿La lista generada es una única lista del hogar que ven las dos personas en su teléfono, o cada una tiene la suya? -> La lista generada es una única lista del hogar que ven las dos personas. (round 2)

## Out of scope (chosen by the user)

- ¿Cuándo se consideran «iguales» dos ingredientes de recetas distintas: solo con el mismo nombre exacto, o también si cambian mayúsculas, plurales o tildes (por ejemplo «tomate» y «Tomates»)? (round 2)
- Si un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo «sal» con 1 cucharadita y «sal al gusto»), ¿cómo debe mostrarse en la lista? (round 2)
- Al sumar cantidades, ¿se usan las cantidades de cada receta tal cual están escritas, o se ajustan al número de raciones o personas planificadas en el menú? (round 2)
- Si la misma receta aparece varias veces en la semana, ¿se multiplican sus cantidades por cada aparición? (round 2)
- ¿Qué debe ocurrir si una receta del menú ha sido borrada o modificada, o si el menú está solo parcialmente planificado (días sin receta)? (round 2)

## Pending proposals and open questions

None.
