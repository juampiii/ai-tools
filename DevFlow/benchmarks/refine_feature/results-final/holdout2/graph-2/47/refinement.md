# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quién usará la lista sin conexión y con qué papel? ¿Tanto la persona titular del hogar como su pareja, con los mismos permisos? -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. (round 1)
- ¿Qué podrá hacer cada persona con la lista cuando no hay conexión? Por ejemplo: solo consultarla, marcar productos como comprados, añadir, editar o quitar productos. -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. The list available without connection is the last version the phone received while it was online. Generating or regenerating the list from the weekly menu is not possible without connection; the user sees a message saying it needs a connection. Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection. (round 1)
- ¿Qué beneficio concreto se busca con esta función? -> Poder hacer la compra completa con la lista en el supermercado aunque no haya cobertura, sin depender de la conexión. (round 1)
- ¿Cómo sabrán el titular y su pareja que la función cumple su objetivo? ¿Qué resultado concreto debe verse en el supermercado sin conexión? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. (round 1)
- ¿Qué entra en el alcance? ¿Solo la lista de la compra, o también las recetas y el menú semanal sin conexión? ¿Entran los productos sin cantidad, como "sal al gusto"? -> Changing the weekly menu or the recipes without connection is out of scope for this story. (round 1)
- ¿Hay algún límite en lo que se puede hacer sin conexión, como un máximo de productos añadidos a mano o un tiempo máximo de uso de la lista sin conexión? ¿Se puede desmarcar un producto que se marcó como comprado sin conexión? -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. If one person marks an item as bought and the other unmarks it, the most recent change wins when both are back online. (round 2)
- Cuando el móvil recupera la conexión, ¿qué ocurre con los productos marcados o añadidos sin conexión? ¿Se envían automáticamente y la pareja los ve enseguida? ¿Qué pasa si la lista se ha regenerado o cambiado con conexión mientras tanto? -> Al recuperar la conexión, los cambios hechos sin conexión se envían automáticamente a la lista compartida y la pareja los ve, sin que se pierda ningún producto marcado. (round 2)
- Si ambas personas, cada una sin conexión, marcan o añaden productos (incluso el mismo), ¿cómo debe quedar la lista final? ¿Y si una persona marca como comprado un producto que la otra ya quitó, o que desapareció al regenerar la lista? -> If both people mark the same item as bought while offline, it simply stays bought once; this is not treated as a conflict. If one person marks an item as bought and the other unmarks it, the most recent change wins when both are back online. (round 2)
- ¿Qué debe ver la persona al intentar borrar productos o vaciar la lista sin conexión? Si nunca descargó la lista con conexión y la abre sin red, ¿qué debe ocurrir? ¿Debe indicarse que está viendo una versión que puede no estar actualizada? -> The list available without connection is the last version the phone received while it was online. While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent. Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection. If the phone has never opened the list while online, the user sees a message saying the list is not available yet and must connect once first. (round 2)
- Si se pierde la conexión a mitad de una acción, como marcar un producto o añadirlo, ¿qué debe ocurrir con esa acción? -> Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything. Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. (round 2)
- ¿Cómo debe saber la persona que está sin conexión y si sus cambios ya se han compartido con su pareja? -> Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything. While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent. (round 2)

## Out of scope (chosen by the user)

- ¿Los productos sin cantidad, como "sal al gusto", deben poder consultarse y marcarse como comprados sin conexión igual que los demás? (round 2)
- ¿Hay un máximo de productos que se puedan añadir a mano sin conexión, o un tiempo máximo de uso de la lista sin conexión antes de tener que reconectar? Si no hay límites, ¿lo damos por válido así? (round 3)
- Si mientras una persona está sin conexión la lista se regenera o la otra persona quita un producto, y la primera había marcado o añadido ese producto, ¿qué debe pasar con ese cambio al reconectar? ¿Se conserva el producto, se descarta, y se avisa a la persona? (round 3)
- Si cada persona, sin conexión, añade a mano el mismo producto (por ejemplo «leche»), ¿debe quedar una sola línea o dos líneas duplicadas al reconectar? (round 3)
- ¿Qué mensaje debe ver la persona cuando intenta borrar productos o vaciar la lista sin conexión? ¿Y qué debe ver si algún cambio hecho sin conexión no se puede enviar al reconectar? (round 3)
- Sin conexión, ¿se puede editar un producto que ya está en la lista (cambiar su nombre, cantidad o unidad), o solo consultarlo, marcarlo y desmarcarlo, y añadir productos nuevos? (round 5)

## Pending proposals and open questions

None.
