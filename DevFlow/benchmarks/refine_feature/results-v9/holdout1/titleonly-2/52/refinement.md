# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Ready for technical planning
**Round:** 4

## Confirmed decisions

- ¿Quién usará esta funcionalidad y qué rol tiene cada tipo de usuario (por ejemplo, quien cocina, otros miembros del hogar que también valoran)? -> El historial de comidas es compartido por todo el hogar; ambas personas ven el mismo historial. Cualquiera de las dos puede marcar una comida planificada como cocinada, y solo las comidas marcadas como cocinadas aparecen en el historial. Cada persona da su propia valoración de 1 a 5 estrellas, y el historial muestra ambas valoraciones por separado, sin media. La valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. (round 1)
- ¿Qué podrá hacer exactamente cada usuario: registrar una comida cocinada, consultar el historial, valorarla, modificar o borrar una valoración o un registro? -> Cualquiera de las dos personas puede marcar una comida planificada como cocinada, y solo las comidas marcadas como cocinadas aparecen en el historial. Una comida también puede registrarse como cocinada en una fecha pasada aunque no estuviera en el menú, siempre que la receta exista en el libro de recetas. Cada persona da su propia valoración de 1 a 5 estrellas, y el historial muestra ambas valoraciones por separado, sin media. La valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. Cada persona puede añadir una nota corta por comida cocinada, de hasta 200 caracteres. Cualquiera de las dos puede eliminar una entrada del historial registrada por error, y las valoraciones y notas de esa entrada se eliminan con ella. (round 1)
- ¿Qué beneficio busca el usuario con el historial y las valoraciones (por ejemplo, recordar qué cocinó, repetir sus mejores platos, decidir qué cocinar)? -> El éxito es: el hogar puede recordar fácilmente qué cocinó recientemente y qué comidas les gustaron a ambos. (round 1)
- ¿Cómo sabrán los usuarios que la funcionalidad cumple su objetivo (qué resultado concreto deberían poder ver o lograr)? -> El éxito es: el hogar puede recordar fácilmente qué cocinó recientemente y qué comidas les gustaron a ambos. (round 1)
- ¿Cómo se valora una comida: con qué escala (estrellas, puntuación numérica, me gusta/no me gusta) y se pueden añadir comentarios? -> Cada persona da su propia valoración de 1 a 5 estrellas, y el historial muestra ambas valoraciones por separado, sin media. La valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. Cada persona puede añadir una nota corta por comida cocinada, de hasta 200 caracteres. (round 1)
- ¿Se puede registrar la misma receta más de una vez, el mismo día o en fechas distintas? ¿Se permiten fechas futuras? ¿Hay un límite de antigüedad para las fechas del historial? -> No se pueden registrar comidas con fecha futura: la persona ve un mensaje explicando que solo se pueden registrar comidas ya cocinadas. El historial muestra primero las comidas más recientes y conserva todo, sin límite de antigüedad. (round 2)
- ¿Qué pasa con las entradas del historial, con sus valoraciones y con sus notas si la receta se elimina o se edita en el libro de recetas, o si la comida se quita del menú planificado después de marcarla como cocinada? -> Si una receta se elimina después del libro de recetas, sus entradas pasadas permanecen en el historial con el nombre que tenía la receta. (round 2)
- ¿Cómo se ordena y se consulta el historial? ¿Hace falta filtrar o buscar por receta o por valoración para recordar qué se cocinó recientemente y qué les gustó a ambos? -> El historial se muestra ordenado de la comida cocinada más reciente a la más antigua. (round 2)
- ¿Cómo debe mostrarse en el historial una entrada que solo una persona ha valorado, o que ninguna ha valorado? -> Cada persona da su propia valoración de 1 a 5 estrellas, y el historial muestra ambas valoraciones por separado, sin media. La valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. (round 3)

## Out of scope (chosen by the user)

- ¿Qué entra y qué queda fuera del alcance de esta primera versión (por ejemplo, comentarios, fotos, compartir con otras personas, estadísticas)? (round 1)
- ¿Qué pasa con el historial compartido, y con las valoraciones y notas de cada persona, si una de las dos deja el hogar? (round 2)
- ¿Puede una persona quitar una valoración que ya dio para dejarla sin valorar? ¿Puede editar o borrar su nota después de escribirla? (round 3)
- ¿Se puede deshacer el marcado como cocinada sin borrar la entrada del historial? ¿Se puede cambiar la fecha de una entrada ya registrada? (round 3)
- ¿Qué debe ver la persona si intenta registrar una comida con una receta que no existe, si escribe una nota de más de 200 caracteres o si intenta dar una valoración fuera del rango de 1 a 5? (round 3)
- ¿Qué debe pasar si una de las dos personas marca como cocinada una comida planificada que la otra ya marcó, o si las dos la marcan a la vez? ¿Se crea una sola entrada o dos? (round 3)
- ¿Qué debe pasar si una persona elimina una entrada del historial mientras la otra la está valorando o escribiendo una nota? (round 3)
- ¿Se puede registrar la misma receta más de una vez el mismo día (por ejemplo, en la comida y en la cena), o solo una entrada por receta y día? (round 4)
- Si una receta se edita en el libro de recetas (por ejemplo, cambia de nombre) después de haber sido cocinada, ¿la entrada del historial conserva el nombre que tenía al cocinarla o muestra el nombre actualizado? ¿Se mantienen sus valoraciones y notas? (round 4)
- Si una comida se quita del menú planificado después de haberla marcado como cocinada, ¿la entrada del historial, con sus valoraciones y notas, se mantiene o se elimina? (round 4)

## Pending proposals and open questions

None.
