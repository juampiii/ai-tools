# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: tanto la persona propietaria como su pareja, con los mismos permisos? -> Tanto la persona propietaria como su pareja pueden generar la lista de la compra del hogar. (round 1)
- ¿Qué debe hacer exactamente la generación: de qué menú parte y qué incluye la lista? -> La lista se genera a partir del menú de la semana planificada e incluye todas sus recetas. Los ingredientes iguales se suman en una línea si la unidad coincide. Si las unidades son distintas, aparecen en líneas separadas sin convertir. Los ingredientes sin cantidad aparecen una vez, sin número. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. (round 1)
- ¿Cuál es el beneficio buscado para el hogar al generar la lista desde el menú? -> Que las dos personas dejen de calcular a mano qué hay que comprar. (round 1)
- ¿Cómo sabrán las personas usuarias que la función está bien resuelta? ¿Qué resultado tienen que ver para darla por buena? -> El resultado que lo confirma es que las dos personas ya no tienen que calcular a mano qué comprar. (round 1)
- ¿Queda fuera de esta historia todo lo que se hace con la lista después de generarla (añadir, quitar o marcar productos), por pertenecer a la gestión de la lista? -> Esta historia cubre solo la generación de la lista desde el menú. La gestión posterior de la lista queda fuera y pertenece a #40. (round 1)
- Si el menú se modifica o se vacía después de generar la lista, ¿la lista ya generada se mantiene tal cual hasta que alguien la regenere, o debe cambiar? Y al regenerar, ¿qué pasa con lo que las personas hayan añadido o marcado en la lista? -> La lista no cambia hasta que alguien la regenere a petición. Al regenerarla, se mantienen los artículos ya marcados como comprados. Lo que se haya añadido a mano pertenece a la historia #40 y no se trata aquí. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. (round 2)
- ¿Existe una única lista de la compra por hogar, compartida por las dos personas, de forma que ambas ven la misma lista? -> Existe una única lista de la compra para todo el hogar. Cualquiera de las dos personas puede generarla y ambas ven la misma. (round 2)

## Out of scope (chosen by the user)

- ¿Debe poder consultarse la lista generada desde el móvil, dentro del alcance de esta historia? (round 1)
- Si ya existe una lista generada y alguien vuelve a generarla, ¿qué debe pasar: se reemplaza la lista anterior, se añade a ella o se pide confirmación antes de continuar? (round 2)
- Si una misma receta aparece varias veces en el menú de la semana, ¿sus ingredientes se suman tantas veces como aparece la receta? (round 2)
- Si un mismo ingrediente se escribe con distinta mayúscula, plural o tilde (por ejemplo, "Tomate" y "tomates"), ¿se considera el mismo ingrediente y se suma en una sola línea? (round 2)

## Pending proposals and open questions

None.
