# Refinement of #41: Remind to prepare ahead for a planned meal

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién debe recibir el recordatorio: la persona propietaria, su pareja o las dos? -> Las dos personas del hogar reciben el recordatorio de lo que hay que preparar. (round 1)
- ¿Qué debe poder hacer cada persona en relación con estos recordatorios? Por ejemplo, ¿quién indica qué hay que preparar de antemano en una receta y quién solo recibe el aviso? -> Either person in the household can add, edit or remove preparation steps in a recipe. When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. Either person can mark a reminder as done, and then it disappears for both. (round 1)
- ¿Qué debe decir el recordatorio y con cuánta antelación debe llegar respecto a la comida planificada? Por ejemplo, la noche anterior o la mañana del mismo día. -> A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. The advance time must be between 1 and 72 hours; any other value shows an error message and the step is not saved. If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late. (round 1)
- ¿Cuál es el beneficio principal que se busca con este recordatorio? -> Que no se les olvide la preparación previa y puedan cocinar la comida planificada el día que toca. (round 1)
- ¿Cómo sabréis que la función funciona bien? ¿Qué resultado concreto os haría darla por buena? -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Qué entra y qué no entra en esta historia? Por ejemplo, ¿solo el aviso de la preparación de las recetas del menú semanal, o también marcar la tarea como hecha o avisar de otros asuntos? ¿Cómo debe llegaros el aviso? -> Either person can mark a reminder as done, and then it disappears for both. Reminders are sent only as notifications inside the app; email or SMS reminders are out of scope. Reminders for buying ingredients are not part of this story; buying is handled by the shopping list stories #39 and #40. If the meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly. (round 1)

## Out of scope (chosen by the user)

- Si alguien edita un paso de preparación (texto o antelación) de una receta que ya está planificada en el menú con recordatorios pendientes, ¿qué pasa con esos recordatorios: se actualizan al nuevo texto y hora, se cancelan o se mantienen como estaban? (round 2)
- Si alguien elimina un paso de preparación o borra la receta entera cuando hay comidas planificadas con recordatorios pendientes, ¿esos recordatorios se cancelan o se mantienen? (round 2)
- ¿Qué pasa con los recordatorios que ya se enviaron o que ya se marcaron como hechos cuando se edita o elimina el paso, o se borra la receta? ¿Se quedan como estaban o también cambian? (round 2)

## Pending proposals and open questions

None.
