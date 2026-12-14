# Refinement of #47: Keep track of pantry items and their expiry dates

**Status:** Ready for technical planning
**Round:** 1

## Confirmed decisions

- ¿Quién puede usar esta función y con qué permisos? ¿Las dos personas del hogar (la persona titular y su pareja) pueden ver y modificar por igual los productos de la despensa? -> La persona titular y su pareja comparten el mismo hogar y tienen los mismos permisos: ambas pueden ver, añadir, modificar y quitar productos. (round 1)
- ¿Qué quieren poder hacer exactamente con los productos? Por ejemplo: registrar un producto con su fecha de caducidad, cambiar su cantidad o su fecha, marcarlo como consumido o retirarlo, y consultar qué hay y qué caduca pronto. -> The pantry is shared by the whole household; either person can add, edit or remove items, and both see the same pantry. Each pantry item has a name, a quantity with an optional unit and an optional expiry date. An item counts as expiring soon when its expiry date is within the next 3 days, including today. Items whose expiry date has already passed are shown as expired, and they stay in the pantry until someone removes them. The pantry list can be sorted by expiry date, with the soonest dates first and items without a date at the end. (round 1)
- ¿Para qué quieren llevar este control? ¿Cuál es el beneficio principal esperado (por ejemplo, evitar tirar comida caducada, saber qué hay antes de comprar, aprovechar lo que caduca antes)? -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Cómo sabrán que la función les funciona? ¿Qué resultado concreto tendría que ver cada persona para darla por buena? -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? Por ejemplo: avisos cuando un producto está por caducar, relación con la lista de la compra o con el menú semanal, o uso de lo que hay en la despensa al planificar. -> Out of scope for this story: phone notifications or reminders about expiring food; removing pantry items automatically after cooking a recipe; subtracting the pantry from the shopping list. (round 1)

## Out of scope (chosen by the user)

- ¿Qué lugares de la casa debe cubrir el control de productos? (round 1)

## Minor open points (they do not block)

- ¿Se puede repetir un mismo producto (mismo nombre) en la despensa, o debe haber uno solo? ¿Se permite una cantidad de cero o con decimales?
- Cuando alguien quita un producto, ¿desaparece definitivamente o debe poder recuperarse? ¿Qué pasa con la despensa si cambia la composición del hogar?
- ¿Qué debe ver la persona si intenta guardar un producto sin nombre o con una cantidad o fecha no válida?
- ¿Qué debe pasar si se añade un producto con una fecha de caducidad ya pasada, o si la cantidad llega a cero: se queda en la lista o se quita?

## Pending proposals and open questions

None.
