# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quiénes son los usuarios que podrán marcar recetas como favoritas y qué roles hay (por ejemplo, visitante sin cuenta, usuario registrado, autor de la receta)? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. Either person can mark and unmark a recipe from the recipe page, with one tap. (round 1)
- ¿Qué debe poder hacer exactamente cada rol con los favoritos: marcar y desmarcar una receta, ver su lista de favoritas, y marcar recetas propias o ajenas? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué beneficio busca el usuario al marcar una receta como favorita (por ejemplo, encontrarla rápido después)? -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites. (round 1)
- ¿Cómo sabrá el usuario que funciona y qué resultado damos por correcto (por ejemplo, la receta aparece marcada y figura en su lista de favoritas)? -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia (por ejemplo, solo marcar y desmarcar, o también ordenar, filtrar, compartir o ver cuántos usuarios la marcaron)? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list. Favourites belong to the household: if one person marks a recipe, both see it as favourite. If a recipe is deleted, it disappears from the favourites too. (round 1)
- ¿Hay un máximo de recetas favoritas por hogar? Y una misma receta, ¿puede estar como favorita solo una vez para el hogar? -> Los favoritos pertenecen al hogar: si una persona marca una receta, ambas la ven como favorita. No hay límite en el número de favoritos. (round 2)

## Out of scope (chosen by the user)

- ¿Qué debe ver la persona si no se puede marcar o desmarcar una receta (por ejemplo, por fallo de conexión)? ¿Y si la otra persona la ha cambiado a la vez o ambas hacen la misma acción al mismo tiempo, cuál es el resultado correcto? (round 2)
- ¿Qué debe mostrar el filtro de favoritas cuando el hogar todavía no tiene ninguna receta favorita? (round 2)

## Pending proposals and open questions

None.
