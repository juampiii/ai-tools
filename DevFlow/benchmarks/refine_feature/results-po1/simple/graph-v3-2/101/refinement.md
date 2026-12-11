# Refinement of #101: Mark a recipe as favourite

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quién puede marcar una receta como favorita: solo la persona propietaria, o también su pareja? -> Tanto la persona propietaria como su pareja pueden marcar recetas como favoritas. (round 1)
- ¿Qué beneficio buscan las personas usuarias al marcar recetas como favoritas? -> Encontrar rápidamente las recetas que más usan al planificar el menú semanal del hogar. (round 2)
- ¿Las favoritas son compartidas por el hogar (ambas personas ven las mismas) o cada persona tiene las suyas? -> Las recetas favoritas son del hogar: la persona propietaria y su pareja ven las mismas favoritas. (round 2)
- ¿Qué puede hacer exactamente cada persona con una receta: solo marcarla como favorita, o también quitarle la marca? ¿Puede ver después la lista de las favoritas del hogar? -> Cualquiera de las dos personas del hogar puede marcar y desmarcar una receta como favorita desde su página, con un solo toque. Ambas pueden ver la lista de favoritas filtrando el recetario para mostrar solo las favoritas. (round 3)
- ¿Cómo sabrán las personas usuarias que funciona? ¿Qué debe poder ver o comprobar tras marcar una receta como favorita? -> Tras marcar una receta, debe aparecer como favorita en su página y en el recetario. La otra persona del hogar también la ve como favorita, y al filtrar por favoritas aparece en la lista. (round 3)
- ¿Qué entra en el alcance de esta historia? ¿Solo marcar y desmarcar favoritas, o también usarlas al planificar el menú semanal o filtrarlas en el recetario compartido? -> El alcance incluye marcar y desmarcar favoritas desde la página de la receta y filtrar el recetario para ver solo las favoritas. No incluye cambiar el menú semanal ni la lista de la compra, porque las favoritas no los modifican. (round 3)
- Si una persona sale del hogar, el hogar se disuelve o se elimina una receta creada por la persona que sale, ¿las favoritas siguen siendo del hogar? ¿Quién conserva el acceso a ellas? -> Las favoritas siguen siendo del hogar y la persona que permanece en él conserva el acceso a ellas. (round 4)
- ¿Hay un máximo de recetas favoritas por hogar? Si lo hay, ¿cuál es y qué debe ver la persona al alcanzarlo? -> No hay máximo de recetas favoritas por hogar. (round 5)
- ¿Qué pasa con la marca de favorita cuando se edita una receta? ¿Y cuando se elimina? ¿Debe desaparecer de la lista de favoritas? -> Al eliminar una receta, desaparece también de la lista de favoritas. Qué ocurre con la marca de favorita al editar una receta está fuera de alcance por ahora. (round 5)

## Out of scope (chosen by the user)

- Si las dos personas marcan y desmarcan la misma receta a la vez, ¿qué debe prevalecer: la última acción realizada u otro criterio? (round 5)
- Si una receta favorita se elimina mientras la otra persona la está viendo, ¿qué debe ocurrir y qué debe ver esa persona? (round 5)
- ¿Qué debe ver la persona si no se puede marcar o desmarcar una receta, por ejemplo por un fallo de conexión o porque la receta ya no existe? (round 5)
- ¿Qué debe ver la persona al filtrar el recetario por favoritas cuando no hay ninguna? (round 5)

## Pending proposals and open questions

None.
