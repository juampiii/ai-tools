# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita: tanto la persona titular como su pareja, con los mismos permisos? -> Tanto la persona titular como su pareja pueden marcar recetas como favoritas. (round 1)
- ¿Las favoritas son una única lista compartida por el hogar o cada persona tiene las suyas, que la otra no ve? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. (round 1)
- ¿Qué debe poder hacer exactamente cada persona con las favoritas? Por ejemplo, marcar y desmarcar una receta, ver solo sus favoritas, o ambas cosas. -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué beneficio buscan al marcar una receta como favorita? Por ejemplo, encontrarla más rápido, o elegirla con más facilidad al planificar el menú semanal. -> Success is: they find the recipes they cook most without scrolling the whole book. Favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Cómo sabrán el hogar y el equipo de producto que la función cumple su objetivo? ¿Qué resultado concreto se debe poder comprobar? -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Solo marcar recetas del recetario compartido, o también usar las favoritas al planificar el menú? ¿Qué queda fuera? -> In scope: either person can mark and unmark a recipe from the recipe page, with one tap, and the recipe list can be filtered to show only favourites. Out of scope: favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Hay un número máximo de recetas favoritas, o se puede marcar como favorita cualquier cantidad de recetas del recetario? -> There is no limit to the number of favourites. (round 2)
- ¿Qué pasa con la marca de favorita cuando se edita una receta? Y cuando se elimina una receta, ¿desaparece también de las favoritas? -> If a recipe is deleted, it disappears from the favourites too. (round 2)

## Out of scope (chosen by the user)

- Si la pareja deja el hogar o el hogar se deshace, ¿qué ocurre con las recetas favoritas? ¿Se conservan para la persona titular? (round 2)
- Si no se puede marcar o desmarcar una receta (por un fallo, o porque la otra persona la acaba de eliminar), ¿qué debe ver la persona usuaria? (round 2)
- Si las dos personas marcan o desmarcan la misma receta a la vez, ¿qué resultado debe verse? Y al filtrar por favoritas cuando no hay ninguna, ¿qué se debe mostrar? (round 2)
- ¿Qué pasa con la marca de favorita cuando alguien edita una receta (por ejemplo, cambia su nombre o sus ingredientes)? ¿Se conserva siempre como favorita? (round 3)

## Pending proposals and open questions

None.
