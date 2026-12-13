# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 5

## Confirmed decisions

- ¿Quién puede generar la lista de la compra a partir del menú semanal: solo la persona propietaria o también su pareja? -> Ambas personas del hogar pueden generar la lista de la compra. (round 1)
- ¿De qué menú se genera la lista: siempre el de la semana en curso, o la persona puede elegir otra semana? -> The list covers every recipe of the whole planned week. (round 1)
- ¿Qué resultado debe obtener la persona al generar la lista y qué beneficio busca con ello? -> La persona obtiene una lista con todos los ingredientes de las recetas del menú, para no tener que revisarlas una a una antes de ir a comprar. (round 1)
- ¿Cómo sabrán la persona propietaria y su pareja que la función cumple lo esperado? ¿Qué debe cumplirse para darla por buena? -> Success is: the two people no longer work out by hand what to buy. The list covers every recipe of the whole planned week. (round 1)
- ¿Qué entra en esta historia y qué queda fuera? En concreto, ¿esta historia solo cubre generar la lista, y la gestión posterior (añadir, quitar o marcar productos) pertenece a la historia #40? -> Esta historia cubre únicamente generar la lista desde el menú. La gestión posterior de la lista queda en la historia #40. (round 1)
- Cuando el mismo ingrediente aparece en varias recetas del menú, ¿se junta en una sola línea sumando cantidades? ¿Qué se hace si las unidades son distintas (por ejemplo gramos y cucharadas)? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. (round 1)
- ¿Cómo debe aparecer en la lista un ingrediente sin cantidad ni unidad, como «sal al gusto»? -> Aparece una sola vez, solo con su nombre y sin cantidad, aunque esté en varias recetas. (round 1)
- Si ya existe una lista de la compra y se genera otra desde el menú, ¿qué ocurre con la lista existente: se reemplaza, se le añaden los productos nuevos o se conservan ambas? Y si el menú está vacío o sus recetas no tienen ingredientes, ¿qué debe ver la persona? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. If the menu is empty, the user sees a message saying there is nothing to generate. (round 1)
- Si la misma receta aparece varias veces en el menú de la semana (por ejemplo, en la comida y en la cena), ¿se cuentan sus ingredientes cada vez que aparece o una sola vez? Y si una receta se edita o se elimina después de generar la lista, ¿la lista cambia sola o se mantiene hasta que se regenere? -> If the menu changes after the list was generated, the list is regenerated on the user's request, and items already marked as bought are kept. (round 2)
- Al volver a generar la lista, ¿qué pasa con los productos añadidos a mano y con los que aún no están marcados como comprados: se sustituyen, se conservan o se combinan con los nuevos? Si un producto marcado como comprado vuelve a salir del menú, ¿aparece otra vez como pendiente? -> Al regenerar la lista se conservan los productos ya marcados como comprados. (round 2)
- Al regenerar la lista, ¿qué ocurre con los productos que alguien añadió a mano y con los que aún no están marcados como comprados: se conservan, se sustituyen o se combinan con los del menú? -> The list is regenerated only on the user's request, when the menu has changed since it was generated. Items already marked as bought are kept. Adding items by hand, marking items as bought and clearing the list belong to the sibling story #40. (round 3)
- Si un producto ya marcado como comprado vuelve a salir de las recetas del menú al regenerar la lista, ¿aparece otra vez como pendiente o se mantiene como comprado? -> The list is regenerated only on the user's request, when the menu has changed since it was generated. Items already marked as bought are kept, so they stay bought. (round 3)
- Al regenerar la lista desde el menú, ¿qué pasa con los productos que aún no están marcados como comprados y con los que alguien añadió a mano? ¿Se conservan tal cual, se sustituyen por los del menú o se combinan con ellos? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 4)

## Out of scope (chosen by the user)

- ¿La lista se genera siempre con el menú de la semana en curso, o la persona puede elegir otra semana (por ejemplo, la próxima)? Además, ¿se considera el mismo ingrediente aunque el nombre varíe en mayúsculas o plural (por ejemplo, «tomate» y «Tomates»)? (round 2)
- Si el menú tiene recetas pero ninguna tiene ingredientes, ¿qué debe ver la persona? Y si la generación falla por otro motivo, ¿qué mensaje debe recibir? (round 2)
- Si la misma receta aparece varias veces en el menú de la semana (por ejemplo, en la comida y en la cena), ¿se cuentan sus ingredientes cada vez que aparece, duplicando las cantidades, o una sola vez? (round 3)
- Si una receta se edita o se elimina del menú después de generar la lista, al regenerarla, ¿se quitan de la lista los productos que venían de esa receta y aún no están comprados? (round 3)

## Pending proposals and open questions

None.
