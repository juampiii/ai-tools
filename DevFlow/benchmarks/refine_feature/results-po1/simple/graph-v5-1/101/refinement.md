# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Quién puede marcar y desmarcar una receta como favorita: tanto la persona propietaria como su pareja, con los mismos permisos? -> Ambas personas del hogar, la propietaria y su pareja, pueden marcar y desmarcar recetas como favoritas. (round 1)
- ¿Las favoritas son una lista común del hogar, que ven y modifican las dos personas, o cada persona tiene las suyas? -> Las favoritas son una lista común del hogar: si una persona marca una receta como favorita, la otra también la ve como favorita. (round 2)
- ¿Qué quieren conseguir con las favoritas? Por ejemplo, encontrar rápido las recetas que más cocinan o elegirlas con más facilidad al planificar el menú. -> Quieren encontrar las recetas que más cocinan sin tener que recorrer todo el recetario. (round 3)
- ¿Qué incluye esta historia? ¿Solo marcar y desmarcar una receta, o también ver las favoritas por separado o usarlas al planificar el menú? ¿Qué queda fuera? -> Incluye marcar y desmarcar una receta con un toque desde su página, filtrar la lista para ver solo las favoritas, y que las favoritas sean compartidas por el hogar, sin límite de cantidad. Queda fuera que las favoritas cambien el menú semanal o la lista de la compra. Si una receta se elimina, también desaparece de las favoritas. (round 3)
- ¿Cómo sabrán que funciona bien? ¿Qué tienen que poder ver o hacer para darlo por bueno? -> Lo darán por bueno si pueden encontrar las recetas que más cocinan sin recorrer todo el recetario. Para comprobarlo, deben poder marcar y desmarcar una receta con un toque, filtrar la lista para ver solo las favoritas, y ver las mismas favoritas las dos personas del hogar. (round 3)
- Si no se puede marcar o desmarcar una receta como favorita (por un fallo o porque la receta ya fue eliminada), ¿qué debe ver la persona usuaria? -> Si la receta ya fue eliminada, desaparece también de favoritos. Qué debe ver la persona si falla el marcado o desmarcado: fuera de alcance por ahora. (round 4)

## Out of scope (chosen by the user)

- Si el hogar deja de compartirse (por ejemplo, la pareja sale del hogar), ¿qué pasa con las recetas favoritas y con el acceso de esa persona a ellas? (round 4)
- Si las dos personas marcan y desmarcan la misma receta casi a la vez, ¿qué estado debe quedar como válido? (round 4)
- Al filtrar para ver solo las favoritas cuando no hay ninguna, ¿qué debe mostrarse? (round 4)

## Pending proposals and open questions

None.
