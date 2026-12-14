# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quién puede registrar comidas cocinadas y valorarlas: las dos personas del hogar (el titular y su pareja) o solo una de ellas? -> Las dos personas del hogar pueden registrar comidas cocinadas y valorarlas. (round 1)
- ¿Cómo entra una comida en el historial? Por ejemplo, ¿se marca como cocinada una comida del menú semanal planificado, se puede añadir una comida que no estaba planificada, o ambas cosas? -> Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. A meal cannot be recorded with a future date; the user sees a message explaining that only meals already cooked can be recorded. (round 1)
- ¿Cómo se valora una comida? ¿Con qué escala (por ejemplo estrellas, nota numérica, me gusta/no me gusta), y puede añadirse un comentario? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. Each person can add one short note per cooked meal, up to 200 characters. (round 1)
- ¿Cada persona valora por separado, de modo que se vean dos valoraciones por comida, o hay una única valoración compartida por el hogar? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. (round 1)
- ¿Qué beneficio buscan con esto? Por ejemplo, recordar qué cocinaron, repetir lo que les gustó o evitar repetir lo que no. -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Cómo sabrán que funciona bien? ¿Qué debería poder hacer el hogar con el historial para darlo por bueno (por ejemplo, ver lo cocinado por fecha y ver la valoración de cada comida)? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Qué entra y qué no entra en esta historia? Por ejemplo, ¿se incluye consultar el historial, y queda fuera usar las valoraciones para sugerir comidas de la semana (#53)? -> Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here. The history shows the most recent meals first and keeps everything, with no time limit. (round 1)
- ¿Se puede deshacer o eliminar una comida registrada como cocinada, y quién puede hacerlo (cualquiera de las dos personas o solo quien la registró)? ¿Se puede cambiar su fecha después? -> Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it. (round 2)
- ¿Cada persona puede editar o borrar su propia nota después de escribirla? ¿Y qué pasa con las valoraciones y notas de una comida si esta se elimina del historial? -> Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it. (round 2)
- ¿Qué pasa con el historial, las valoraciones y las notas si se borra o se renombra una receta del recetario? -> If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had. (round 2)
- Si se cocinó algo distinto de lo planificado, ¿cómo se registra? -> A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. (round 2)
- Después de escribir su nota, ¿cada persona puede editarla o borrarla, y quitar su propia valoración, o solo se puede eliminar la entrada completa? -> Una valoración es opcional. Cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la de la otra persona. (round 3)
- Al marcar como cocinada una comida del menú semanal, ¿qué fecha se registra: la planificada o la que elija la persona? ¿Se puede marcar una comida planificada para un día que aún no ha llegado? -> No se puede registrar una comida con fecha futura. La persona ve un mensaje que explica que solo se pueden registrar comidas ya cocinadas. (round 3)
- Una vez puesta una valoración, ¿la persona puede quitarla y dejarla sin estrellas, o solo cambiarla por otra de 1 a 5? -> Una valoración es opcional, y cada persona puede cambiar su propia valoración en cualquier momento, pero nunca la valoración de la otra persona. (round 4)
- Cuando una persona ya ha puesto su valoración de 1 a 5 estrellas a una comida, ¿puede quitarla y dejar la comida sin su valoración, o solo puede cambiarla por otra de 1 a 5? -> A rating is optional, and a person can change their own rating at any time but never the other person's rating. (round 5)

## Out of scope (chosen by the user)

- ¿Qué pasa con el historial, las valoraciones y las notas si una de las dos personas deja el hogar? (round 2)
- ¿Se puede registrar la misma receta más de una vez el mismo día, y se indica si fue comida o cena? (round 2)
- ¿Se puede cambiar la fecha de una comida ya registrada en el historial, o para corregirla hay que eliminar la entrada y registrarla de nuevo? Si se puede, ¿quién puede hacerlo? (round 3)
- Si una comida del menú ya fue marcada como cocinada por la otra persona, ¿qué debe ocurrir al intentar marcarla de nuevo? (round 3)
- ¿Qué mensaje debe ver la persona si la nota supera los 200 caracteres, si la receta ya no existe al registrar la comida, o si el registro no se puede guardar? (round 3)
- Al marcar una comida como cocinada o quitarla del historial, ¿cambia algo en el menú semanal planificado o en la lista de la compra, o quedan sin tocar? (round 3)
- Después de escribir su nota, ¿cada persona puede editarla o borrarla más adelante, y puede hacerlo solo con la suya? (round 4)

## Pending proposals and open questions

None.
