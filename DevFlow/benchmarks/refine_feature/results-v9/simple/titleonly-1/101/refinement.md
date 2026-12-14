# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quiénes son los usuarios que podrán marcar recetas como favoritas y qué rol tiene cada uno (por ejemplo, usuario registrado, visitante, administrador)? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. Either person can mark and unmark a recipe from the recipe page, with one tap. (round 1)
- ¿Qué podrá hacer exactamente cada usuario con sus favoritas: solo marcar una receta, o también quitarla de favoritas, ver la lista de favoritas y consultarla más tarde? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué beneficio busca el usuario al marcar una receta como favorita (por ejemplo, encontrarla rápido después, guardar las que más le gustan, preparar un menú)? -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Cómo sabrá el usuario que la acción funcionó y qué resultado se considera aceptable (por ejemplo, ver la receta señalada como favorita y encontrarla en una lista de favoritas)? -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué incluye y qué no incluye esta historia? Por ejemplo, ¿entra la lista de favoritas, ordenar o compartir favoritas, o avisos sobre ellas, o solo marcar y desmarcar? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Hay un número máximo de recetas favoritas en el hogar? ¿Una misma receta puede estar marcada como favorita solo una vez en el hogar? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. There is no limit to the number of favourites. (round 2)
- ¿Qué ocurre con una receta favorita si la receta se edita, se archiva o se elimina? ¿Sigue siendo favorita tras editarla y desaparece de las favoritas si se elimina o se archiva? -> If a recipe is deleted, it disappears from the favourites too. (round 2)

## Out of scope (chosen by the user)

- Si una de las dos personas deja el hogar o pierde el acceso, ¿las favoritas del hogar se conservan para la otra persona? (round 2)
- Si marcar o desmarcar una receta falla (por ejemplo, por falta de conexión), ¿qué debe ver el usuario? ¿Y si la otra persona cambió el estado de la misma receta al mismo tiempo, o si las dos la marcan o desmarcan a la vez? (round 2)
- Al filtrar la lista de recetas por favoritas cuando todavía no hay ninguna, ¿qué debe ver el usuario? (round 2)
- Si una receta favorita se edita, ¿sigue siendo favorita? Y si se archiva, ¿sigue siendo favorita y aparece en el filtro de favoritas, o deja de aparecer? (round 3)

## Pending proposals and open questions

None.
