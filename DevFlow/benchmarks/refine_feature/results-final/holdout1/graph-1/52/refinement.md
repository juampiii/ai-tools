# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Needs refinement
**Round:** 2

## Confirmed decisions

- ¿Quién puede registrar una comida como cocinada y valorarla: las dos personas del hogar (la propietaria o propietario y su pareja) con los mismos permisos, o solo una de ellas? -> Las dos personas del hogar pueden registrar comidas cocinadas y valorarlas, con los mismos permisos. (round 1)
- ¿Qué se anota exactamente en el historial cuando se cocina una comida: una receta del menú semanal planificado, cualquier receta del recetario, o también comidas libres que no son recetas? ¿Se guarda la fecha y si fue comida o cena? -> Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. A meal cannot be recorded with a future date; the user sees a message explaining that only meals already cooked can be recorded. (round 1)
- ¿Cómo se valora una comida cocinada (por ejemplo, estrellas, puntuación numérica, me gusta o no me gusta) y se puede añadir un comentario? ¿Cada persona valora por separado o hay una única valoración compartida del hogar? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. Each person can add one short note per cooked meal, up to 200 characters. (round 1)
- ¿Qué beneficio buscan con este historial y las valoraciones (por ejemplo, recordar qué cocinaron, repetir lo que les gustó, evitar repetir lo que no) y se debe usar para algo más, como las sugerencias de comidas de la semana? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here. (round 1)
- ¿Cómo sabrán que la funcionalidad cumple su objetivo? ¿Qué debería poder hacer el usuario al terminar (por ejemplo, ver qué cocinó en una fecha, ver las comidas mejor valoradas de una receta)? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Se puede corregir o borrar una entrada del historial o una valoración ya hecha, durante cuánto tiempo se conserva el historial y qué pasa con las entradas de una receta que luego se elimina del recetario? -> A rating is optional, and a person can change their own rating at any time but never the other person's rating. If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had. Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it. The history shows the most recent meals first and keeps everything, with no time limit. (round 1)

## Out of scope (chosen by the user)

- ¿Qué entra y qué no entra en el alcance de esta historia? Por ejemplo: consultar el historial, filtrarlo o buscarlo, ver la valoración media por receta, o usar el historial para sugerir comidas. (round 1)
- ¿Se puede registrar la misma receta más de una vez el mismo día y en la misma comida (almuerzo o cena)? (round 2)
- Cuando se registra una comida que no estaba en el menú, ¿hay que indicar si fue almuerzo o cena, o basta con la fecha? (round 2)
- Si una comida del menú se cocina otro día distinto al planificado, ¿con qué fecha se guarda en el historial: la planificada o la del día en que realmente se cocinó? (round 2)
- Si las dos personas intentan registrar la misma comida a la vez, ¿se guarda una sola entrada y qué ve la segunda persona (por ejemplo, un aviso de que ya estaba registrada)? (round 2)

## Pending proposals and open questions

None.
