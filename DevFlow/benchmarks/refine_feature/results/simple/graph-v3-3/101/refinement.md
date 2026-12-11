# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita: solo la persona propietaria, o también su pareja? -> Tanto la persona propietaria como su pareja pueden marcar y desmarcar recetas como favoritas. (round 1)
- ¿Las favoritas son comunes a todo el hogar (ambos ven las mismas) o cada persona tiene sus propias favoritas? -> Las favoritas son comunes al hogar: ambos ven las mismas recetas favoritas. (round 1)
- ¿Qué debe poder hacer exactamente cada persona del hogar con las favoritas? Por ejemplo: marcar y desmarcar una receta, ver solo las favoritas, o encontrarlas antes al planificar el menú. -> Cada persona del hogar puede marcar y desmarcar una receta como favorita y ver la lista de las recetas favoritas del hogar. (round 2)
- ¿Qué queda dentro y fuera del alcance de esta historia? Por ejemplo: ¿incluye el uso de favoritas en la planificación del menú semanal, o solo marcarlas y consultarlas? -> Dentro del alcance: marcar, desmarcar y consultar las recetas favoritas del hogar. Fuera del alcance: el uso de favoritas en la planificación del menú semanal. (round 2)
- ¿Qué beneficio busca cada persona del hogar al marcar una receta como favorita? -> Que cada persona encuentre rápidamente las recetas que más cocinan, sin tener que recorrer todo el recetario. (round 3)
- ¿Cómo sabrán que la funcionalidad cumple su objetivo? ¿Qué debe poder comprobar la persona usuaria para dar la historia por buena? -> Una persona marca una receta como favorita desde su página de la receta y la otra la ve al filtrar la lista por favoritas. Al desmarcarla, desaparece de esa lista para ambas. Si la receta se borra, también desaparece de las favoritas. (round 3)
- ¿Hay un límite en el número de recetas favoritas del hogar? Y si las dos personas marcan la misma receta, ¿cuenta como una sola favorita? -> No hay límite en el número de recetas favoritas. Los favoritos son del hogar, así que si las dos personas marcan la misma receta, se ve como una única favorita para ambas. (round 4)
- Si una persona marca una receta como favorita mientras la otra la desmarca o la borra a la vez, ¿qué resultado debe prevalecer? Y si una receta borrada se vuelve a crear, ¿vuelve a ser favorita o no? -> Si una receta se borra, desaparece de los favoritos. Los conflictos al marcar y desmarcar a la vez, y qué pasa si una receta borrada se vuelve a crear, quedan fuera de alcance por ahora. (round 4)

## Out of scope (chosen by the user)

- Si la pareja deja de compartir el hogar o se separa, ¿quién conserva las recetas favoritas y quién sigue teniendo acceso a ellas? (round 4)
- Si no se puede marcar o desmarcar una receta como favorita (por ejemplo, porque la otra persona ya la borró o hubo un fallo), ¿qué debe ver la persona? (round 4)
- Si una persona filtra por favoritas y el hogar no tiene ninguna, ¿qué debe ver? (round 4)

## Pending proposals and open questions

None.
