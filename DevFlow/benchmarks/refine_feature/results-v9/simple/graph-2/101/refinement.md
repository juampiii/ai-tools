# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Quién puede marcar y desmarcar una receta como favorita: tanto la persona titular como su pareja, o solo una de ellas? -> Tanto la persona titular como su pareja pueden marcar y desmarcar recetas como favoritas. (round 1)
- ¿Las favoritas son compartidas por todo el hogar (lo que una persona marca lo ve la otra) o cada persona tiene sus propias favoritas? -> Favourites belong to the household: if one person marks a recipe, both see it as favourite. (round 1)
- ¿Qué beneficio concreto buscan al marcar una receta como favorita? Por ejemplo, encontrarla más rápido, o tenerla a mano al planificar el menú semanal. -> Prevalece la decisión 3: la lista de recetas se puede filtrar para mostrar solo las favoritas, y el éxito es que encuentren las recetas que más cocinan sin recorrer todo el libro. (round 3)
- ¿Cómo sabrán las personas usuarias que la funcionalidad cumple su objetivo? ¿Qué tienen que poder ver o hacer para darla por buena? -> Prevalece la decisión 4: el éxito es que encuentren las recetas que más cocinan sin recorrer todo el libro. (round 3)
- ¿Qué entra en el alcance de esta historia? ¿Solo marcar y desmarcar una receta, o también ver o filtrar la lista de favoritas y usarlas al planificar el menú semanal? -> Prevalece la decisión 5: cualquiera de las dos personas puede marcar y desmarcar una receta desde la página de la receta con un toque, y la lista de recetas se puede filtrar para mostrar solo las favoritas. (round 3)
- ¿Hay un número máximo de recetas que se pueden marcar como favoritas, o pueden marcar todas las que quieran? -> No hay límite: se pueden marcar tantas recetas favoritas como se quiera. (round 2)
- ¿Qué pasa con la marca de favorita cuando se modifica una receta (por ejemplo, si cambia de nombre)? Si se elimina una receta favorita, ¿desaparece sin más? Y si luego se vuelve a crear, ¿debe volver a marcarse a mano? -> Si se elimina una receta, también desaparece de las favoritas. (round 2)
- ¿Las recetas favoritas deben influir de algún modo en la planificación del menú semanal o en la lista de la compra, o esta historia se limita a marcar y filtrar en la lista de recetas, sin afectar a esas otras partes? -> Esta historia se limita a marcar y desmarcar recetas favoritas y a filtrar la lista de recetas por favoritas; no afecta a la planificación del menú semanal ni a la lista de la compra. (round 4)

## Out of scope (chosen by the user)

- Si la pareja deja el hogar o el hogar se deshace, ¿qué ocurre con las recetas favoritas? ¿Quién conserva el acceso a ellas y quién lo pierde? (round 2)
- Si no se puede marcar o desmarcar una receta (por un fallo, o porque la otra persona la acaba de cambiar), ¿qué debe ver la persona usuaria? (round 2)
- ¿Qué debe ver la persona al filtrar por favoritas si todavía no hay ninguna? Y si las dos personas marcan o desmarcan la misma receta a la vez, ¿cuál debe ser el resultado final? (round 2)
- Cuando se modifica una receta favorita (por ejemplo, si cambia de nombre o de ingredientes), ¿debe seguir siendo favorita? (round 4)

## Pending proposals and open questions

None.
