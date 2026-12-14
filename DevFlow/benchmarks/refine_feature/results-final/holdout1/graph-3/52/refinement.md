# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién puede registrar comidas cocinadas y valorarlas: las dos personas del hogar con los mismos permisos, o solo la persona propietaria? -> Las dos personas del hogar pueden registrar comidas y valorarlas, con los mismos permisos. (round 1)
- ¿Cómo se registra una comida como cocinada: marcando una comida del menú semanal planificado, eligiendo cualquier receta del recetario, o ambas formas? -> Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. (round 1)
- ¿Qué forma tiene la valoración de una comida (por ejemplo estrellas del 1 al 5, me gusta / no me gusta, o un comentario escrito) y es obligatoria u opcional? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. (round 1)
- ¿La valoración es una sola para el hogar o cada persona valora por separado y se ven ambas valoraciones? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. (round 1)
- ¿Qué quieren lograr con el historial y las valoraciones (por ejemplo, repetir las comidas mejor valoradas, evitar repetir demasiado pronto o recordar qué se cocinó)? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Cómo sabrán que la funcionalidad cumple su objetivo? ¿Qué debería poder hacer cada persona al terminar (por ejemplo, ver qué se cocinó cada semana y la nota de cada comida)? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Qué incluye esta historia? ¿Solo registrar, valorar y consultar el historial, o también filtrar por receta o fecha, o que las valoraciones se usen en las sugerencias de comidas (#53)? -> Included: either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. Each person gives their own 1-to-5-star rating, shown separately with no average. The history shows the most recent meals first and keeps everything, with no time limit. Out of scope: using ratings to suggest future meals, which belongs to sibling story #53. (round 1)
- ¿Se puede corregir o borrar un registro o una valoración después de hecha, y qué debe pasar con el historial y las valoraciones si la receta se modifica o se elimina del recetario? -> A rating is optional, and a person can change their own rating at any time but never the other person's rating. If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had. Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it. (round 1)
- Las decisiones mencionan «notas» en cada entrada del historial. ¿Esta historia incluye notas escritas? Si es así, ¿quién las escribe y para qué sirven? Si no, ¿se limita a las valoraciones de 1 a 5 estrellas? -> Each person can add one short note per cooked meal, up to 200 characters. (round 2)
- ¿Qué debe ver la persona cuando no se puede registrar una comida (por ejemplo, con una fecha futura o con una receta que ya no existe) o cuando intenta cambiar la valoración de la otra persona? -> A meal cannot be recorded with a future date; the user sees a message explaining that only meals already cooked can be recorded. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. A rating is optional, and a person can change their own rating at any time but never the other person's rating. (round 2)

## Out of scope (chosen by the user)

- Si una receta se modifica (por ejemplo, cambia de nombre) después de haberla cocinado, ¿el historial debe mostrar los datos que tenía cuando se cocinó o los actuales? (round 2)
- Si una comida se cambia o se quita del menú semanal después de marcarla como cocinada, ¿qué pasa con su entrada en el historial? (round 2)
- ¿Se permite registrar la misma receta más de una vez el mismo día? Y si las dos personas marcan a la vez la misma comida del menú como cocinada, ¿debe quedar una sola entrada o dos? (round 2)
- ¿Se puede quitar una valoración ya dada para dejar la comida sin valorar, o solo cambiarla por otra de 1 a 5 estrellas? (round 2)
- Una vez escrita una nota (hasta 200 caracteres) en una comida cocinada, ¿la persona puede modificarla o borrarla después? ¿Puede hacerlo solo con la suya o también con la de la otra persona? (round 3)

## Pending proposals and open questions

None.
