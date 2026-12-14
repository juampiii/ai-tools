# Refinement of #47: Keep track of pantry items and their expiry dates

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede ver y modificar los productos de la despensa: solo quien lo registra, o los dos miembros del hogar (la persona propietaria y su pareja)? -> La persona propietaria y su pareja ven y modifican la misma despensa del hogar, con los mismos permisos. (round 1)
- ¿Qué quieren poder hacer exactamente con los productos de la despensa? Por ejemplo, añadir un producto, indicar su fecha de caducidad, indicar dónde está guardado, corregirlo o quitarlo. -> The pantry is shared by the whole household; either person can add, edit or remove items, and both see the same pantry. Each pantry item has a name, a quantity with an optional unit and an optional expiry date. (round 1)
- ¿Qué beneficio buscan con este seguimiento? Por ejemplo, evitar tirar comida caducada, saber qué hay en casa antes de comprar o aprovechar antes lo que caduca antes. -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Cómo sabrán que la funcionalidad cumple su objetivo? ¿Qué tendrían que poder comprobar para darla por buena? -> Success is: the household throws away less food because they forgot it was there. (round 1)
- ¿Qué entra en esta primera entrega y qué se deja fuera? Por ejemplo, avisos de productos próximos a caducar, relación con la lista de la compra o con el menú semanal (#39, #40), o solo el registro y la consulta de productos. -> Phone notifications or reminders about expiring food are out of scope for this story. Removing pantry items automatically after cooking a recipe, and subtracting the pantry from the shopping list, are out of scope. (round 1)
- Como no habrá avisos, ¿cómo debe mostrarse la despensa para que se vea lo que caduca pronto? Por ejemplo, ¿ordenada por fecha de caducidad, con los productos próximos a caducar o ya caducados destacados, o de otra forma? -> Un producto caduca pronto cuando su fecha de caducidad está dentro de los próximos 3 días, incluido hoy. Los productos con fecha ya pasada se muestran como caducados. La lista de la despensa se puede ordenar por fecha de caducidad, con las fechas más próximas primero y los productos sin fecha al final. (round 2)
- ¿Qué reglas siguen los productos? ¿Se puede repetir un mismo producto, o se agrupa? Si hay dos paquetes del mismo producto con fechas de caducidad distintas (por ejemplo, dos leches), ¿se ven por separado? ¿La cantidad puede ser cero o decimal? ¿Se permite registrar un producto con una fecha de caducidad ya pasada? -> Si el mismo producto se compra dos veces con fechas de caducidad distintas, se guarda como dos productos separados, uno por fecha. No se permite guardar un producto sin nombre ni con cantidad cero o menor; el usuario ve un mensaje que explica el motivo. Se puede introducir una fecha de caducidad pasada y el producto se muestra como caducado de inmediato. (round 2)
- ¿Qué ocurre con un producto cuando llega su fecha de caducidad? ¿Sigue apareciendo, se marca como caducado o hay que quitarlo a mano? Cuando se acaba, ¿se quita o puede quedar con cantidad cero? ¿Se puede consumir solo parte de la cantidad? -> Los productos cuya fecha de caducidad ya pasó se muestran como caducados y siguen en la despensa hasta que alguien los quite. No se permite guardar un producto sin nombre ni con cantidad cero o menor; el usuario ve un mensaje que explica el motivo. (round 2)
- ¿Qué debe ver la persona usuaria si intenta guardar un producto sin nombre o sin cantidad, o con datos no válidos? ¿Y si los dos modifican el mismo producto a la vez, o si uno lo quita mientras el otro lo edita? -> El nombre y la cantidad son obligatorios; la unidad y la fecha de caducidad son opcionales. (round 2)
- Cuando se consume solo una parte de un producto o se acaba del todo, ¿qué debe hacer el hogar: editar la cantidad hasta que se acabe y quitar el producto entonces? -> Para consumir una parte se edita la cantidad, que debe seguir siendo mayor que cero. Cuando el producto se acaba, se quita de la despensa. (round 3)
- ¿En qué orden se muestra la lista de la despensa cuando nadie ha elegido ordenarla? -> La lista de la despensa se puede ordenar por fecha de caducidad, con las fechas más próximas primero y los productos sin fecha al final. (round 3)

## Out of scope (chosen by the user)

- ¿Quieren indicar dónde está guardado cada producto (armario, nevera o congelador) y poder ver la despensa por ese lugar? Si es así, ¿es obligatorio o opcional? (round 2)
- Si la pareja deja el hogar o se deshace el hogar compartido, ¿qué pasa con la despensa y sus productos? ¿Se conservan y quién conserva el acceso? (round 2)
- ¿Se puede indicar una cantidad decimal (por ejemplo 0,5 kg) o solo cantidades enteras? (round 3)
- Si se registran dos productos con el mismo nombre y la misma fecha de caducidad (o ambos sin fecha), ¿se guardan como productos separados o se agrupan sumando la cantidad? (round 3)
- Si los dos miembros modifican el mismo producto a la vez, o uno lo quita mientras el otro lo edita, ¿qué debe ver y qué debe ocurrir con cada cambio? (round 3)
- ¿Se necesita buscar o filtrar la despensa por nombre cuando haya muchos productos, o basta con ver la lista completa? (round 3)

## Pending proposals and open questions

None.
