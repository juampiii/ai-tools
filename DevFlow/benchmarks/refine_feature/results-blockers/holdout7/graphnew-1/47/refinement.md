# Refinement of #47: Adjust a recipe to a different number of people

**Status:** Ready for technical planning
**Round:** 1

## Confirmed decisions

- ¿Quién puede ajustar una receta a otro número de personas: los dos miembros del hogar (el dueño y su pareja) o solo quien creó la receta? -> Cualquiera de los dos miembros del hogar puede ajustar cualquier receta del hogar. (round 1)
- ¿Qué debe poder hacer exactamente el usuario? Por ejemplo, indicar para cuántas personas quiere cocinar y ver las cantidades de los ingredientes recalculadas. -> Either person in the household can adjust any recipe in the shared recipe book to a different number of people. Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). The number of people must be a whole number from 1 to 12; any other value shows an error message and the quantities are not changed. (round 1)
- ¿Cada receta tiene definido para cuántas personas está escrita, de modo que sirva de punto de partida para el ajuste? Si no lo tiene, ¿cómo se debe saber ese dato? -> If a recipe does not say how many people it serves, it cannot be adjusted, and the user sees a message asking them to add that number to the recipe first. (round 1)
- ¿El ajuste es solo una vista temporal mientras se cocina, o debe quedar guardado en la receta y cambiar sus cantidades originales? -> The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. (round 1)
- ¿Qué beneficio busca el usuario con esto? Por ejemplo, cocinar con las cantidades correctas cuando hay invitados o cuando cocinan para una sola persona. -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. (round 1)
- ¿Cómo sabrán el dueño y su pareja que la función funciona bien? Por ejemplo, ¿qué resultado esperan ver al pasar una receta de 2 a 4 personas? -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity). (round 1)
- ¿El alcance de esta historia incluye solo la receta, o también que el ajuste se refleje en el menú semanal y en la lista de la compra? -> Solo se ajusta la receta. El menú semanal y la lista de la compra quedan fuera de esta historia. (round 1)

## Out of scope (chosen by the user)

None.

## Minor open points (they do not block)

- Cuando el cálculo da cantidades poco prácticas (por ejemplo 1,5 huevos o 0,25 de una cebolla), ¿se muestran tal cual, redondeadas o de otra forma? ¿Y los ingredientes sin cantidad, como "sal al gusto", se muestran sin cambios?

## Pending proposals and open questions

None.
