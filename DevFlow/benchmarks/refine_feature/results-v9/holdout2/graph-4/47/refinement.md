# Refinement of #47: Use the shopping list in the supermarket without a network connection

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién usa la lista sin conexión: tanto la persona propietaria como su pareja, con las mismas posibilidades, o hay diferencias entre ellas? -> Cualquier persona del hogar puede abrir la lista de la compra y marcar productos como comprados mientras el móvil no tiene conexión. (round 1)
- ¿Qué debe poder hacer cada persona con la lista cuando no hay conexión: solo consultarla, o también marcar productos como comprados, añadir, editar o quitar productos? -> Sin conexión, cualquier persona del hogar puede abrir la lista de la compra y marcar productos como comprados, y añadir productos a mano. Borrar productos y vaciar la lista solo se permiten con conexión. Generar o regenerar la lista desde el menú semanal no es posible sin conexión; el usuario ve un mensaje que indica que necesita conexión. La lista disponible sin conexión es la última versión que el móvil recibió estando en línea. (round 1)
- ¿Cuál es el beneficio buscado? ¿Qué problema concreto tienen hoy en el supermercado cuando no hay conexión? -> El éxito es que el hogar pueda terminar la compra aunque el supermercado no tenga cobertura, y que no se pierda nada de lo marcado. La lista disponible sin conexión es la última versión que el móvil recibió estando en línea. (round 1)
- ¿Cómo sabrán la persona propietaria y su pareja que esto funciona? ¿Qué tienen que poder ver o hacer, sin conexión, para dar la función por buena? -> El éxito es que el hogar pueda terminar la compra aunque el supermercado no tenga cobertura, y que no se pierda nada de lo marcado. Los cambios hechos sin conexión se guardan en el móvil y se envían automáticamente al hogar cuando vuelve la conexión, sin que el usuario haga nada. Mientras está sin conexión, el usuario ve un aviso claro de que trabaja sin conexión y de que hay cambios pendientes de enviar. (round 1)
- Si una persona cambia la lista sin conexión, ¿debe ver la otra esos cambios cuando recupere la conexión? ¿Esto forma parte de este ítem? -> Los cambios hechos sin conexión se guardan en el móvil y se envían automáticamente al hogar cuando vuelve la conexión, sin que el usuario haga nada. Si ambas personas marcan el mismo producto como comprado sin conexión, queda simplemente como comprado una vez; no se trata como conflicto. Si una persona marca un producto como comprado y la otra lo desmarca, gana el cambio más reciente cuando ambas vuelven a estar en línea. (round 1)
- ¿Qué debe ver el usuario si nunca ha abierto la lista con conexión y no hay ninguna versión guardada en el móvil? ¿Y si el envío de los cambios pendientes falla al volver la conexión? ¿Qué mensaje ve al intentar borrar o vaciar la lista sin conexión? -> Si el móvil nunca ha abierto la lista estando en línea, el usuario ve un mensaje que indica que la lista aún no está disponible y que debe conectarse una vez primero. Añadir productos a mano está permitido sin conexión, pero borrar productos y vaciar la lista solo se permiten con conexión. (round 2)
- ¿Puede una persona desmarcar sin conexión un producto que estaba marcado como comprado? -> Sí, sin conexión se puede marcar y desmarcar un producto, y si dos personas hacen cambios opuestos gana el más reciente. (round 3)

## Out of scope (chosen by the user)

- ¿Qué entra en el alcance: solo la lista de la compra, o también las recetas y el menú semanal sin conexión? (round 1)
- ¿Qué datos debe tener un producto añadido a mano sin conexión, qué pasa si ya existe uno con el mismo nombre en la lista (se suma, se duplica o se avisa) y hay un límite de productos que se pueden añadir sin conexión? (round 2)
- Si una persona borra un producto o vacía la lista con conexión mientras la otra, sin conexión, lo marcaba como comprado o añadía productos, ¿qué debe pasar con esos cambios al reconectarse? ¿Y si la lista se regeneró desde el menú semanal mientras tanto? (round 2)
- Si la conexión en el supermercado es intermitente o muy débil, ¿se considera que hay conexión o no? ¿Qué pasa si la pareja añade el mismo producto a mano sin conexión desde sus dos móviles? ¿Y si una persona sale del hogar teniendo cambios pendientes? (round 2)
- Al reconectarse, ¿cómo ve cada persona los cambios hechos por la otra: basta con ver el estado actualizado de la lista o debe indicarse quién marcó o añadió cada producto? (round 2)
- ¿Cuánto tiempo puede estar la lista sin conexión antes de considerarse demasiado antigua, o no hay límite? Si hay límite, ¿qué debe ver la persona al superarlo? (round 3)
- Si al volver la conexión el envío de los cambios pendientes falla, ¿qué debe ver y qué debe poder hacer la persona? (round 3)

## Pending proposals and open questions

1. [blocking] Si la persona cierra la aplicación o reinicia el móvil antes de recuperar la conexión, ¿qué debe pasar con los cambios pendientes de enviar y con la lista disponible sin conexión? Proposal, pending confirmation: Los cambios pendientes de enviar y la última versión de la lista recibida en línea se conservan en el móvil aunque se cierre la aplicación o se reinicie el móvil, y se envían automáticamente al volver la conexión.
