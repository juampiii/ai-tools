# Refinement of #47: Keep track of pantry items and their expiry dates

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede consultar y modificar el control de la despensa: tanto la persona propietaria como su pareja, con los mismos permisos? -> La persona propietaria y su pareja pueden consultar y modificar por igual los productos de la despensa del hogar. (round 1)
- ¿Qué quieren poder hacer con cada producto y qué datos quieren registrar de él (por ejemplo nombre, cantidad, fecha de caducidad, dónde está guardado)? -> Each pantry item has a name, a quantity with an optional unit and an optional expiry date. (round 1)
- ¿Qué beneficio buscan con este control: por ejemplo evitar tirar comida caducada, saber qué hay antes de comprar u otro? -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Cómo sabrán que la funcionalidad les sirve? ¿Qué resultado concreto tendrían que ver para darla por buena? -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Entra en esta historia que la app avise o destaque los productos próximos a caducar o ya caducados? Si es así, ¿con cuánta antelación? -> An item counts as expiring soon when its expiry date is within the next 3 days, including today. Items whose expiry date has already passed are shown as expired, and they stay in the pantry until someone removes them. Phone notifications or reminders about expiring food are out of scope for this story. (round 1)
- ¿Cómo quieren ver la lista de productos de la despensa: en qué orden (por ejemplo, primero los que antes caducan), si se agrupan (por ejemplo, por armario, nevera y congelador) y cómo se destacan los próximos a caducar y los caducados? -> La lista de la despensa se puede ordenar por fecha de caducidad, con las fechas más próximas primero y los productos sin fecha al final. Los productos sin fecha de caducidad (como la sal o el arroz) están permitidos y nunca aparecen como próximos a caducar. Un producto caduca pronto si su fecha está dentro de los próximos 3 días, incluido hoy; los que ya han pasado su fecha se muestran como caducados y siguen en la despensa hasta que alguien los quite. (round 2)
- ¿Qué pasos concretos siguen para añadir un producto, editar su cantidad o su fecha de caducidad, y quitarlo (por ejemplo, al consumirlo o al tirarlo)? -> Cualquiera de las dos personas del hogar puede añadir, editar o quitar productos, y ambas ven la misma despensa. Cada producto tiene nombre, cantidad con unidad opcional y fecha de caducidad opcional. No se puede guardar un producto sin nombre o con cantidad igual o menor que cero; el usuario ve un mensaje que explica el motivo. (round 2)

## Out of scope (chosen by the user)

- ¿Entra en esta historia la relación con el menú semanal y la lista de la compra (por ejemplo, que lo que ya hay en la despensa se tenga en cuenta al generar la lista), o queda fuera? (round 1)
- ¿Hace falta distinguir si un producto se quita porque se ha consumido o porque se ha tirado, para saber cuánta comida se tira? (round 2)

## Minor open points (they do not block)

- Si una de las dos personas deja el hogar o se separa de la pareja, ¿qué pasa con la despensa y con el acceso de cada una? ¿Y cuando se quita un producto, se pierde por completo o debe poder recuperarse?
- ¿Qué debe pasar si se añade un producto con el mismo nombre que otro que ya existe (se permite duplicado, se suman cantidades)? ¿Y se puede poner una fecha de caducidad ya pasada al añadir un producto?

## Pending proposals and open questions

None.
