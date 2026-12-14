# Refinement of #41: Remind to prepare ahead for a planned meal

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién debe recibir el aviso: los dos miembros del hogar (el titular y su pareja) o solo quien planificó la comida? -> Los dos miembros del hogar reciben el aviso de preparación. (round 1)
- ¿Qué debe decirle el aviso a la persona? ¿Qué tarea hay que preparar y para qué comida? -> A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. (round 1)
- ¿De dónde sale la tarea de preparación? ¿La define el usuario en la receta, con cuánta antelación hay que hacerla, o es otra cosa? -> Solo las recetas que tienen indicada una tarea de preparación previa generan aviso cuando se planifican en el menú. (round 1)
- ¿Cuándo debe llegar el aviso? Por ejemplo, un tiempo fijo antes de la comida, la noche anterior o una hora concreta del día. -> A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. The advance time must be between 1 and 72 hours; any other value shows an error message and the step is not saved. If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late. (round 1)
- ¿Qué problema concreto quieren evitar con este aviso y qué ganan con él? -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Cómo sabrán que la funcionalidad cumple su objetivo? ¿Qué tiene que pasar para darla por buena? -> Success is: the two people no longer discover on the day that they forgot to prepare something for the meal. (round 1)
- ¿Dónde debe verse el aviso: como notificación en el móvil aunque la app esté cerrada, dentro de la app, o ambas? ¿Queda algo fuera de esta historia? -> Reminders are sent only as notifications inside the app; email or SMS reminders are out of scope. Reminders for buying ingredients are not part of this story; buying is handled by the shopping list stories #39 and #40. (round 1)
- Si, antes de que se envíe el aviso, la comida se quita del menú o se cambia de día u hora, ¿qué debe pasar con el aviso programado: se cancela, se reprograma a la nueva fecha y hora, o se mantiene tal cual? -> Si la comida se quita del menú, sus avisos pendientes se cancelan; si se cambia de día u hora, se reprograman a la nueva fecha y hora. (round 2)
- ¿Puede una receta tener varias tareas de preparación (por ejemplo, remojar las lentejas y descongelar el pollo) o solo una? Si una misma comida genera varios avisos, ¿se envían por separado, cada uno con su propia hora, o se agrupan en un solo aviso? -> Una receta puede tener como máximo tres tareas de preparación; cada una se escribe como un texto corto más cuántas horas antes de la comida hay que hacerla. (round 3)

## Out of scope (chosen by the user)

- Si, antes de que se envíe el aviso, se modifica o se borra la tarea de preparación de la receta (el texto o las horas de antelación), ¿qué debe pasar con el aviso ya programado: se cancela, se actualiza con la nueva tarea y el nuevo plazo, o se mantiene con la tarea original? (round 2)
- Si la comida cambia o se quita del menú después de haberse enviado el aviso, ¿se debe avisar a las dos personas de que la preparación ya no hace falta o ha cambiado, o no se hace nada? (round 2)

## Minor open points (they do not block)

- Si una comida ya planificada se añade al menú cuando faltan menos horas que la antelación de varias tareas, ¿se envían varios avisos tardíos a la vez o uno solo agrupado? Además, ¿qué pasa si la misma receta se planifica dos veces el mismo día?

## Pending proposals and open questions

None.
