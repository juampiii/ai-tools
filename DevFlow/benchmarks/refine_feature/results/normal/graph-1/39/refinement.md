# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- Algunos ingredientes no tienen cantidad ni unidad (por ejemplo, "sal al gusto"). ¿Deben aparecer en la lista igualmente y cómo? ¿Qué pasa si el mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra? -> Incluir el ingrediente en la lista tal cual, sin cantidad, en lugar de omitirlo. Es solo una propuesta que hay que confirmar. (round 1)
- ¿Confirmáis que los ingredientes sin cantidad ni unidad (como "sal al gusto") deben aparecer en la lista tal cual, sin cantidad, en lugar de omitirse? -> Incluir el ingrediente en la lista tal cual, sin cantidad, en lugar de omitirlo. (round 2)
- Si ya existe una lista de la compra con productos, al generar la lista desde el menú, ¿se añaden los ingredientes a la existente, se reemplaza o se crea una lista nueva? ¿Y dónde termina esta historia respecto a #40 (gestionar la lista)? -> Que esta historia solo cubra obtener la lista a partir del menú, y que editar, marcar y gestionar la lista quede en #40. Es solo una propuesta: no hay ninguna decisión confirmada sobre cómo se trata una lista existente. (round 3)
- Cuando el mismo ingrediente aparece en varias recetas del menú, ¿se muestra una sola línea con las cantidades sumadas o una línea por receta? ¿Qué se hace si las unidades difieren (por ejemplo, gramos y cucharadas) o si aparece con cantidad en una receta y sin cantidad en otra? -> Si el mismo ingrediente aparece en varias recetas con la misma unidad, se muestra en una sola línea con las cantidades sumadas. Si las unidades son distintas, se muestran en líneas separadas, sin convertir. Un ingrediente sin cantidad (por ejemplo, "sal al gusto") aparece una sola vez, sin número. (round 3)
- ¿Qué debe ocurrir si el menú semanal está vacío o tiene comidas sin receta? Y si el menú cambia después de generar la lista, ¿se puede volver a generar y qué pasa con lo que ya se haya marcado? -> Si el menú semanal está vacío, el usuario ve un mensaje indicando que no hay nada que generar. Si el menú cambia después de generar la lista, el usuario puede volver a generarla cuando lo pida, y los productos ya marcados como comprados se mantienen. Lo que pasa con las comidas sin receta queda fuera de alcance por ahora. (round 3)

## Out of scope (chosen by the user)

- ¿La lista debe excluir o descontar lo que el hogar ya tiene en casa, o incluye todos los ingredientes del menú? (round 3)

## Pending proposals and open questions

1. [blocking] Si ya existe una lista de la compra con productos, al generar la lista desde el menú, ¿se añaden los ingredientes a la existente, se reemplaza la lista o se crea una nueva?
2. [blocking] Al regenerar la lista tras cambiar el menú, ¿qué pasa con los productos ya marcados como comprados cuyo ingrediente ya no está en el menú o cuya cantidad cambia, y con los productos no marcados que ya no corresponden al menú?
3. [blocking] Si un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra, ¿debe salir una sola línea con la cantidad, o una línea con cantidad y otra sin cantidad?
4. [blocking] ¿Cuándo se considera que dos ingredientes son «el mismo» para sumarlos? Por ejemplo, ¿«Tomate» y «tomate», o «tomate» y «tomates»?
