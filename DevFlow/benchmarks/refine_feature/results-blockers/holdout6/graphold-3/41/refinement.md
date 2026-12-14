# Refinement of #41: Remind to prepare ahead for a planned meal

**Status:** Needs refinement
**Round:** 5

## Confirmed decisions

- ¿Quién debe recibir el recordatorio: las dos personas del hogar o solo quien planificó la comida? -> Las dos personas del hogar reciben el recordatorio de la preparación. (round 1)
- ¿De dónde sale la preparación que hay que recordar y con cuánta antelación se necesita? ¿La define cada receta (por ejemplo, "dejar las lentejas en remojo" con su tiempo de antelación)? -> Cada receta puede indicar la tarea previa y con cuánto tiempo de antelación debe hacerse. (round 1)
- ¿Cuándo debe llegar el recordatorio? Por ejemplo, un momento fijo del día anterior a la comida o un número de horas antes de la preparación. -> A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. The advance time must be between 1 and 72 hours; any other value shows an error message and the step is not saved. If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late. (round 1)
- ¿Cómo quieren enterarse del recordatorio las personas del hogar? -> Reminders are sent only as notifications inside the app; email or SMS reminders are out of scope. When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. (round 1)
- ¿Qué beneficio esperan obtener con este recordatorio? -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Cómo sabrán que la funcionalidad cumple su objetivo? Por ejemplo, que no se les olvide ninguna preparación de las comidas planificadas. -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Qué comidas entran en el alcance? ¿Solo las del menú semanal cuyas recetas necesitan preparación previa, o también otras? -> Solo las comidas del menú semanal cuya receta indica una preparación previa. (round 1)
- ¿Deben poder marcar la preparación como hecha, para que deje de recordarse y la otra persona lo sepa? -> Either person can mark a reminder as done, and then it disappears for both. (round 1)
- ¿Qué debe pasar con un recordatorio ya creado cuando la comida se quita del menú, se cambia de día, se sustituye la receta o se edita la preparación de la receta después de planificar la comida? ¿Se cancela, se recalcula con los nuevos datos o se mantiene tal como estaba? -> Si la comida se quita del menú o se cambia de día, sus recordatorios pendientes se cancelan o se mueven en consecuencia. (round 2)
- Si la misma receta se planifica varias veces en la semana, ¿se envía un recordatorio por cada comida o uno solo? Y si la comida se planifica con menos tiempo del que exige la antelación, ¿basta con el aviso inmediato que dice que llega tarde? -> Si la comida se planifica con menos tiempo del necesario, el recordatorio se envía de inmediato e indica que llega tarde. (round 2)
- ¿Este recordatorio debe afectar de algún modo a la lista de la compra, a la planificación del menú o al recetario, más allá de añadir el paso previo a la receta? ¿O debe quedar claro que no cambia nada de eso? -> Los recordatorios para comprar ingredientes no forman parte de esta historia; la compra se gestiona en las historias de la lista de la compra #39 y #40. (round 2)
- ¿Durante cuánto tiempo se mantienen visibles los recordatorios marcados como hechos o que ya pasaron? -> Cualquiera de las dos personas puede marcar un recordatorio como hecho, y entonces desaparece para ambas. (round 3)
- Si la misma receta con preparación previa se planifica en varias comidas de la semana, ¿se envía un recordatorio por cada comida planificada o uno solo para todas? -> Se envía un recordatorio independiente por cada comida planificada, calculado según la hora de esa comida. (round 4)

## Out of scope (chosen by the user)

- Si el recordatorio calculado cae de madrugada o de noche, ¿se envía a esa hora exacta o se adelanta o retrasa a un horario razonable? Si es así, ¿cuál sería ese horario? (round 2)
- Si se borra una receta o su paso de preparación, ¿qué ocurre con los recordatorios pendientes y con los ya enviados? (round 3)
- Si después de planificar la comida se sustituye la receta por otra o se edita el paso de preparación (texto o horas de antelación), ¿el recordatorio pendiente se cancela, se recalcula con los nuevos datos o se mantiene como estaba? (round 3)
- ¿A qué hora se considera que es cada comida del menú (por ejemplo, comida y cena) para calcular cuándo llega el recordatorio, dado que el menú solo indica el día y el tipo de comida? (round 5)

## Pending proposals and open questions

None.
