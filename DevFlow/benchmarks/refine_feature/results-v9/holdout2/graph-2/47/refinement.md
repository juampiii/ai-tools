# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién usará la lista sin conexión: ambas personas del hogar (titular y pareja) con los mismos permisos, o hay diferencias entre ellas? -> Tanto la persona titular como su pareja pueden usar la lista sin conexión, con las mismas capacidades. (round 1)
- ¿Qué debe poder hacer cada persona con la lista cuando no hay conexión en el supermercado (por ejemplo, verla, marcar productos como comprados, añadir o quitar productos)? -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. The list available without connection is the last version the phone received while it was online. Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection. (round 1)
- ¿Cuál es el beneficio que se busca con esta funcionalidad? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. The list available without connection is the last version the phone received while it was online. (round 1)
- ¿Cómo sabrán las personas usuarias que la funcionalidad cumple su objetivo? ¿Qué resultado concreto debe verse en el supermercado sin conexión? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? Por ejemplo, ¿incluye generar la lista desde el menú semanal o gestionar la lista, o solo usar una lista ya existente? -> Generating or regenerating the list from the weekly menu is not possible without connection; the user sees a message saying it needs a connection. Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection. Changing the weekly menu or the recipes without connection is out of scope for this story. (round 1)
- Si una de las dos personas hace cambios sin conexión, ¿deben verse esos cambios en el móvil de la otra persona cuando haya conexión de nuevo? ¿Y qué debe pasar si las dos cambian lo mismo? -> Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything. If both people mark the same item as bought while offline, it simply stays bought once; this is not treated as a conflict. If one person marks an item as bought and the other unmarks it, the most recent change wins when both are back online. (round 1)
- Cuando una persona añade productos a mano sin conexión, ¿los ve la otra persona al volver la conexión? -> Los productos añadidos a mano sin conexión se envían automáticamente al hogar al volver la conexión y la otra persona los ve en su lista. (round 2)
- Si una persona abre la lista sin conexión y nunca la había recibido en ese móvil, ¿qué debe ver? ¿Y si la lista guardada está desactualizada porque la otra persona la cambió antes de que este móvil la recibiera, debe avisársele? -> Si el móvil nunca ha abierto la lista con conexión, la persona ve un mensaje indicando que la lista aún no está disponible y que debe conectarse al menos una vez. La lista disponible sin conexión es la última versión que el móvil recibió estando con conexión. (round 2)
- ¿Debe la persona ver en pantalla que está sin conexión y si tiene cambios pendientes de enviar, para saber que no se ha perdido nada? -> Mientras no hay conexión, la persona ve un aviso claro de que está trabajando sin conexión y de que hay cambios pendientes de enviar. (round 2)

## Out of scope (chosen by the user)

- Si una persona añade a mano sin conexión un producto que ya está en la lista, ¿qué debe ocurrir: se duplica, se suman las cantidades o se le avisa de que ya existe? (round 2)
- ¿Hay un tiempo máximo durante el cual la lista guardada en el móvil sigue siendo utilizable sin conexión, o puede usarse indefinidamente? (round 2)
- Si una persona elimina un producto, vacía la lista o la regenera con conexión mientras la otra tiene cambios sin enviar (productos marcados o añadidos sin conexión), ¿qué debe pasar con esos cambios pendientes cuando vuelva la conexión? (round 2)
- Si al volver la conexión algún cambio no puede enviarse, ¿debe avisarse a la persona y qué debe ver exactamente? (round 2)

## Pending proposals and open questions

5. [non-blocking] Cuando una persona intenta borrar productos o vaciar la lista sin conexión, ¿qué mensaje debe ver? Proposal, pending confirmation: Se muestra un mensaje indicando que borrar productos o vaciar la lista necesita conexión, y la lista no cambia.
