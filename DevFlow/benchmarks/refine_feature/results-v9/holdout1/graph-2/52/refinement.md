# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede registrar una comida como cocinada y valorarla: cualquiera de las dos personas del hogar, o solo quien la cocinó? -> Cualquiera de las dos personas del hogar puede registrar comidas cocinadas y valorarlas. (round 1)
- ¿Cómo llega una comida al historial? ¿Se marca como cocinada una comida del menú semanal planificado, se puede registrar cualquier receta del recetario, o se admiten ambas opciones? -> Cualquier miembro del hogar puede marcar una comida planificada como cocinada, y solo las comidas marcadas como cocinadas aparecen en el historial. También se puede registrar como cocinada una comida con fecha pasada aunque no estuviera en el menú, siempre que la receta exista en el recetario. (round 1)
- ¿Qué es exactamente una valoración? Por ejemplo, una puntuación en una escala, un comentario o ambos. ¿Cada persona valora por separado o el hogar tiene una sola valoración por comida? -> Cada persona da su propia valoración de 1 a 5 estrellas, y el historial muestra ambas valoraciones por separado, sin media. La valoración es opcional y cada persona puede cambiar la suya en cualquier momento, pero nunca la de la otra. Cada persona puede añadir una nota corta por comida cocinada, de hasta 200 caracteres. (round 1)
- ¿Para qué quieren el historial y las valoraciones? ¿Cuál es el beneficio principal: recordar qué se cocinó y cuándo, decidir qué repetir o evitar, o alimentar las sugerencias de comidas de la semana? -> El éxito es que el hogar pueda recordar fácilmente qué cocinó recientemente y qué comidas les gustaron a ambos. Usar las valoraciones para sugerir comidas futuras pertenece a la historia hermana #53 y queda fuera del alcance de esta. (round 1)
- ¿Cómo sabrán que esto funciona? ¿Qué debería poder hacer el hogar para darlo por bueno? Por ejemplo, ver qué cocinaron una semana concreta y qué nota le puso cada persona. -> El éxito es que el hogar pueda recordar fácilmente qué cocinó recientemente y qué comidas les gustaron a ambos. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? ¿Incluye consultar el historial, valorar y cambiar la valoración, y usar las valoraciones para sugerir comidas (#53)? ¿Incluye otras cosas como fotos o notas? -> Dentro del alcance: consultar el historial (las comidas más recientes primero, sin límite de tiempo, conservando todo), valorar con 1 a 5 estrellas de forma opcional, cambiar solo la propia valoración en cualquier momento, y añadir una nota corta de hasta 200 caracteres por persona y comida cocinada. Fuera del alcance: usar las valoraciones para sugerir comidas (#53). (round 1)
- ¿Se puede registrar la misma receta más de una vez el mismo día, o marcar dos veces la misma comida planificada? ¿Se puede registrar una comida con fecha futura, y hay un límite hacia el pasado? -> No se puede registrar una comida con fecha futura. Solo se admiten fechas pasadas o la de hoy. (round 2)
- Si se marca como cocinada una comida planificada para un día futuro, ¿se permite? Si el menú cambia después de marcarla, ¿la comida sigue en el historial tal como se marcó? -> No se permite marcar como cocinada una comida con fecha futura; la persona ve un mensaje explicando que solo se pueden registrar comidas ya cocinadas. (round 2)
- Si alguien marca una comida como cocinada por error, ¿se puede deshacer o eliminar del historial, y quién puede hacerlo? ¿Se puede editar o borrar la nota propia, y quitar una valoración ya dada? -> Cualquiera de las dos personas puede eliminar una entrada del historial registrada por error, y sus valoraciones y notas se eliminan con ella. La valoración es opcional y cada persona puede cambiar la suya en cualquier momento, pero nunca la de la otra. Cada persona puede añadir una nota corta por comida cocinada, de hasta 200 caracteres. (round 2)
- ¿Qué pasa con el historial, las valoraciones y las notas si la receta se modifica o se elimina del recetario? ¿Y si una de las dos personas deja el hogar? -> Si una receta se elimina después del recetario, sus entradas pasadas permanecen en el historial con el nombre que tenía la receta. (round 2)
- ¿Qué debe ver la persona si intenta registrar una comida con una receta inexistente, una fecha no permitida o una nota de más de 200 caracteres? -> Si se intenta registrar una comida con fecha futura, la persona ve un mensaje explicando que solo se pueden registrar comidas ya cocinadas. (round 2)

## Out of scope (chosen by the user)

- Al marcar una comida como cocinada, ¿debe cambiar algo en el menú semanal o en la lista de la compra? ¿Deben verse las valoraciones también en el recetario, o eso queda fuera de esta historia? (round 2)
- Cuando una persona aún no ha valorado una comida, o no ha escrito nota, ¿cómo debe verse en el historial? Por ejemplo, un indicador de «sin valorar» y sin texto de nota, u ocultar ese campo. (round 3)
- ¿Se puede registrar la misma receta más de una vez el mismo día (por ejemplo, en la comida y en la cena)? ¿Y se puede marcar dos veces como cocinada la misma comida planificada? (round 3)
- Si se modifica una receta (sin eliminarla), ¿el historial muestra el nombre nuevo o el que tenía cuando se cocinó? (round 3)
- Si una de las dos personas deja el hogar, ¿qué pasa con sus valoraciones y notas, y quién conserva el acceso al historial? (round 3)
- Si se cambia o se elimina del menú semanal una comida que ya se marcó como cocinada, ¿debe seguir en el historial tal como se marcó? (round 3)
- ¿Puede cada persona borrar su propia nota o quitar una valoración que ya dio? Y si las dos personas editan o eliminan la misma entrada a la vez, ¿qué debe pasar? (round 3)

## Pending proposals and open questions

1. [blocking] ¿Hay un límite hacia el pasado para la fecha de una comida registrada que no estaba en el menú, o se admite cualquier fecha pasada?
