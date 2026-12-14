# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quiénes son los usuarios que usarán esta funcionalidad y qué rol tiene cada uno (por ejemplo, quien cocina, otros miembros del hogar que también valoran)? -> The meal history is shared by the whole household; both people see the same history. Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. (round 1)
- ¿Qué puede hacer exactamente cada usuario: registrar una comida cocinada, consultar el historial, valorar, editar o eliminar registros y valoraciones? -> Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. A rating is optional, and a person can change their own rating at any time but never the other person's rating. Each person can add one short note per cooked meal, up to 200 characters. Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it. (round 1)
- ¿Qué beneficio busca el usuario con el historial y las valoraciones (por ejemplo, recordar qué cocinó, repetir los platos mejor valorados, evitar repeticiones)? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Cómo sabrán los usuarios que la funcionalidad funciona correctamente (qué resultado concreto debe poder verse o lograrse)? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Cuál es el alcance de esta historia? ¿Qué datos se guardan de cada comida (fecha, nombre, notas, fotos) y qué queda fuera (por ejemplo, recetas, planificación de menús, compartir con otras personas)? -> A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. Each person can add one short note per cooked meal, up to 200 characters. If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had. Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here. (round 1)
- ¿Cómo se valora una comida: con qué escala (estrellas, puntuación numérica, me gusta/no me gusta), con comentario opcional, y se puede cambiar la valoración después? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. (round 1)
- ¿Hay límites o reglas sobre el historial: se puede registrar la misma comida varias veces, se puede valorar cada vez que se cocina o una sola vez por plato, y durante cuánto tiempo se conserva el historial? -> Each person can add one short note per cooked meal, up to 200 characters. The history shows the most recent meals first and keeps everything, with no time limit. (round 1)
- ¿Se puede registrar una comida como cocinada con fecha futura? -> No se puede: solo se registran comidas cocinadas hoy o en una fecha pasada. (round 2)
- ¿Cada persona puede editar o borrar su propia nota una vez escrita, y quitar su valoración para volver a «sin valorar»? -> A rating is optional, and a person can change their own rating at any time but never the other person's rating. (round 2)

## Out of scope (chosen by the user)

- ¿Se puede registrar la misma receta como cocinada varias veces, incluso el mismo día, y tiene cada vez su propia valoración y nota por persona? (round 2)
- ¿Se puede cambiar la fecha de una comida ya registrada? (round 2)
- ¿Qué debe ver la persona si intenta registrar una comida de una receta que no existe en el recetario, o si escribe una nota de más de 200 caracteres? (round 2)
- ¿Qué debe ver la persona si intenta cambiar la valoración o la nota de la otra persona? (round 2)
- Si las dos personas marcan a la vez como cocinada la misma comida planificada, o una la marca cuando la otra ya la registró, ¿se crea una sola entrada o dos? (round 2)
- Si una persona quita una entrada mientras la otra la está valorando, ¿qué debe pasar con esa valoración y qué debe ver la segunda persona? (round 2)

## Pending proposals and open questions

None.
