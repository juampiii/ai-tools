# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quiénes son los usuarios que van a usar esta funcionalidad y qué rol tiene cada uno? Por ejemplo, quién crea el menú semanal, quién genera la lista y quién compra. -> La lista de la compra es compartida por toda la unidad familiar; cualquiera de las dos personas puede generarla y ambas ven la misma. (round 1)
- ¿Qué puede hacer exactamente cada rol con la lista de la compra? Por ejemplo, generarla, consultarla, modificarla o compartirla con otras personas. -> La lista de la compra es compartida por toda la unidad familiar; cualquiera de las dos personas puede generarla y ambas ven la misma. Añadir artículos a mano, marcarlos como comprados y vaciar la lista corresponden a la historia hermana #40. (round 1)
- ¿Qué beneficio concreto busca el usuario al generar la lista desde el menú? Por ejemplo, ahorrar tiempo, no olvidar ingredientes o evitar compras de más. -> El éxito es: las dos personas ya no calculan a mano qué comprar. (round 1)
- ¿Cómo sabrá el usuario que la funcionalidad cumple su objetivo? ¿Qué resultado concreto debe ver en la lista para darla por buena? -> El éxito es: las dos personas ya no calculan a mano qué comprar. (round 1)
- ¿Qué entra en el alcance de esta historia y qué queda fuera? Por ejemplo, si la lista incluye cantidades, si se descuentan los productos que ya hay en casa, o si se puede generar a partir de más de una semana. -> Los ingredientes iguales de recetas distintas se suman en una sola línea cuando la unidad es la misma; las unidades distintas se mantienen en líneas separadas, sin convertir nada. Un ingrediente sin cantidad ("sal al gusto") aparece una sola vez, sin número. La lista cubre todas las recetas de toda la semana planificada. Lo que la casa ya tiene en stock NO se descuenta en esta historia (fuera de alcance). Añadir artículos a mano, marcarlos como comprados y vaciar la lista corresponden a la historia hermana #40. (round 1)
- Paso a paso, ¿cómo genera la lista cada persona (por ejemplo, con un botón desde el menú semanal) y qué ve al terminar? ¿Puede consultarla en cualquier momento después? -> Cualquiera de las dos personas puede generar la lista desde el menú semanal, y ambas ven la misma lista compartida. (round 2)
- Si el menú semanal cambia después de generar la lista, ¿la lista se actualiza sola, se regenera solo a petición o queda como estaba? Y si se genera otra vez, ¿qué pasa con la lista anterior? -> Si el menú cambia después de generar la lista, la persona la regenera a petición; los artículos ya marcados como comprados se conservan. (round 2)
- Al regenerar la lista, ¿qué ocurre con los artículos añadidos a mano o ya marcados como comprados? ¿Se conservan, se sustituyen o se mezclan con los nuevos? -> Al regenerar la lista, los artículos ya marcados como comprados se conservan. Añadir artículos a mano, marcarlos como comprados y vaciar la lista corresponden a la historia hermana #40. (round 2)
- ¿Qué debe ver la persona si intenta generar la lista y no hay menú planificado para la semana, o si la generación falla? -> Si el menú está vacío, la persona ve un mensaje que indica que no hay nada que generar. (round 2)
- Si las dos personas generan la lista a la vez, ¿qué debe ocurrir? -> Solo existe una lista compartida, así que ambas personas ven la misma lista resultante. (round 2)
- ¿Qué semana se toma al generar la lista: la semana actual, la siguiente o la que elija la persona? -> La lista cubre todas las recetas de toda la semana planificada. (round 3)

## Out of scope (chosen by the user)

- ¿El menú semanal ya existe como funcionalidad, o también hay que definir cómo se crea y qué contiene cada comida (platos, ingredientes, raciones)? (round 1)
- Si una receta se repite varias veces en la semana, ¿se multiplican las cantidades de sus ingredientes? (round 2)
- Si una receta no tiene ingredientes, ¿qué debe ocurrir al generar la lista? (round 3)
- Si el mismo ingrediente aparece con distinto nombre o escritura (por ejemplo 'tomate' y 'tomates'), ¿se considera el mismo ingrediente y se suman sus cantidades? (round 3)
- Si la generación de la lista falla por un problema inesperado (no por menú vacío), ¿qué debe ver la persona y qué debe pasar con la lista que ya tenía? (round 4)

## Pending proposals and open questions

1. [blocking] Al regenerar la lista, si un artículo ya marcado como comprado deja de estar en el menú o su cantidad cambia, ¿qué debe ocurrir: se mantiene tal cual, se ajusta la cantidad pendiente o se vuelve a añadir solo lo que falte?
