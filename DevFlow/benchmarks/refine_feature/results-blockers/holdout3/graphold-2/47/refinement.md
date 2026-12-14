# Refinement of #47: Keep track of pantry items and their expiry dates

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede ver y modificar los productos de la despensa: tanto la persona titular como su pareja, con los mismos permisos, o hay diferencias entre ellas? -> Ambas personas del hogar pueden ver y modificar la despensa con los mismos permisos. (round 1)
- ¿Qué quieren poder hacer exactamente con los productos? Por ejemplo: añadir un producto, indicar cantidad, indicar fecha de caducidad, modificarlo, marcarlo como consumido o tirado, o consultar la lista. -> The pantry is shared by the whole household; either person can add, edit or remove items, and both see the same pantry. Each pantry item has a name, a quantity with an optional unit and an optional expiry date. The pantry list can be sorted by expiry date, with the soonest dates first and items without a date at the end. (round 1)
- ¿Qué beneficio buscan con este control: evitar que se estropee comida, saber qué hay en casa antes de ir a comprar, aprovechar antes lo que caduca antes u otro motivo? -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Cómo sabrán que la funcionalidad cumple su objetivo? Por ejemplo: ver de un vistazo qué caduca pronto, o tirar menos comida. -> Success is: the household throws away less food because they forgot it was there. An item counts as expiring soon when its expiry date is within the next 3 days, including today. The pantry list can be sorted by expiry date, with the soonest dates first and items without a date at the end. (round 1)
- ¿Debe la app avisar cuando un producto esté cerca de caducar o ya haya caducado? Si es así, ¿con cuánta antelación y de qué forma? -> An item counts as expiring soon when its expiry date is within the next 3 days, including today. Items whose expiry date has already passed are shown as expired, and they stay in the pantry until someone removes them. Phone notifications or reminders about expiring food are out of scope for this story. (round 1)
- ¿Se pueden repetir nombres de producto (por ejemplo, el mismo producto con distintas fechas de caducidad)? ¿Hay un máximo de productos en la despensa? ¿Qué cantidades son válidas: puede ser cero, puede ser decimal? -> Si el mismo producto se compra dos veces con fechas de caducidad distintas, se guarda como dos artículos separados, uno por fecha. No se permite guardar un artículo sin nombre ni con cantidad cero o menor, y se muestra un mensaje que explica el motivo. (round 2)
- ¿Qué debe ver la persona si intenta guardar un producto sin nombre, sin cantidad, con una cantidad no válida o con una fecha incorrecta? -> El nombre y la cantidad son obligatorios; la unidad y la fecha de caducidad son opcionales. (round 2)
- ¿Se puede introducir un producto con una fecha de caducidad que ya ha pasado? Si se puede, ¿se muestra directamente como caducado? -> Se puede introducir una fecha de caducidad ya pasada y el artículo se muestra como caducado de inmediato. Los artículos cuya fecha ya ha pasado se muestran como caducados y siguen en la despensa hasta que alguien los elimine. (round 2)

## Out of scope (chosen by the user)

- ¿Qué lugares de almacenamiento debe cubrir el control de la despensa: armarios de cocina, nevera y congelador, o solo alguno de ellos? ¿Quieren distinguir en qué sitio está cada producto? (round 1)
- ¿Debe la despensa relacionarse con la lista de la compra y el menú semanal? Por ejemplo, no comprar lo que ya hay en casa o añadir a la lista lo que se ha acabado. ¿O queda fuera de esta historia? (round 1)
- Cuando un producto se consume en parte o se acaba del todo, ¿se cambia la cantidad a mano y el producto desaparece solo al llegar a cero, o hay que quitarlo explícitamente? ¿Se puede deshacer un borrado? (round 2)
- Si una de las dos personas deja el hogar o abandona la app, ¿se conservan los productos de la despensa para la otra persona? (round 2)
- Si dos personas modifican el mismo producto a la vez, ¿qué debe pasar y qué debe ver cada una? (round 2)
- ¿Cómo se ordenan los productos que tienen la misma fecha de caducidad? ¿Qué debe ver la persona cuando la despensa está vacía? (round 2)
- ¿Se admiten cantidades decimales (por ejemplo 0,5 kg o 1,5 litros) o solo números enteros? (round 3)
- ¿Hay un número máximo de productos que se puedan guardar en la despensa? Si lo hay, ¿cuál es y qué debe ver la persona al alcanzarlo? (round 3)

## Pending proposals and open questions

None.
