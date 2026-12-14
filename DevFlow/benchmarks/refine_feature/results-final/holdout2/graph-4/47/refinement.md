# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién usa la lista sin conexión y con qué permisos? ¿Lo hacen el titular y su pareja, ambos con las mismas posibilidades? -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. (round 1)
- ¿Qué puede hacer cada persona con la lista cuando no hay conexión? Por ejemplo, solo consultarla, marcar artículos como comprados, o también añadir, quitar o modificar artículos. -> Either person can open the list and mark items as bought offline. The offline list is the last version the phone received while online. Offline changes are kept on the phone and sent to the household automatically when the connection returns, without any user action. Adding items by hand is allowed offline. Deleting items and clearing the list require a connection. (round 1)
- ¿Cuál es el beneficio buscado para quien hace la compra? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. (round 1)
- ¿Cómo sabrán el titular y su pareja que la función cumple lo esperado? ¿Qué situación concreta deben poder resolver en el supermercado sin conexión para darla por buena? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. (round 1)
- ¿Qué entra y qué queda fuera de esta historia? ¿Cubre solo la lista de la compra generada desde el menú semanal, o también otras partes como las recetas o el menú? ¿Incluye que los cambios hechos por una persona sin conexión los vea la otra al recuperar la conexión? -> In scope: offline changes are kept on the phone and sent to the household automatically when the connection returns. Generating or regenerating the list from the weekly menu is not possible offline; the user sees a message saying it needs a connection. Out of scope: changing the weekly menu or the recipes without connection. (round 1)
- Si el titular y su pareja marcan el mismo artículo como comprado sin conexión, cada uno en su móvil, o uno de ellos trabaja con una lista desactualizada, ¿qué debe quedar en la lista compartida al recuperar la conexión? ¿Y si ambos añaden a mano el mismo artículo que ya existe en la lista? -> If both people mark the same item as bought offline, it stays bought once; this is not treated as a conflict. If one marks it as bought and the other unmarks it, the most recent change wins once both are back online. (round 2)
- Si mientras una persona está sin conexión la otra borra un artículo, vacía la lista o la regenera desde el menú, ¿qué debe pasar al recuperar la conexión con los artículos que la primera marcó o añadió sin conexión? -> Changes made offline are kept on the phone and sent to the household automatically when the connection returns, without any action from the user. Nothing marked is lost, and the household can finish shopping even without signal at the supermarket. (round 2)
- ¿Cómo llega la lista al móvil para poder usarla sin conexión: se guarda automáticamente cada vez que el móvil se conecta, o la persona debe prepararla antes de ir al supermercado? ¿Qué debe ver quien intenta abrir la lista sin conexión si nunca se descargó en ese móvil? -> The list available offline is the last version the phone received while online. If the phone has never opened the list while online, the user sees a message saying the list is not available yet and must connect once first. (round 2)
- ¿Qué debe ver la persona cuando intenta borrar artículos o vaciar la lista sin conexión? -> Adding items by hand is allowed offline. Deleting items and clearing the list are only allowed with a connection. (round 2)
- ¿Cómo debe saber la persona que sus cambios hechos sin conexión aún no se han enviado, y cuándo ya se han enviado al hogar? -> Offline changes are kept on the phone and sent automatically when the connection returns. While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent. (round 2)

## Out of scope (chosen by the user)

- ¿Hay un tiempo máximo durante el que los cambios hechos sin conexión se conservan en el móvil esperando a poder enviarse, o se conservan sin límite hasta que vuelva la conexión? (round 2)
- ¿Puede una persona desmarcar sin conexión un artículo que marcó como comprado, o también uno que ya estaba marcado en la última versión recibida? (round 2)
- Si las dos personas añaden a mano sin conexión el mismo artículo, o uno que ya existe en la lista, ¿debe quedar una sola línea, sumarse las cantidades o quedar el artículo duplicado? (round 3)
- Si al recuperar la conexión algún cambio hecho sin conexión no puede aplicarse (por ejemplo, el artículo ya fue borrado por la otra persona), ¿qué debe ver la persona y qué debe pasar con ese cambio? (round 3)
- Tras recuperar la conexión, ¿cómo debe saber la persona que sus cambios pendientes ya se enviaron al hogar? Hoy solo está definido el aviso de cambios pendientes mientras no hay conexión. (round 3)

## Pending proposals and open questions

None.
