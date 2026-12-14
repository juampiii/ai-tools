# Refinement of #52: Keep a history of cooked meals and rate them

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quiénes usan el historial y la valoración, y qué puede hacer cada uno? Por ejemplo, ¿pueden ambos miembros del hogar registrar comidas, valorarlas y consultarlas? -> Tanto la persona propietaria como su pareja pueden consultar el historial, registrar comidas cocinadas y valorarlas. (round 1)
- ¿Cómo llega una comida al historial? ¿Se registra a mano cuando se cocina, se propone a partir del menú semanal planificado, o ambas formas? -> Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. (round 1)
- ¿Qué beneficio concreto buscan el propietario y su pareja con este historial y las valoraciones? Por ejemplo, recordar qué cocinaron, repetir lo que les gustó o evitar repetir demasiado. -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Cómo sabrán que la función cumple su objetivo? ¿Qué debería poder hacer una pareja para considerarla correcta? -> Success is: the household can easily remember what they cooked recently and which meals they both liked. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Solo guardar y consultar el historial con valoración, o también usar esos datos para otras funciones, como las sugerencias de comidas (#53)? -> Esta historia cubre solo guardar y consultar el historial y valorar las comidas. Usar las valoraciones para sugerir comidas queda en #53. (round 1)
- ¿Cómo se valora una comida? ¿Con qué escala (estrellas, me gusta o no me gusta, otra) y se puede añadir un comentario? ¿Cada persona da su propia valoración o hay una sola para el hogar? -> Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating. Each person can add one short note per cooked meal, up to 200 characters. (round 1)
- ¿Qué información guarda cada entrada del historial además de la receta? Por ejemplo, la fecha, si fue comida o cena y quién cocinó. -> A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book. Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. Each person can add one short note per cooked meal, up to 200 characters. If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had. (round 1)
- ¿Se puede corregir o borrar una entrada o una valoración ya hecha? ¿Qué pasa con el historial si se elimina la receta del recetario? -> A rating is optional, and a person can change their own rating at any time but never the other person's rating. If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had. Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it. (round 1)
- ¿Qué fechas se admiten al registrar una comida cocinada: se permite la fecha de hoy y se prohíben las fechas futuras? -> Se puede registrar una comida con la fecha de hoy o con una fecha pasada, y no con una fecha futura. (round 2)
- ¿Qué debe ver la persona cuando no se puede guardar algo (una nota de más de 200 caracteres, una fecha futura, una receta que ya no existe o una comida ya registrada)? ¿Y qué debe ver cuando todavía no hay ninguna comida en el historial? -> Si se intenta registrar una comida con fecha futura, se muestra un mensaje que explica que solo se pueden registrar comidas ya cocinadas. (round 2)
- ¿Cómo se consulta el historial para recordar fácilmente lo cocinado recientemente y lo que les gustó a ambos? Por ejemplo, ¿en qué orden se muestra, se puede filtrar por receta, fecha o valoración, y hasta qué fecha atrás se puede ver? -> El historial muestra primero las comidas más recientes y conserva todo, sin límite de tiempo. (round 2)

## Out of scope (chosen by the user)

- Al registrar una comida cocinada que no estaba en el menú, ¿hay que indicar si fue almuerzo o cena? ¿Se puede registrar la misma receta más de una vez el mismo día o en la misma comida (almuerzo/cena)? (round 2)
- Una vez registrada una comida, ¿se pueden corregir su fecha o su tipo (almuerzo/cena), o solo se puede borrar la entrada y volver a registrarla? (round 2)
- Si se borra una entrada del historial que venía del menú planificado, ¿la comida vuelve a figurar como planificada en el menú? (round 2)
- Si ambas personas marcan como cocinada la misma comida planificada, a la vez o una después de la otra, ¿se crea una sola entrada? ¿Y qué pasa con la entrada del historial si el menú planificado se cambia o se borra después de marcarla como cocinada? (round 2)

## Pending proposals and open questions

1. [blocking] Una vez puestas, ¿cada persona puede editar o borrar su propia nota y quitar su propia valoración, o solo puede cambiar la valoración por otra de 1 a 5 estrellas? Proposal, pending confirmation: Cada persona puede cambiar su propia valoración por otra de 1 a 5 estrellas, quitarla, y editar o borrar su propia nota en cualquier momento, pero nunca la valoración ni la nota de la otra persona.
