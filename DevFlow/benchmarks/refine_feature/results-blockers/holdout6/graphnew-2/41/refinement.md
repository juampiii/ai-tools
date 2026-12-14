# Refinement of #41: Remind to prepare ahead for a planned meal

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién debe recibir el recordatorio: la persona que planificó la comida, quien cocina, o las dos personas del hogar? -> When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. Either person can mark a reminder as done, and then it disappears for both. (round 1)
- ¿Qué debe poder hacer exactamente la persona usuaria? Por ejemplo: indicar en una receta qué hay que preparar con antelación y con cuánta antelación, y recibir el aviso cuando esa receta esté en el menú semanal. -> A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. Either person in the household can add, edit or remove preparation steps in a recipe. When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. (round 1)
- ¿Qué beneficio busca la persona usuaria con este recordatorio? -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Cómo sabrán que funciona? ¿Qué situación concreta debe poder comprobarse para dar la historia por buena? -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Con cuánta antelación y a qué hora del día debe llegar el recordatorio (por ejemplo, la noche anterior o unas horas antes de la tarea)? -> A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. The advance time must be between 1 and 72 hours; any other value shows an error message and the step is not saved. When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? Por ejemplo: ¿solo avisar, o también marcar la tarea como hecha? ¿Se incluyen las preparaciones que no vienen de una receta? -> In scope: either person can mark a reminder as done, and then it disappears for both. Reminders are sent only as notifications inside the app. Out of scope: email or SMS reminders, and reminders for buying ingredients (buying is handled by the shopping list stories #39 and #40). (round 1)
- ¿Puede una receta tener varios pasos de preparación, cada uno con su propia antelación y su propio recordatorio? -> Una receta puede tener varios pasos de preparación, hasta un máximo de tres. Cada paso se escribe como un texto corto más las horas de antelación respecto a la comida, y genera su propio recordatorio para las dos personas a la hora calculada. (round 2)
- ¿Qué pasa con un recordatorio ya creado si la comida se quita del menú o se cambia de día? -> Si la comida se quita del menú o se cambia de día, sus recordatorios pendientes se cancelan o se mueven en consecuencia. (round 2)

## Out of scope (chosen by the user)

- ¿A qué hora del día se considera que es cada comida planificada (por ejemplo, comida y cena a una hora fija, o una hora elegida al planificarla) para calcular cuándo llega el recordatorio? (round 2)
- ¿Qué pasa con un recordatorio ya creado si el paso de preparación se edita (texto o antelación) o se elimina de la receta? (round 2)
- Para calcular cuándo llega cada recordatorio («X horas antes de la comida») y saber si ya es tardío, ¿a qué hora se considera que es cada comida planificada? Por ejemplo: una hora fija para la comida y otra para la cena, o una hora que se elige al planificar la comida en el menú. (round 3)

## Minor open points (they do not block)

- Si se elimina una receta que tiene pasos de preparación y está planificada en el menú, ¿qué pasa con sus recordatorios pendientes?
- Si la misma receta se planifica en varias comidas de la semana, ¿cada comida genera sus propios recordatorios, y qué pasa si dos pasos de una receta coinciden en la misma hora?

## Pending proposals and open questions

None.
