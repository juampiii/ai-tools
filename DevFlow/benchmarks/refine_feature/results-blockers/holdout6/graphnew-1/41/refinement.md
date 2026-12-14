# Refinement of #41: Remind to prepare ahead for a planned meal

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién recibe el aviso: solo quien planificó la comida, el propietario, o los dos miembros del hogar? -> When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. (round 1)
- ¿Qué comidas generan un aviso? ¿Solo las del menú semanal cuya receta tiene un paso previo, o también otras que se indiquen a mano? -> When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. (round 1)
- ¿Qué beneficio concreto se busca con el aviso? Por ejemplo, no olvidar la preparación, evitar cambiar la comida a última hora o llegar a la comida con todo listo. -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Cómo sabréis que la función funciona bien? ¿Qué resultado debe ver cada persona para daros por satisfechos? -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Qué incluye y qué no incluye esta historia? Por ejemplo, ¿solo el aviso o también poder marcarlo como hecho, y definir en la receta qué hay que preparar y con cuánta antelación? -> A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. Either person in the household can add, edit or remove preparation steps in a recipe. When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. Either person can mark a reminder as done, and then it disappears for both. Reminders are sent only as notifications inside the app; email or SMS reminders are out of scope. Reminders for buying ingredients are not part of this story; buying is handled by the shopping list stories #39 and #40. (round 1)
- ¿Con cuánta antelación debe llegar el aviso y a qué hora? Por ejemplo, la víspera por la tarde o varias horas antes. ¿Depende de cada receta? -> A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. The advance time must be between 1 and 72 hours; any other value shows an error message and the step is not saved. (round 1)
- ¿Qué pasa con el aviso una vez recibido? ¿Se puede marcar como hecho, posponer o descartar? Si una persona lo marca como hecho, ¿deja de avisarse a la otra? -> Either person can mark a reminder as done, and then it disappears for both. (round 1)
- Si la comida se cambia de día o se quita del menú después de crear el aviso, ¿qué debe pasar con el aviso? ¿Y si la comida se planifica cuando ya no hay tiempo para la preparación? -> If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late. If the meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly. (round 1)

## Out of scope (chosen by the user)

- ¿A qué hora se considera que es cada comida del menú (por ejemplo, comida y cena) para calcular el momento del aviso? ¿Hay un horario, por ejemplo de noche o de madrugada, en el que no se deba avisar? (round 2)
- Si una receta ya planificada en el menú cambia su paso previo (otro texto u otras horas de antelación) o se le quita ese paso, ¿qué debe pasar con los avisos pendientes de esa comida? (round 2)

## Pending proposals and open questions

None.
