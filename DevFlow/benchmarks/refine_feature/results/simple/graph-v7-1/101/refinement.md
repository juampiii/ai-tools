# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita: solo la persona titular, o también su pareja? -> Tanto la persona titular como su pareja pueden marcar recetas como favoritas. (round 1)
- ¿Las favoritas son comunes a todo el hogar (las dos personas ven las mismas) o cada persona tiene sus propias favoritas? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. (round 1)
- ¿Qué debe poder hacer exactamente cada persona con una favorita: solo marcarla, o también desmarcarla y ver el conjunto de sus recetas favoritas? -> Cada persona puede marcar una receta como favorita, quitarle la marca y ver la lista de sus recetas favoritas. (round 1)
- ¿Qué beneficio concreto busca el hogar al marcar favoritas (por ejemplo, encontrar rápido las recetas que más le gustan, o elegirlas antes al planificar el menú)? -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Cómo sabrán las personas usuarias que la función está bien? ¿Qué deben poder ver o comprobar para darla por buena? -> Success is: they find the recipes they cook most without scrolling the whole book. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Solo marcar y ver las favoritas, o también usarlas al planificar el menú semanal? ¿Algo queda fuera? -> The recipe list can be filtered to show only favourites. Favourites do not change the weekly menu or the shopping list. (round 1)
- ¿Hay un número máximo de recetas favoritas por hogar? Y si las dos personas marcan la misma receta, ¿cuenta como una sola favorita? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. There is no limit to the number of favourites. (round 2)
- ¿Puede cualquiera de las dos personas quitar la marca de favorita que puso la otra? -> Cualquiera de las dos personas puede quitar la marca de una receta favorita, la haya puesto quien la haya puesto. (round 2)
- ¿Qué pasa con la marca de favorita cuando se modifica una receta, y cuando se elimina? ¿Debe dejar de aparecer en el filtro de favoritas? -> If a recipe is deleted, it disappears from the favourites too. The recipe list can be filtered to show only favourites. (round 2)

## Out of scope (chosen by the user)

- Si el hogar se deshace o la pareja deja de compartir el hogar, ¿qué ocurre con las recetas favoritas y con el acceso de cada persona a ellas? (round 2)
- ¿Qué debe ver la persona si no se puede marcar o quitar una favorita (por ejemplo, porque la receta ya no existe o falla el guardado)? ¿Y si filtra por favoritas y no tiene ninguna? (round 2)
- ¿Qué debe pasar si las dos personas marcan o desmarcan la misma receta a la vez, o si una la marca justo cuando la otra le quita la marca? (round 2)
- Cuando se modifica una receta favorita (por ejemplo, cambia su nombre o sus ingredientes), ¿debe conservar la marca de favorita y seguir apareciendo en el filtro de favoritas? (round 3)

## Pending proposals and open questions

None.
