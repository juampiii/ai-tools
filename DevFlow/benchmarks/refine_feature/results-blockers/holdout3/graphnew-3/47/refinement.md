# Refinement of #47: Keep track of pantry items and their expiry dates

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede registrar, consultar, modificar y eliminar productos de la despensa: tanto el titular como su pareja, con los mismos permisos? -> Tanto el titular como su pareja pueden registrar, consultar, modificar y eliminar los productos de la despensa del hogar, con los mismos permisos. (round 1)
- ¿Qué debe poder hacer exactamente cada persona con los productos? Por ejemplo: añadir un producto con su fecha de caducidad, ver qué hay y qué caduca antes, cambiar cantidades o fechas, y quitar un producto cuando se acaba o se tira. -> Añadir un producto con su fecha de caducidad, consultar la lista de productos ordenada por fecha de caducidad, corregir sus datos y quitarlo. (round 1)
- ¿Para qué quieren llevar este control? ¿Cuál es el beneficio principal: evitar que se tire comida caducada, saber qué hay en casa antes de comprar, aprovechar lo que caduca antes al planificar el menú, u otro? -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Cómo sabrán que esto funciona bien? ¿Qué resultado concreto esperan ver, por ejemplo menos comida tirada o poder ver en el supermercado qué ya tienen? -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Debe la aplicación avisar cuando un producto esté a punto de caducar o ya haya caducado, o basta con poder consultarlo en la lista? -> An item counts as expiring soon when its expiry date is within the next 3 days, including today. Items whose expiry date has already passed are shown as expired, and they stay in the pantry until someone removes them. Phone notifications or reminders about expiring food are out of scope for this story. (round 1)
- ¿Qué datos tiene cada producto de la despensa (por ejemplo nombre, cantidad, unidad) y cuáles son obligatorios para poder guardarlo? -> Cada producto de la despensa tiene un nombre, una cantidad con unidad opcional y una fecha de caducidad opcional. No se puede guardar un producto sin nombre o con cantidad igual o menor que cero, y el usuario ve un mensaje que explica el motivo. (round 2)
- ¿Puede haber productos sin fecha de caducidad? ¿Y puede estar el mismo producto repetido en la lista con fechas de caducidad distintas (por ejemplo dos botes de tomate que caducan en días diferentes)? -> Se permiten productos sin fecha de caducidad, como la sal o el arroz, y nunca aparecen como próximos a caducar. Si se compra dos veces el mismo producto con fechas de caducidad distintas, se guarda como dos productos separados, uno por fecha. (round 2)

## Out of scope (chosen by the user)

- ¿Qué lugares de almacenamiento entran en el alcance? (round 1)
- ¿Debe esta función relacionarse con el resto del épico, por ejemplo para que la lista de la compra generada desde el menú semanal (#39) tenga en cuenta lo que ya hay en casa, o queda fuera de alcance por ahora? (round 1)
- Al quitar un producto, ¿desaparece sin más de la despensa o debe quedar algún registro de lo que se quitó? ¿Hay que distinguir si se quitó porque se acabó o porque se tiró? (round 2)

## Pending proposals and open questions

None.
