# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quiénes son los usuarios de esta función y qué rol tiene cada uno? Por ejemplo, ¿una sola persona que cocina y valora, o varias personas que comparten el historial, como una familia, y que pueden valorar las comidas de otros? -> The meal history is shared by the whole household; both people see the same history. Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. (round 1)
- ¿Cómo se registra una comida cocinada en el historial? ¿La persona la añade a mano, se añade sola al marcar que se ha cocinado, o de otra forma? ¿Qué datos de la comida deben quedar guardados, como fecha, nombre o quién la cocinó? -> Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. A meal cannot be recorded with a future date; the user sees a message explaining that only meals already cooked can be recorded. Each person can add one short note per cooked meal, up to 200 characters. If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had. (round 1)
- ¿Cómo se valora una comida? Por ejemplo, con estrellas, una nota numérica o un me gusta/no me gusta. ¿Se puede añadir también un comentario? ¿Se puede cambiar o quitar la valoración después? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. Each person can add one short note per cooked meal, up to 200 characters. (round 1)
- ¿Qué beneficio busca el usuario con este historial y estas valoraciones? Por ejemplo, recordar qué cocinó, repetir sus mejores platos o decidir qué cocinar la próxima vez. -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Cómo sabremos que la función cumple su objetivo? ¿Qué debe poder hacer el usuario para darla por buena? Por ejemplo, consultar su historial ordenado por fecha y ver la valoración de cada comida. -> Success is: the household can easily remember what they cooked recently and which meals they both liked. The history shows the most recent meals first and keeps everything, with no time limit. Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. (round 1)
- ¿Qué entra y qué no entra en esta primera versión? Por ejemplo, buscar o filtrar el historial, ver las mejor valoradas, compartir las valoraciones con otras personas o usar las valoraciones para sugerir comidas. -> Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here. (round 1)
- ¿Se puede quitar una comida del historial o deshacer el marcado como cocinada, por ejemplo si se marcó por error? ¿Quién puede hacerlo? ¿Se puede cambiar la fecha de una entrada? ¿Se puede editar o borrar una nota después de escribirla, y quitar una valoración ya dada? -> Cualquiera de las dos personas puede quitar una entrada del historial que se registró por error, y las valoraciones y notas de esa entrada se eliminan con ella. Una valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. (round 2)

## Out of scope (chosen by the user)

- ¿Qué pasa con el historial, las valoraciones y las notas si una de las dos personas deja el hogar o elimina su cuenta? (round 2)
- ¿La nota que escribe una persona es visible para la otra en el historial? (round 2)
- Si se cocina la misma receta varias veces el mismo día, ¿se crean varias entradas o una sola? Si las dos personas marcan a la vez la misma comida planificada como cocinada, ¿se crea una sola entrada o dos? (round 2)
- Si una comida planificada se marca como cocinada con una fecha distinta a la planificada, ¿qué fecha se muestra en el historial? ¿Qué pasa con la comida planificada? (round 2)
- Si se cambia el nombre de una receta, ¿el historial muestra el nombre antiguo o el nuevo en las entradas ya existentes? (round 2)
- ¿Qué mensaje debe ver el usuario si intenta registrar una comida con una receta que no existe en el recetario, si escribe una nota de más de 200 caracteres o si intenta cambiar la valoración de la otra persona? (round 2)

## Pending proposals and open questions

None.
