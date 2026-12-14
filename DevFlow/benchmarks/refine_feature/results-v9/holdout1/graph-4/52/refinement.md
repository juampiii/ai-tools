# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede ver el historial y valorar las comidas: las dos personas del hogar (la propietaria o propietario y su pareja) con los mismos permisos, o hay diferencias entre ellas? -> Las dos personas del hogar pueden ver el historial, registrar comidas cocinadas y valorarlas, con los mismos permisos. (round 1)
- ¿Cómo llega una comida al historial: la persona la marca como cocinada a partir del menú semanal planificado (comida o cena de un día), o también puede añadir a mano una comida que no estaba planificada? -> Cualquiera de las dos personas puede marcar como cocinada una comida planificada, y solo las comidas marcadas como cocinadas aparecen en el historial. También se puede registrar como cocinada una comida en una fecha pasada aunque no estuviera en el menú, siempre que la receta exista en el recetario compartido. No se puede registrar una comida con fecha futura; el usuario ve un mensaje que explica que solo se pueden registrar comidas ya cocinadas. (round 1)
- ¿Qué beneficio concreto busca la pareja con este historial y estas valoraciones (por ejemplo, recordar qué cocinaron y qué les gustó, o repetir las mejores recetas)? -> Que el hogar pueda recordar fácilmente lo que cocinó recientemente y qué comidas les gustaron a ambos. (round 1)
- ¿Cómo se valora una comida: con qué escala (por ejemplo, estrellas, me gusta o no me gusta) y puede añadirse un comentario? ¿Valora cada persona por separado o hay una única valoración compartida por el hogar? -> Cada persona da su propia valoración de 1 a 5 estrellas, y el historial muestra ambas valoraciones por separado, sin media. La valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. Cada persona puede añadir una nota corta por comida cocinada, de hasta 200 caracteres. (round 1)
- ¿Cómo sabrán que funciona bien? ¿Qué debe poder hacer la pareja para darlo por bueno (por ejemplo, ver desde el móvil las comidas cocinadas con su valoración y su fecha)? -> Que el hogar pueda recordar fácilmente lo que cocinó recientemente y qué comidas les gustaron a ambos. (round 1)
- ¿Qué entra en el alcance de esta historia y qué queda fuera? Por ejemplo: consultar el historial, buscar o filtrar por valoración o fecha, usar las valoraciones para sugerir comidas (#53), añadir fotos o notas. -> Dentro del alcance: cada persona puede añadir una nota corta por comida cocinada, de hasta 200 caracteres. Fuera del alcance: usar las valoraciones para sugerir comidas futuras, que corresponde a la historia hermana #53. (round 1)
- ¿Se puede cambiar o borrar una valoración o una entrada del historial una vez hecha? ¿Cuánto tiempo se conserva el historial? ¿Qué pasa con el historial y las valoraciones si se elimina o se modifica la receta en el recetario compartido? -> La valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. Cualquiera de las dos personas puede eliminar una entrada del historial registrada por error, y con ella se eliminan sus valoraciones y notas. Si una receta se elimina después del recetario compartido, sus entradas pasadas se mantienen en el historial con el nombre de receta que tenían. El historial muestra las comidas más recientes primero y conserva todo, sin límite de tiempo. (round 1)
- ¿Puede cada persona editar o borrar su propia nota y quitar su propia valoración una vez puestas, sin eliminar toda la entrada? -> La valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. Cada persona puede añadir una nota corta por comida cocinada, de hasta 200 caracteres. (round 2)
- ¿Debe poder consultarse el historial con búsqueda o filtros (por valoración, fecha o receta), o basta una lista ordenada de más reciente a más antigua? ¿Se pueden añadir fotos a las comidas cocinadas? -> El historial muestra las comidas más recientes primero y conserva todo, sin límite de tiempo. (round 2)

## Out of scope (chosen by the user)

- ¿Se puede registrar la misma receta más de una vez el mismo día y en la misma comida (almuerzo o cena)? Y al registrar una comida de una fecha pasada que no estaba en el menú, ¿hay que indicar si fue almuerzo o cena? (round 2)
- Si las dos personas marcan como cocinada la misma comida planificada, ¿se crea una sola entrada o dos? Y si una persona elimina una entrada mientras la otra la está valorando, ¿qué debe ocurrir? (round 2)
- Si una de las dos personas deja el hogar o su cuenta se elimina, ¿qué pasa con sus valoraciones y notas y con su acceso al historial? (round 2)
- Si una receta se renombra o se modifica (sin eliminarla), ¿el historial muestra el nombre nuevo o el que tenía cuando se cocinó? (round 2)
- Al marcar una comida como cocinada, ¿cambia algo en el menú semanal planificado o en la lista de la compra, o esas partes quedan sin tocar? (round 2)
- ¿Qué debe ver la persona si la nota supera los 200 caracteres, si la receta elegida ya no existe en el recetario, o si no se puede guardar la comida cocinada o la valoración? (round 2)

## Pending proposals and open questions

1. [blocking] ¿Quedan fuera del alcance de esta historia las fotos de las comidas cocinadas y la búsqueda o el filtrado del historial por valoración, fecha o receta, de modo que baste con la lista ordenada de más reciente a más antigua? Proposal, pending confirmation: Quedan fuera del alcance las fotos y la búsqueda o el filtrado del historial; basta con la lista ordenada de las comidas más recientes primero.
