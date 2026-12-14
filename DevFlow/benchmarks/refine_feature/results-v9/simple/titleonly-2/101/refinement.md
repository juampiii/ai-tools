# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita? ¿Cualquier usuario registrado, o también visitantes sin cuenta? ¿Existen otros roles, como autor de la receta o administrador, con permisos distintos? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. Either person can mark and unmark a recipe from the recipe page, with one tap. (round 1)
- ¿Qué puede hacer exactamente el usuario con sus favoritas? ¿Solo marcar y desmarcar, o también ver una lista de sus recetas favoritas y filtrarla? -> Either person can mark and unmark a recipe from the recipe page, with one tap. The recipe list can be filtered to show only favourites. (round 1)
- ¿Qué beneficio busca el usuario al marcar una receta como favorita? Por ejemplo, encontrarla rápido más tarde, o guardarla para cocinarla después. -> Success is: they find the recipes they cook most without scrolling the whole book. The recipe list can be filtered to show only favourites. (round 1)
- ¿Cómo sabrá el usuario que funciona? ¿Qué debe ver o poder hacer para considerar la historia correcta? -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Qué entra y qué queda fuera de esta historia? Por ejemplo, ¿se incluyen la lista de favoritas, el contador de favoritos por receta, o compartir favoritas con otros usuarios? -> The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list. (round 1)
- ¿La marca de favorita es personal de cada usuario, o es visible para otros? ¿Hay un límite de recetas favoritas por usuario? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. There is no limit to the number of favourites. (round 1)
- ¿Qué ocurre con las favoritas si la receta se elimina, se despublica o pasa a ser privada? ¿Y si el usuario pierde su cuenta o su acceso? -> If a recipe is deleted, it disappears from the favourites too. (round 1)
- Si una persona del hogar desmarca una receta, ¿deja de ser favorita para las dos personas? -> Si cualquiera de las dos personas desmarca una receta, deja de ser favorita para todo el hogar. (round 2)

## Out of scope (chosen by the user)

- ¿Qué debe pasar si el usuario intenta marcar como favorita una receta que ya lo es, o si la acción falla? ¿Qué mensaje o comportamiento espera ver? (round 1)
- Si una persona deja el hogar o pierde el acceso, ¿qué pasa con las favoritas del hogar? ¿Se conservan para la otra persona? (round 2)
- Si una receta favorita se edita (por ejemplo, cambia de nombre), ¿sigue siendo favorita? (round 2)
- Si las dos personas marcan o desmarcan la misma receta casi a la vez, ¿qué resultado debe quedar y qué debe ver cada una? (round 2)
- Si alguien filtra por favoritas y todavía no hay ninguna, ¿qué debe ver? (round 2)

## Pending proposals and open questions

None.
