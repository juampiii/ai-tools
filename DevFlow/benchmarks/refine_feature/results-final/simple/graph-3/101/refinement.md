# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita: solo la persona titular, o también su pareja? -> Tanto la persona titular como su pareja pueden marcar recetas como favoritas. (round 1)
- ¿Los favoritos son compartidos por todo el hogar, de modo que ambos ven las mismas recetas favoritas, o cada persona tiene sus propios favoritos? -> Los favoritos son compartidos por el hogar: ambos ven las mismas recetas favoritas. (round 1)
- ¿Qué puede hacer exactamente la persona con una receta favorita? Por ejemplo: marcarla y desmarcarla, ver la lista de favoritas, filtrar el recetario por favoritas. -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué beneficio busca la persona usuaria al marcar favoritas? Por ejemplo: encontrar rápido las recetas que más usa, o elegirlas antes al planificar el menú semanal. -> Success is: they find the recipes they cook most without scrolling the whole book. Favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Cómo sabrán los usuarios que la función cumple su objetivo? Por ejemplo: ver la receta señalada como favorita y poder consultar solo las favoritas. -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Qué entra dentro del alcance de esta historia? ¿Solo marcar y desmarcar y consultar favoritas, o también usarlas en la planificación del menú? ¿Qué queda fuera? -> In scope: either person can mark and unmark a recipe from the recipe page, with one tap, and the recipe list can be filtered to show only favourites. Out of scope: favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Qué ocurre con el estado de favorita cuando se elimina una receta? Si luego se restaura o se vuelve a crear, ¿vuelve a ser favorita o hay que marcarla de nuevo? ¿Y si se modifica la receta, conserva su estado de favorita? -> If a recipe is deleted, it disappears from the favourites too. Restoring or recreating it, and whether a modification keeps its favourite status, were not clearly answered: the user marked the restore/recreate part as out of scope for now, and replied only "ok" to the modification part. (round 2)
- Si una persona desmarca una receta que marcó la otra, ¿se desmarca para ambas? -> Los favoritos son del hogar, así que si cualquiera de las dos personas desmarca una receta, deja de ser favorita para ambas. (round 2)
- ¿Hay un límite en el número de recetas que el hogar puede marcar como favoritas, o pueden ser todas las que quiera? -> No hay límite en el número de recetas favoritas. (round 5)

## Out of scope (chosen by the user)

- Si la pareja deja de formar parte del hogar o el hogar se disuelve, ¿qué pasa con las recetas favoritas y quién conserva el acceso a ellas? (round 2)
- ¿Qué debe ver la persona si no se puede marcar o desmarcar una receta, por ejemplo por un fallo de conexión o porque la receta ya no existe? (round 2)
- Si ambas personas marcan o desmarcan la misma receta a la vez, ¿qué resultado debe quedar? Y cuando se filtra por favoritas y no hay ninguna marcada, ¿qué debe ver la persona? (round 2)
- Cuando se modifica una receta que es favorita, ¿conserva su estado de favorita o hay que volver a marcarla? (round 3)

## Pending proposals and open questions

None.
