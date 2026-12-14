# Refinement of #47: Keep track of pantry items and their expiry dates

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede consultar y modificar los productos de la despensa y sus fechas de caducidad: el propietario y su pareja con los mismos permisos, o hay diferencias entre ellos? -> El propietario y su pareja comparten el hogar y ambos pueden consultar y modificar los productos con los mismos permisos. (round 1)
- ¿Qué quieren poder hacer exactamente con los productos? Por ejemplo: añadir un producto con su fecha de caducidad, indicar cantidad, editarlo, quitarlo al consumirlo, ver cuáles caducan pronto o recibir avisos de caducidad. -> Registrar un producto con su fecha de caducidad y consultar la lista de productos con sus fechas. (round 1)
- ¿Qué beneficio buscan con este control? Por ejemplo: evitar tirar comida caducada, saber qué hay en casa antes de comprar o aprovechar antes lo que caduca antes. -> Éxito: el hogar tira menos comida porque se le olvidó que la tenía. (round 1)
- ¿Cómo sabrán que funciona bien? ¿Qué tendría que poder hacer cada uno para darlo por bueno? -> Éxito: el hogar tira menos comida porque se le olvidó que la tenía. (round 1)
- ¿Qué datos debe tener cada producto (por ejemplo nombre y cantidad) y cuáles son obligatorios? ¿Se puede registrar el mismo producto varias veces con distintas fechas de caducidad? ¿Se admiten fechas de caducidad que ya han pasado? -> Cada producto tiene nombre, cantidad con unidad opcional y fecha de caducidad opcional. Si el mismo producto se compra dos veces con fechas de caducidad distintas, se guardan como dos productos separados, uno por fecha. No se puede guardar un producto sin nombre o con cantidad igual o menor que cero, y el usuario ve un mensaje que explica el motivo. Se admite una fecha de caducidad pasada y el producto se muestra como caducado de inmediato. (round 2)
- Una vez registrado un producto, ¿qué pueden hacer con él: corregirlo, borrarlo (por ejemplo, al consumirlo o tirarlo)? Cuando un producto ya ha caducado, ¿sigue en la lista, se marca como caducado o se elimina? -> La despensa es compartida por todo el hogar: cualquiera de las dos personas puede añadir, editar o quitar productos, y ambas ven la misma despensa. Los productos cuya fecha de caducidad ya ha pasado se muestran como caducados y siguen en la despensa hasta que alguien los quita. (round 2)
- ¿Qué debe ver el usuario si intenta registrar un producto sin nombre, con una fecha no válida o si no se puede guardar el producto? -> Si se intenta guardar un producto sin nombre o con cantidad igual o menor que cero, no se permite y el usuario ve un mensaje que explica el motivo. (round 2)
- ¿Qué debe pasar si los dos modifican el mismo producto a la vez, si la lista está vacía o si un producto no tiene fecha de caducidad conocida? -> Se permiten productos sin fecha de caducidad, como la sal o el arroz, y nunca aparecen como próximos a caducar. (round 2)

## Out of scope (chosen by the user)

- ¿Qué sitios de almacenamiento entran en el alcance y se debe indicar dónde está cada producto? (round 1)
- ¿Debe este control relacionarse con la lista de la compra y el menú semanal, por ejemplo descontando de la lista lo que ya hay en casa, o queda fuera de esta historia? (round 1)
- Si el hogar se deshace o una de las dos personas deja de formar parte de él, ¿qué ocurre con los productos registrados y con el acceso de esa persona? (round 2)
- Si un producto no se puede guardar por un motivo distinto a la falta de nombre o a una cantidad no válida (por ejemplo, una fecha de caducidad que no se entiende, o un fallo al guardar estando en el supermercado), ¿qué debe ver el usuario y qué pasa con lo que había escrito? (round 3)
- Si las dos personas modifican o quitan el mismo producto a la vez, ¿qué debe pasar y qué debe ver cada una? (round 3)
- ¿Qué debe ver el usuario cuando la despensa está vacía? (round 3)

## Pending proposals and open questions

None.
