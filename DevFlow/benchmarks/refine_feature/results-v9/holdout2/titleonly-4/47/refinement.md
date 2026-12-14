# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quiénes son los usuarios que usarán la lista de la compra sin conexión y qué rol tiene cada uno (por ejemplo, el dueño de la lista y las personas con las que la comparte)? -> Cualquier persona del hogar puede abrir la lista de la compra y marcar productos como comprados mientras el móvil no tiene conexión. (round 1)
- ¿Qué debe poder hacer cada usuario sin conexión: solo consultar la lista, marcar productos como comprados, o también añadir, editar y borrar productos? -> Sin conexión, cualquier persona del hogar puede abrir la lista y marcar productos como comprados. La lista disponible sin conexión es la última versión que el móvil recibió estando en línea. Añadir productos a mano se permite sin conexión, pero borrar productos y vaciar la lista solo se permiten con conexión. Generar o regenerar la lista a partir del menú semanal no es posible sin conexión; el usuario ve un mensaje indicando que necesita conexión. Cambiar el menú semanal o las recetas sin conexión queda fuera del alcance de esta historia. (round 1)
- ¿Qué beneficio busca el usuario con esta funcionalidad (por ejemplo, poder hacer la compra sin depender de la cobertura dentro del supermercado)? -> El hogar puede terminar la compra aunque el supermercado no tenga señal, y no se pierde nada de lo marcado. (round 1)
- ¿Cómo sabrá el usuario que funciona correctamente? ¿Qué resultado concreto se considera aceptable (por ejemplo, ver la lista completa y marcar productos sin conexión, y que los cambios aparezcan después al recuperar la red)? -> El hogar puede terminar la compra aunque el supermercado no tenga señal, y no se pierde nada de lo marcado. Los cambios hechos sin conexión se guardan en el móvil y se envían automáticamente al hogar cuando vuelve la conexión, sin que el usuario tenga que hacer nada. Mientras está sin conexión, el usuario ve un aviso claro de que trabaja sin conexión y de que hay cambios pendientes de enviar. (round 1)
- ¿Qué queda dentro y fuera del alcance: qué listas estarán disponibles sin conexión (todas, solo las activas, solo las que el usuario elija) y qué funciones quedan excluidas? -> La lista disponible sin conexión es la última versión que el móvil recibió estando en línea. Generar o regenerar la lista a partir del menú semanal no es posible sin conexión; el usuario ve un mensaje indicando que necesita conexión. Añadir productos a mano se permite sin conexión, pero borrar productos y vaciar la lista solo se permiten con conexión. Si el móvil nunca ha abierto la lista estando en línea, el usuario ve un mensaje indicando que la lista aún no está disponible y que debe conectarse una vez primero. Cambiar el menú semanal o las recetas sin conexión queda fuera del alcance de esta historia. (round 1)
- Si dos personas del hogar marcan o añaden el mismo producto sin conexión, o alguien lo cambia o lo borra en línea mientras otra persona está sin conexión, ¿qué cambio prevalece y qué ve el hogar como resultado final? Esto incluye qué pasa si dos personas añaden a mano el mismo producto. -> Si dos personas marcan el mismo producto como comprado sin conexión, queda comprado una sola vez y no se trata como conflicto. Si una persona lo marca como comprado y otra lo desmarca, prevalece el cambio más reciente cuando ambas vuelven a estar en línea. (round 2)
- Si al volver la conexión la lista cambió en línea (otra persona añadió, borró productos o la vació) mientras el móvil estaba sin conexión, ¿qué pasa con los cambios pendientes de ese móvil? -> Los cambios pendientes se guardan en el móvil y se envían automáticamente al hogar al volver la conexión, sin que el usuario haga nada. Si una persona marca un producto como comprado y otra lo desmarca, prevalece el cambio más reciente cuando ambas vuelven a estar en línea. (round 2)
- ¿Puede el usuario desmarcar un producto como comprado, o quitar un producto que él mismo añadió a mano, mientras está sin conexión? -> Sin conexión se puede marcar y desmarcar productos como comprados (prevalece el cambio más reciente) y añadir productos a mano. Borrar productos y vaciar la lista solo se permiten con conexión. (round 2)
- Si el usuario cierra la aplicación o reinicia el móvil estando sin conexión, ¿qué pasa con los cambios pendientes de enviar? -> Los cambios pendientes se conservan en el móvil y se envían al hogar cuando vuelve la conexión. (round 2)

## Out of scope (chosen by the user)

- Si al volver la conexión no se pueden enviar algunos cambios (por ejemplo, porque el producto ya no existe), ¿qué ve el usuario y qué se hace con esos cambios? (round 2)
- ¿Durante cuánto tiempo permanece disponible la lista sin conexión, y hay algún límite de tiempo o de cantidad de cambios pendientes que se puedan acumular sin conexión? (round 2)
- Si una persona deja el hogar, ¿conserva la lista guardada en su móvil y puede seguir viéndola o enviando cambios pendientes? (round 2)
- Cuando el usuario intenta borrar productos o vaciar la lista sin conexión, ¿qué mensaje debe ver? (round 2)

## Pending proposals and open questions

None.
