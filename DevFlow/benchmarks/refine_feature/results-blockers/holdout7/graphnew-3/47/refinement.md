# Refinement of #47: Adjust a recipe to a different number of people

**Status:** Ready for technical planning
**Round:** 1

## Confirmed decisions

- ¿Quién puede ajustar una receta a otro número de personas: tanto la persona propietaria como su pareja, con los mismos permisos? -> Either person in the household can adjust any recipe in the shared recipe book to a different number of people. (round 1)
- ¿Qué debe poder hacer exactamente la persona al ajustar una receta? -> Either person in the household can adjust any recipe in the shared recipe book to a different number of people. The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). An ingredient without a quantity, such as "sal al gusto", stays exactly as it is, without a number. Units are never converted: 1500 g stays as 1500 g and is not shown as 1.5 kg. Quantities are shown with at most one decimal, and ingredients counted in pieces, such as eggs, are rounded up to the next whole piece. The number of people must be a whole number from 1 to 12; any other value shows an error message and the quantities are not changed. (round 1)
- ¿Para cuántas personas está escrita originalmente cada receta? ¿Hay que indicarlo al guardar la receta, o el ajuste parte de otra referencia? -> If a recipe does not say how many people it serves, it cannot be adjusted, and the user sees a message asking them to add that number to the recipe first. (round 1)
- ¿Qué beneficio busca la persona con esto? Por ejemplo, cocinar cuando hay invitados o cuando come menos gente, sin hacer las cuentas a mano. -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. (round 1)
- ¿Cómo sabrán ustedes que la función está bien resuelta? ¿Qué resultado concreto debería ver la persona al ajustar una receta? -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. (round 1)
- ¿El ajuste es solo una vista temporal mientras se cocina, o cambia la receta guardada para todos? -> The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. (round 1)

## Out of scope (chosen by the user)

- ¿El número de personas ajustado debe afectar también al menú semanal y a la lista de la compra (#39), o queda fuera de alcance en este ítem? (round 1)

## Minor open points (they do not block)

- ¿Qué debe verse cuando una cantidad ajustada es muy pequeña y con un decimal quedaría en 0 (por ejemplo, 0,02 kg de una especia)? ¿Y cómo se reconoce que un ingrediente se cuenta en piezas (por ejemplo, "3 huevos" sin unidad) para redondearlo hacia arriba?

## Pending proposals and open questions

None.
