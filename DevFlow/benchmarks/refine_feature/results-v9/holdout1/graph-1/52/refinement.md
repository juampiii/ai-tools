# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quién puede registrar comidas cocinadas y valorarlas: ambas personas del hogar (propietario y pareja) o solo una de ellas? -> Ambas personas del hogar pueden registrar comidas cocinadas y valorarlas. (round 1)
- ¿Cómo llega una comida al historial: se anota a mano cuando se cocina, se toma del menú semanal planificado, o ambas formas? -> Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. (round 1)
- ¿Qué significa valorar una comida: una puntuación (por ejemplo de 1 a 5 estrellas), un comentario, o ambos? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. Each person can add one short note per cooked meal, up to 200 characters. (round 1)
- ¿Cada persona da su propia valoración de una misma comida o hay una única valoración compartida por el hogar? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. (round 1)
- ¿Qué beneficio buscan con el historial y las valoraciones (por ejemplo, recordar qué cocinaron, repetir lo que les gustó o descartar lo que no)? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Cómo sabrán que funciona? ¿Qué debe poder hacer el hogar para darlo por bueno (por ejemplo, ver lo cocinado en orden de fecha y la valoración de cada comida)? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. The history shows the most recent meals first and keeps everything, with no time limit. Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. (round 1)
- ¿Queda fuera de este ítem usar el historial y las valoraciones para sugerir comidas de la semana? -> Las sugerencias de comidas quedan fuera; este ítem solo cubre registrar, consultar y valorar lo cocinado. (round 1)
- ¿Se puede registrar la misma receta más de una vez el mismo día (por ejemplo, en la comida y en la cena)? ¿Hay un máximo de registros por día? ¿Se puede registrar una comida con fecha futura? -> No se puede registrar una comida con fecha futura; se muestra un mensaje explicando que solo se pueden registrar comidas ya cocinadas. (round 2)
- Si una comida se marcó como cocinada por error, ¿se puede deshacer o eliminar? ¿Se puede cambiar su fecha después? ¿Cada persona puede editar o borrar su propia nota y quitar una valoración ya dada? -> Cualquiera de las dos personas puede eliminar una entrada del historial registrada por error, y sus valoraciones y notas se eliminan con ella. La valoración es opcional y cada persona puede cambiar la suya en cualquier momento, pero nunca la de la otra. (round 2)
- ¿Qué pasa con el historial y las valoraciones si se borra o modifica la receta en el recetario? ¿Y si se cambia o se borra el menú semanal del que venía la comida? -> Si una receta se borra después del recetario, sus entradas pasadas permanecen en el historial con el nombre que tenía la receta. (round 2)
- ¿Qué debe ver la persona si intenta guardar una nota de más de 200 caracteres, registrar una comida con una receta inexistente o una fecha no válida, o si falla el guardado? -> Si se intenta registrar una comida con fecha futura, se muestra un mensaje explicando que solo se pueden registrar comidas ya cocinadas. Una comida solo puede registrarse si la receta existe en el recetario. Cada persona puede añadir una nota corta por comida cocinada, de hasta 200 caracteres. (round 2)

## Out of scope (chosen by the user)

- Si una de las dos personas deja el hogar, ¿qué pasa con sus valoraciones y notas y con el historial del hogar? (round 2)
- Si ambas personas marcan a la vez la misma comida planificada como cocinada, o una la marca y la otra ya la había registrado a mano, ¿debe quedar un solo registro o dos? (round 2)
- Además de la lista ordenada por fecha, ¿la persona debe poder ver los detalles de la receta desde el historial o filtrar y buscar (por receta o por valoración)? ¿O basta con la lista? (round 2)
- ¿Qué debe ver la persona en el historial cuando una de las dos aún no ha valorado una comida o no ha dejado nota, y qué debe ver cuando el historial está vacío? (round 3)
- Si una receta se renombra o se modifica en el recetario, ¿el historial muestra el nombre antiguo o el nuevo? (round 3)
- Si se cambia o se borra el menú semanal del que venía una comida ya marcada como cocinada, ¿la entrada del historial se mantiene? Y si se elimina una entrada del historial, ¿la comida vuelve a aparecer como pendiente en el menú? (round 3)
- Marcar una comida como cocinada, ¿debe cambiar algo en el menú semanal (por ejemplo, mostrarla como hecha) o en la lista de la compra (por ejemplo, descontar ingredientes), o esas partes quedan sin cambios? (round 3)
- Una vez registrada una comida, ¿se puede cambiar su fecha, o para corregirla hay que eliminar la entrada y registrarla de nuevo? (round 4)
- ¿Cada persona puede editar o borrar su propia nota después de guardarla, y quitar una valoración ya dada para que la comida vuelva a quedar sin valorar? (round 4)
- ¿Qué debe ver la persona si intenta guardar una nota de más de 200 caracteres? (round 4)
- Si falla el guardado de una comida, una valoración o una nota, ¿qué debe ver la persona y debe conservarse lo que había escrito para poder reintentar? (round 4)

## Pending proposals and open questions

4. [non-blocking] ¿Qué debe ver la persona si intenta registrar una comida cuya receta ya no existe en el recetario en ese momento? Proposal, pending confirmation: La comida no se registra y se muestra un mensaje que explica que la receta ya no existe en el recetario.
