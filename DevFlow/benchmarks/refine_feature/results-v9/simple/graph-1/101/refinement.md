# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita: solo el titular, o también su pareja? ¿Cada persona tiene sus propios favoritos o la lista de favoritas es una sola para todo el hogar? -> Ambas personas del hogar pueden marcar y desmarcar recetas como favoritas, y la lista de favoritas es compartida por el hogar. (round 1)
- ¿Qué quiere poder hacer exactamente la persona con las recetas favoritas además de marcarlas (por ejemplo, desmarcarlas, ver solo las favoritas, encontrarlas más rápido al planificar el menú)? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué beneficio busca el hogar con marcar favoritas? -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Cómo sabrán los usuarios que la función cumple su objetivo? ¿Qué debería poder ver o hacer una persona después de marcar una receta como favorita? -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? Por ejemplo, ¿incluye usar las favoritas al planificar el menú semanal, o solo marcarlas y verlas en el recetario? -> Favourites do not change the weekly menu or the shopping list. The recipe list can be filtered to show only favourites. Either person can mark and unmark a recipe from the recipe page, with one tap. (round 1)
- ¿Hay un límite en la cantidad de recetas que el hogar puede marcar como favoritas, o puede ser favorita cualquier número de recetas? -> No hay límite: el hogar puede marcar como favoritas cualquier número de recetas. (round 2)
- ¿Qué pasa con la marca de favorita cuando una receta se edita, se renombra o se elimina del recetario? ¿Conserva la marca al editarla o renombrarla y la pierde al eliminarla? -> Si se elimina una receta, desaparece también de las favoritas. (round 2)
- Si una persona elimina una receta que la otra había marcado como favorita, ¿qué debe ocurrir? ¿Y qué pasa con la lista de favoritas si una de las dos personas sale del hogar o el hogar compartido se deshace? -> Las favoritas pertenecen al hogar: si una persona marca una receta, ambas la ven como favorita. Si se elimina una receta, desaparece también de las favoritas. (round 2)

## Out of scope (chosen by the user)

- ¿Qué debe ver la persona si no se puede marcar o desmarcar una receta como favorita, por ejemplo por un fallo o por falta de conexión? (round 2)
- Si las dos personas marcan y desmarcan la misma receta a la vez, ¿qué estado debe quedar como válido? (round 2)
- ¿Qué debe ver una persona que filtra por favoritas cuando todavía no hay ninguna receta marcada? (round 2)
- Cuando se edita o se renombra una receta favorita, ¿conserva la marca de favorita? (round 3)
- Si una de las dos personas sale del hogar o el hogar compartido se deshace, ¿qué ocurre con la lista de recetas favoritas y con el acceso de cada persona a ella? (round 3)

## Pending proposals and open questions

None.
