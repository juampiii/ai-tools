# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quiénes usan la lista de la compra y con qué rol? Por ejemplo, ¿solo la persona propietaria de la lista o también otras personas con quienes la comparte? -> Cualquiera de las personas del hogar puede abrir la lista de la compra y marcar productos como comprados sin conexión de red en el teléfono. (round 1)
- ¿Qué debe poder hacer la persona sin conexión dentro del supermercado? Por ejemplo: ver la lista, marcar productos como comprados, añadir productos, editarlos o eliminarlos. -> Cualquiera de las personas del hogar puede abrir la lista y marcar productos como comprados sin conexión. La lista disponible sin conexión es la última versión que el teléfono recibió estando en línea. Añadir productos a mano está permitido sin conexión, pero eliminar productos y vaciar la lista solo se permiten con conexión. Los cambios hechos sin conexión se guardan en el teléfono y se envían al hogar automáticamente cuando vuelve la conexión, sin que la persona usuaria tenga que hacer nada. (round 1)
- ¿Qué beneficio busca la persona usuaria con esta capacidad? -> La persona puede hacer su compra en el supermercado con su lista disponible aunque no tenga cobertura o conexión. (round 1)
- ¿Cómo sabrán las personas usuarias y el negocio que la funcionalidad cumple su objetivo? ¿Qué resultado concreto se considera aceptable? -> El éxito es que el hogar pueda terminar la compra aunque el supermercado no tenga señal, y que no se pierda ningún producto marcado. (round 1)
- ¿Cuál es el alcance? ¿Aplica a todas las listas o solo a algunas, y hay situaciones o tipos de usuario que queden fuera de esta historia? -> Generar o regenerar la lista a partir del menú semanal no es posible sin conexión; la persona usuaria ve un mensaje que indica que necesita conexión. Añadir productos a mano está permitido sin conexión, pero eliminar productos y vaciar la lista solo con conexión. Si el teléfono nunca ha abierto la lista estando en línea, la persona usuaria ve un mensaje que indica que la lista aún no está disponible y debe conectarse una vez primero. Cambiar el menú semanal o las recetas sin conexión queda fuera del alcance de esta historia. (round 1)
- Si dos personas del hogar modifican la misma lista sin conexión (ambas marcan o desmarcan el mismo producto, o ambas añaden el mismo producto), ¿cuál debe ser el resultado? ¿Y si un producto marcado sin conexión fue eliminado por otra persona con conexión? -> Si dos personas marcan el mismo producto como comprado sin conexión, queda comprado una sola vez y no se trata como conflicto. Si una persona marca un producto como comprado y otra lo desmarca, gana el cambio más reciente cuando ambas recuperan la conexión. (round 2)

## Out of scope (chosen by the user)

- ¿Hay algún límite en el uso sin conexión, como un tiempo máximo durante el cual se pueda usar la última versión descargada de la lista, o un número máximo de productos añadidos a mano sin conexión? (round 2)
- Si la lista cambia mientras una persona está sin conexión (otra persona la vacía, la regenera o elimina un producto, o la persona deja el hogar), ¿qué ocurre con los cambios que esa persona hizo sin conexión cuando vuelve la conexión? (round 2)
- ¿Qué ve la persona si, al volver la conexión, los cambios guardados no se pueden enviar al hogar? (round 2)
- Si dos personas del hogar añaden a mano el mismo producto sin conexión, o alguien añade sin conexión un producto que ya existe en la lista, ¿debe aparecer una sola vez o duplicado? (round 3)

## Pending proposals and open questions

1. [non-blocking] ¿Qué ve la persona si intenta eliminar un producto o vaciar la lista sin conexión? Proposal, pending confirmation: La persona ve un mensaje que indica que eliminar productos o vaciar la lista requiere conexión, y la lista no cambia.
