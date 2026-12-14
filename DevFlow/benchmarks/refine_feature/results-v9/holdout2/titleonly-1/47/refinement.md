# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Needs refinement
**Round:** 2

## Confirmed decisions

- ¿Quiénes son los usuarios que usarán la lista de la compra sin conexión y qué rol tiene cada uno (por ejemplo, quien crea la lista y quien la comparte o solo la consulta)? -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. (round 1)
- ¿Qué debe poder hacer el usuario con la lista cuando no tiene conexión: solo consultarla, o también marcar productos como comprados, añadir, editar o borrar productos? -> Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. The list available without connection is the last version the phone received while it was online. Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection. Changing the weekly menu or the recipes without connection is out of scope for this story. (round 1)
- ¿Qué beneficio busca el usuario con esto (por ejemplo, poder hacer la compra en supermercados sin cobertura sin perder su lista)? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. (round 1)
- ¿Cómo sabremos que funciona bien desde el punto de vista del usuario (qué resultado concreto debe ver estando sin conexión en el supermercado)? -> Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost. Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything. While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent. (round 1)
- ¿Qué queda dentro y fuera del alcance: todas las listas o solo algunas, y se incluyen otras funciones además de la lista (por ejemplo, recetas, precios u ofertas)? -> Generating or regenerating the list from the weekly menu is not possible without connection; the user sees a message saying it needs a connection. Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection. Changing the weekly menu or the recipes without connection is out of scope for this story. (round 1)

## Out of scope (chosen by the user)

- ¿Hay algún límite en el tiempo que la lista puede usarse sin conexión, en el número de cambios pendientes que pueden acumularse o en lo antigua que puede ser la última versión recibida de la lista? Si lo hay, ¿cuál es y qué debe ver el usuario al alcanzarlo? (round 2)

## Pending proposals and open questions

None.
