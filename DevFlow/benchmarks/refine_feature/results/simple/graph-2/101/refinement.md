# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede marcar y desmarcar una receta como favorita: solo la persona titular, o también su pareja? -> Tanto la persona titular como su pareja pueden marcar y desmarcar recetas como favoritas. (round 1)
- ¿Las favoritas son comunes a todo el hogar (las dos personas ven las mismas) o cada persona tiene las suyas? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. (round 1)
- ¿Qué beneficio buscan al marcar una receta como favorita? Por ejemplo, encontrarla más rápido, elegirla antes al planificar el menú u otro. -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites. (round 1)
- ¿Cómo sabrán las personas usuarias que funciona? ¿Qué deben ver o poder hacer tras marcar una receta como favorita? -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué incluye esta historia? ¿Solo marcar y desmarcar, o también ver la lista de favoritas, filtrar por ellas o usarlas al planificar el menú? ¿Qué queda fuera? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Hay un número máximo de recetas favoritas del hogar, o pueden marcar tantas como quieran? Y si una receta ya es favorita, ¿marcarla de nuevo no cambia nada? -> There is no limit to the number of favourites. (round 2)
- ¿Qué ocurre con una receta favorita si se edita (por ejemplo, cambia de nombre) o si se elimina? ¿Conserva la marca al editarla y deja de ser favorita al eliminarla? -> If a recipe is deleted, it is also removed from the favourites. (round 2)

## Out of scope (chosen by the user)

- Si la pareja deja de compartir el hogar o una de las personas sale, ¿qué pasa con las recetas favoritas del hogar? Y si una persona elimina una receta que su pareja había marcado como favorita, ¿se permite sin más o debe avisarse a la pareja? (round 2)
- Si no se puede marcar o desmarcar una receta (por ejemplo, por fallo de conexión o porque la receta ya no existe), ¿qué debe ver la persona usuaria? Y si al filtrar por favoritas no hay ninguna, ¿qué se muestra? (round 2)
- Si las dos personas marcan o desmarcan la misma receta casi a la vez, ¿cuál es el resultado esperado? Y si una persona tiene la lista filtrada por favoritas y su pareja desmarca una receta, ¿debe desaparecer de su lista de inmediato o al volver a cargarla? (round 2)
- Si se edita una receta favorita (por ejemplo, cambia de nombre o de ingredientes), ¿conserva la marca de favorita? (round 3)

## Pending proposals and open questions

None.
