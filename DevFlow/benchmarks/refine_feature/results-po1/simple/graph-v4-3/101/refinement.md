# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 6

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita: solo la persona propietaria, o también su pareja? -> Tanto la persona propietaria como su pareja pueden marcar y desmarcar recetas como favoritas. (round 1)
- ¿Qué debe poder hacer exactamente la persona con una receta favorita? Por ejemplo, marcarla, desmarcarla, ver solo las favoritas o encontrarlas antes al planificar el menú. -> Marcar y desmarcar una receta como favorita desde su página, con un toque, y filtrar la lista para ver solo las favoritas. No hay límite de favoritas. (round 2)
- ¿Qué beneficio buscan las personas al marcar favoritas? Por ejemplo, encontrar rápido las recetas que más cocinan o planificar el menú con más agilidad. -> Encontrar rápido las recetas que más cocinan sin tener que recorrer todo el libro. (round 2)
- ¿Cómo sabrán que la función ya funciona? ¿Qué debería poder ver o comprobar una persona tras marcar una receta? -> Tras marcar una receta, debe aparecer como favorita, y la otra persona también la verá así. Al filtrar la lista, solo deben mostrarse las favoritas. (round 2)
- ¿Qué entra en esta historia y qué queda fuera? Por ejemplo, ¿solo marcar y ver las favoritas, o también usarlas al planificar el menú semanal y en el libro de recetas compartido? -> Entra: marcar y desmarcar, filtrar por favoritas, y que una receta eliminada desaparezca también de favoritas. Queda fuera: cambios en el menú semanal y en la lista de la compra, porque las favoritas no los modifican. (round 2)
- ¿Las favoritas son una lista común del hogar, o cada persona tiene las suyas y solo ella las ve? -> Es una lista común del hogar: lo que una persona marca o desmarca lo ve también la otra. (round 2)
- Si una persona desmarca una receta que la otra había marcado, ¿qué debe ocurrir? Y si las dos la marcan o la desmarcan casi a la vez, ¿en qué estado debe quedar la receta? -> Cualquiera de las dos personas puede desmarcar una receta marcada por la otra, y la receta deja de ser favorita para ambas. Si las dos la marcan a la vez, queda como favorita una sola vez. (round 3)
- Si la otra persona elimina o cambia una receta mientras se está viendo la lista de favoritas, ¿qué debe ver la persona que la tiene en pantalla? -> Una receta eliminada deja de aparecer como favorita y desaparece de la lista de favoritas. (round 4)

## Out of scope (chosen by the user)

- ¿Qué ocurre con las recetas favoritas si el hogar se deshace o la pareja deja de compartirlo? ¿Quién conserva las favoritas y quién deja de verlas? (round 5)
- Si no se puede marcar o desmarcar una receta (por ejemplo, por un fallo de conexión), ¿qué debe ver la persona y cómo sabrá que el cambio no se ha guardado? (round 5)
- Al filtrar por favoritas cuando todavía no hay ninguna marcada, ¿qué debe ver la persona? (round 5)
- Si una persona edita una receta favorita (por ejemplo, cambia su nombre o sus ingredientes), ¿debe seguir siendo favorita para ambas personas? (round 6)
- Si una persona marca una receta como favorita mientras la otra la desmarca a la vez, ¿en qué estado debe quedar la receta: favorita o no favorita? (round 6)

## Pending proposals and open questions

None.
