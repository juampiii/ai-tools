# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quiénes son los usuarios que usarán la lista sin conexión y qué papel tiene cada uno (por ejemplo, quien crea la lista y quien compra, o si se comparte con otras personas)? -> Cualquier persona del hogar puede abrir la lista de la compra y marcar productos como comprados mientras el teléfono no tiene conexión. (round 1)
- ¿Qué debe poder hacer el usuario con la lista cuando no tiene conexión: solo consultarla, marcar productos como comprados, añadir productos, quitarlos o editarlos? -> Cualquier persona del hogar puede abrir la lista y marcar productos como comprados sin conexión. Sin conexión se puede añadir productos a mano, pero no quitar productos ni vaciar la lista (solo con conexión). Generar o regenerar la lista desde el menú semanal no es posible sin conexión y se muestra un mensaje que indica que se necesita conexión. Cambiar el menú semanal o las recetas sin conexión queda fuera del alcance de esta historia. (round 1)
- ¿Qué beneficio concreto busca el usuario al poder usar la lista sin conexión en el supermercado? -> Que el hogar pueda terminar la compra aunque el supermercado no tenga señal, y que no se pierda nada de lo marcado. (round 1)
- ¿Cómo sabrá el usuario (y el negocio) que la funcionalidad funciona correctamente? ¿Qué resultado concreto se considera aceptable? -> Que el hogar pueda terminar la compra aunque el supermercado no tenga señal, y que no se pierda nada de lo marcado. (round 1)
- ¿Qué queda dentro y fuera del alcance: qué listas estarán disponibles sin conexión (todas, solo las que el usuario elija, solo la activa) y se incluye algo más que la lista, como imágenes o precios? -> Sin conexión está disponible la última versión de la lista que el teléfono recibió estando online. Si el teléfono nunca ha abierto la lista con conexión, se muestra un mensaje indicando que la lista todavía no está disponible y que hay que conectarse una vez antes. Generar o regenerar la lista desde el menú semanal no es posible sin conexión (mensaje que indica que se necesita conexión). Cambiar el menú semanal o las recetas sin conexión queda fuera del alcance de esta historia. (round 1)
- Cuando el teléfono recupera la conexión, ¿qué debe pasar con lo marcado y añadido sin conexión si otra persona del hogar cambió la misma lista mientras tanto (por ejemplo, marcó o quitó el mismo producto)? ¿Qué cambio prevalece? -> Si dos personas marcan el mismo producto como comprado sin conexión, queda comprado una sola vez y no se trata como conflicto. Si una persona marca un producto como comprado y otra lo desmarca, prevalece el cambio más reciente cuando ambas vuelvan a tener conexión. Los cambios hechos sin conexión se guardan en el teléfono y se envían automáticamente al hogar cuando vuelve la conexión, sin que el usuario haga nada. (round 2)

## Out of scope (chosen by the user)

- ¿Hay algún límite en el uso sin conexión, como el tiempo máximo que puede pasar el teléfono sin conexión o el número máximo de productos que se pueden añadir a mano? (round 2)
- ¿Se puede añadir a mano, sin conexión, un producto que ya está en la lista? Si se puede, ¿se suma a la cantidad del producto existente, se crea una línea aparte o se avisa a la persona? (round 2)
- Si mientras el teléfono estaba sin conexión otra persona del hogar, con conexión, quitó un producto o vació o regeneró la lista, ¿qué pasa al recuperar la conexión con lo que se marcó o añadió a mano sin conexión sobre ese producto o esa lista? ¿Se conserva, se descarta o se avisa a la persona? (round 3)

## Pending proposals and open questions

None.
