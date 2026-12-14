# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita: tanto la persona propietaria como su pareja, con los mismos permisos? -> Tanto la persona propietaria como su pareja pueden marcar recetas como favoritas. (round 1)
- ¿Las favoritas son comunes a todo el hogar (lo que marca una lo ve la otra) o cada persona tiene sus propias favoritas? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. (round 1)
- Además de marcar una receta como favorita, ¿qué más debe poder hacer cada persona: quitarle la marca, ver solo sus recetas favoritas, filtrarlas o encontrarlas más rápido? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué beneficio concreto buscan al marcar favoritas? Por ejemplo, localizar rápido las recetas que más cocinan o elegirlas al planificar el menú. -> Success is: they find the recipes they cook most without scrolling the whole book. Favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Cómo sabrán las personas usuarias que la función funciona bien? ¿Qué deben poder ver o conseguir para darla por buena? -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Solo marcar y desmarcar recetas, o también usar las favoritas al planificar el menú semanal? ¿Qué recetas se pueden marcar: todas las del recetario compartido? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Hay un límite en el número de recetas favoritas que puede tener el hogar, o se pueden marcar todas las recetas del recetario sin restricción? -> There is no limit to the number of favourites. (round 2)
- ¿Qué ocurre con la marca de favorita cuando una receta se elimina del recetario compartido? ¿Y cuando se modifica: la receta sigue siendo favorita? -> If a recipe is deleted, it disappears from the favourites too. (round 2)
- Cuando una receta ya fue marcada por la pareja, ¿qué debe ver la otra persona al abrirla o al buscarla en el listado? -> La receta aparece como favorita para ambas personas, y cualquiera de las dos puede quitarle la marca. (round 2)

## Out of scope (chosen by the user)

- Si las dos personas marcan o desmarcan la misma receta casi a la vez, ¿cuál es el resultado esperado? (round 2)
- Si la pareja deja de compartir el hogar o se separan los recetarios, ¿qué pasa con las recetas favoritas? ¿Se conservan para ambas personas, solo para quien se queda con el recetario, o se pierden? (round 2)
- Si no se puede marcar o desmarcar una receta (por ejemplo, por un fallo o falta de conexión), ¿qué debe ver la persona usuaria? (round 2)
- ¿Qué debe ver la persona cuando filtra por favoritas y todavía no hay ninguna marcada? (round 2)
- Si una receta favorita se modifica (por ejemplo, cambia de nombre o de ingredientes), ¿sigue siendo favorita? Y si se vuelve a crear una receta que fue eliminada, ¿vuelve a ser favorita o empieza sin la marca? (round 3)

## Pending proposals and open questions

None.
