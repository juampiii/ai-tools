# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Needs refinement
**Round:** 2

## Confirmed decisions

- ¿Quién puede usar la lista sin conexión: tanto el titular como su pareja, con los mismos permisos? -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. (round 1)
- ¿Qué necesitan poder hacer con la lista cuando no hay conexión: solo consultarla, o también marcar productos como comprados, añadir, modificar o quitar productos? -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. The list available without connection is the last version the phone received while it was online. Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection. Generating or regenerating the list from the weekly menu is not possible without connection; the user sees a message saying it needs a connection. Changing the weekly menu or the recipes without connection is out of scope for this story. (round 1)
- ¿Cuál es el beneficio buscado para el usuario al usar la lista sin conexión en el supermercado? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. (round 1)
- ¿Cómo sabrán el titular y su pareja que funciona correctamente? ¿Qué situación concreta debería poder resolverse para darlo por bueno? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. (round 1)
- ¿Qué entra en el alcance: solo la lista de la compra, o también otras partes como las recetas o el menú semanal? ¿Y los cambios hechos sin conexión deben verlos después los dos miembros del hogar? -> Changing the weekly menu or the recipes without connection is out of scope for this story. Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything. (round 1)

## Out of scope (chosen by the user)

- ¿Hay algún límite de tiempo sin conexión, de número de cambios hechos sin conexión o de productos añadidos a mano sin conexión? Si lo hay, ¿cuál es y qué debe ver el usuario al alcanzarlo? (round 2)
- Cuando alguien añade a mano un producto que repite uno que ya está en la lista, ¿qué debe pasar: se añade como una línea aparte, se avisa al usuario, o se combina con la existente (por ejemplo, sumando cantidades cuando tienen la misma unidad)? (round 2)

## Pending proposals and open questions

None.
