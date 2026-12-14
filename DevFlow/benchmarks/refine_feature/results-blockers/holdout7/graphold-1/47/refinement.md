# Refinement of #47: Adjust a recipe to a different number of people

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién usará esta función: cualquiera de las dos personas del hogar (el titular y su pareja), y pueden ambas ajustar cualquier receta del recetario compartido? -> Either person in the household can adjust any recipe in the shared recipe book to a different number of people. (round 1)
- ¿Qué debe poder hacer exactamente la persona: indicar para cuántas personas quiere cocinar y ver las cantidades de los ingredientes recalculadas? -> Either person in the household can adjust any recipe in the shared recipe book to a different number of people. The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). (round 1)
- ¿Cuál es el beneficio principal que se busca: cocinar la cantidad correcta sin hacer cuentas a mano, evitar desperdicio de comida, u otro? -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. (round 1)
- ¿Cómo sabrán que funciona bien? Por ejemplo: al elegir un número de personas, cada ingrediente con cantidad muestra la cantidad proporcional correcta. -> Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. (round 1)
- ¿Qué entra y qué no entra en esta historia? Por ejemplo: ¿el ajuste afecta solo a la vista de la receta mientras se cocina, o también a la lista de la compra (#39) y al menú semanal? -> The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. Cooking times and the text of the preparation steps are NOT adjusted in this story (out of scope). Using the adjusted quantities in the weekly menu or the shopping list is out of scope for this story. (round 1)
- ¿Qué debe pasar con los ingredientes sin cantidad, como "sal al gusto"? -> Los ingredientes sin cantidad se muestran igual que en la receta original, sin cambios. (round 1)
- ¿El ajuste es solo temporal para consultar la receta, o se guarda en la receta o en el menú para la próxima vez? ¿Y la receta original se conserva siempre sin cambios? -> The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. (round 1)
- ¿Cómo se deben mostrar las cantidades resultantes que no son redondas (por ejemplo 1,5 huevos o 0,33 de una unidad)? ¿Hay un mínimo o máximo de personas permitido? -> Quantities are shown with at most one decimal, and ingredients counted in pieces, such as eggs, are rounded up to the next whole piece. The number of people must be a whole number from 1 to 12; any other value shows an error message and the quantities are not changed. (round 1)
- ¿Qué debe pasar con una receta que no tiene indicado para cuántas personas está pensada? ¿Se puede ajustar igualmente y, en ese caso, con qué número de partida? -> Si una receta no indica para cuántas personas está pensada, no se puede ajustar; se muestra un mensaje que pide añadir primero ese número a la receta. (round 2)

## Out of scope (chosen by the user)

- Si al ajustar el número de personas una cantidad queda tan pequeña que con un decimal se mostraría como 0 (por ejemplo 0,04 de una cucharada), ¿qué debe ver la persona: 0, la cantidad con más decimales o un valor mínimo (por ejemplo «menos de 0,1»)? (round 3)
- Como la unidad es opcional, ¿cómo se decide qué ingredientes cuentan como «piezas» (huevos, etc.) y se redondean hacia arriba a la siguiente pieza entera? Por ejemplo: ¿los ingredientes con cantidad y sin unidad cuentan como piezas, o hay que indicarlo de otra forma? (round 3)

## Pending proposals and open questions

None.
