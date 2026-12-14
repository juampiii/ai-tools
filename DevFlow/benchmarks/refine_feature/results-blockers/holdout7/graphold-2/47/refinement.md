# Refinement of #47: Adjust a recipe to a different number of people

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede ajustar una receta a otro número de personas: las dos personas del hogar (la dueña o dueño y su pareja), o solo quien creó la receta? -> Las dos personas del hogar pueden ajustar cualquier receta del hogar. (round 1)
- ¿Qué debe poder hacer exactamente la persona al ajustar? Por ejemplo: indicar para cuántas personas quiere cocinar y ver las cantidades de los ingredientes recalculadas, o además guardar ese cambio en la receta. -> The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). (round 1)
- ¿Para cuántas personas está escrita una receta por defecto? ¿Cada receta indica el número de personas para el que fue pensada, y a partir de ahí se calcula el ajuste? -> If a recipe does not say how many people it serves, it cannot be adjusted, and the user sees a message asking them to add that number to the recipe first. Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). (round 1)
- ¿Qué beneficio buscan con esto? Por ejemplo: cocinar para invitados, cocinar para una sola persona o aprovechar mejor la compra. -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. (round 1)
- ¿Cómo sabrán que funciona bien? ¿Qué resultado concreto tiene que ver la persona al terminar de ajustar la receta? -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). (round 1)
- ¿Qué números de personas se permiten al ajustar una receta: cuál es el mínimo y el máximo, y solo números enteros o también medias raciones? -> El número de personas debe ser un número entero de 1 a 12; cualquier otro valor muestra un mensaje de error y las cantidades no cambian. (round 2)
- ¿Cómo deben redondearse las cantidades resultantes? Por ejemplo, ¿se muestra 1/2 huevo o 0,33 cucharadas tal cual, o se redondea a valores prácticos para cocinar? -> Las cantidades se muestran con un máximo de un decimal, y los ingredientes que se cuentan en piezas, como los huevos, se redondean hacia arriba a la siguiente pieza entera. (round 2)
- ¿Qué pasa con los ingredientes sin cantidad, como «sal al gusto», al ajustar la receta? -> Los ingredientes sin cantidad se muestran igual que en la receta original, sin ningún cambio. (round 2)
- ¿Qué pasa con las unidades cuando el resultado es una cantidad muy pequeña o muy grande (por ejemplo, 2 cucharadas que pasan a casi nada)? ¿Se mantiene la unidad original o se convierte a otra? -> Las unidades nunca se convierten: 1500 g se queda como 1500 g y no se muestra como 1,5 kg. (round 2)
- ¿Cuánto tiempo se mantiene el ajuste? Por ejemplo, ¿se pierde al salir de la receta y vuelve al número original al abrirla de nuevo, o se recuerda mientras se cocina? -> Las cantidades ajustadas solo se muestran mientras se ve la receta; la receta guardada y su número original de personas nunca cambian. (round 2)
- ¿Qué mensaje debe ver la persona si introduce un número de personas no válido (cero, negativo, vacío o demasiado grande)? -> El número de personas debe ser un número entero de 1 a 12; cualquier otro valor muestra un mensaje de error y las cantidades no cambian. (round 2)

## Out of scope (chosen by the user)

- ¿El alcance incluye solo ver la receta ajustada, o también que ese número de personas se use en el menú semanal y en la lista de la compra? (round 1)
- ¿Cómo indica la persona el nuevo número de personas (por ejemplo, escribiendo un número o con botones de más y menos) y qué ve exactamente al terminar, teniendo en cuenta que usan la app en el móvil mientras cocinan? (round 2)
- Si al ajustar una cantidad el resultado es tan pequeño que con un decimal se mostraría como 0 (por ejemplo, 0,02 cucharadas), ¿qué debe ver la persona: 0, la cantidad mínima 0,1, o el ingrediente con su cantidad original sin cambios? (round 3)
- ¿Cómo se decide qué ingredientes se cuentan en piezas (huevos, dientes de ajo) para redondearlos hacia arriba a la siguiente pieza entera? Por ejemplo, ¿según la unidad indicada en la receta, o según una lista de ingredientes definida por vosotros? (round 3)

## Pending proposals and open questions

None.
