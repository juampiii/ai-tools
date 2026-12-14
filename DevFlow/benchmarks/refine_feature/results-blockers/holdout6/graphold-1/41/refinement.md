# Refinement of #41: Remind to prepare ahead for a planned meal

**Status:** Needs refinement
**Round:** 2

## Confirmed decisions

- ¿Quién debe recibir el recordatorio: solo quien planificó la comida, o las dos personas del hogar (el titular y su pareja)? -> Las dos personas del hogar reciben el recordatorio de cada preparación previa. (round 1)
- ¿Cómo se define qué preparación previa necesita una comida: se indica en la receta (por ejemplo, 'dejar en remojo' con su antelación) o la persona lo añade al planificar la comida? -> Un paso de preparación se escribe en la receta como un texto breve más las horas de antelación con las que debe hacerse respecto a la comida. Cualquiera de las dos personas del hogar puede añadir, editar o eliminar pasos de preparación en una receta. (round 1)
- ¿Cuándo debe llegar el aviso: con cuánta antelación respecto a la comida y a qué hora del día? -> El aviso se envía a la hora calculada restando las horas de antelación a la hora de la comida. Cuando se planifica en el menú una receta con paso de preparación, ambas personas reciben el aviso en ese momento. La antelación debe estar entre 1 y 72 horas; cualquier otro valor muestra un mensaje de error y el paso no se guarda. Si la hora del aviso ya ha pasado al planificar la comida, el aviso se envía inmediatamente e indica que llega tarde. (round 1)
- ¿Qué beneficio esperan obtener con el recordatorio (por ejemplo, no olvidar la preparación y poder cocinar la receta tal como estaba planificada)? -> El beneficio esperado es que las dos personas ya no descubran el mismo día de la comida que se olvidaron de preparar algo. (round 1)
- ¿Cómo sabrán que funciona bien: qué debe ocurrir para dar la historia por buena? -> Éxito: las dos personas ya no descubren el mismo día de la comida que se olvidaron de preparar algo. (round 1)
- ¿Qué incluye y qué no incluye esta historia? Por ejemplo: ¿solo avisos de preparación previa, o también avisos de compra o de cocinar? -> Solo se incluyen avisos de preparación previa de comidas planificadas; la lista de compra queda en los puntos #39 y #40. (round 1)
- ¿Cómo se entera la persona del aviso, teniendo en cuenta que la app se usa sobre todo en el móvil: notificación en el móvil, un aviso dentro de la app, o ambos? -> Los avisos se envían solo como notificaciones dentro de la app. Los recordatorios por email o SMS quedan fuera de alcance. (round 1)
- ¿Qué debe pasar si la comida se cambia o se elimina del menú, o si la preparación ya se hizo: se anula el aviso o se puede marcar como hecha? -> Cualquiera de las dos personas puede marcar el aviso como hecho, y entonces desaparece para ambas. Si la comida se elimina del menú o se traslada a otro día, sus avisos pendientes se cancelan o se trasladan según corresponda. (round 1)

## Out of scope (chosen by the user)

- Si se edita o se elimina un paso de preparación de una receta cuando la comida ya está planificada, ¿qué pasa con los avisos ya programados o pendientes: se actualizan, se mantienen como estaban o se cancelan? (round 2)
- Si un aviso no se ha marcado como hecho y llega la hora de la comida, ¿qué debe pasar: sigue visible, desaparece o se marca de otra forma? (round 2)
- Si se elimina una receta entera, ¿qué pasa con los avisos pendientes de esa receta y con el historial de avisos ya hechos: se conservan o desaparecen? (round 2)
- Si una de las dos personas deja el hogar, ¿qué pasa con sus avisos pendientes y con el historial de avisos hechos, y quién puede seguir viéndolos? (round 2)
- ¿Cómo se determina la hora de la comida sobre la que se calcula el aviso: hay una hora fija para cada tipo de comida (desayuno, comida, cena) o la elige la persona al planificarla? (round 2)
- Si la hora calculada del aviso cae de madrugada, ¿debe enviarse a esa hora o esperar a una hora razonable del día? En ese caso, ¿cuál sería esa hora? (round 2)
- Si una receta tiene varios pasos de preparación con la misma hora de aviso, ¿se envía un aviso por cada paso o uno solo que los agrupe? (round 2)

## Pending proposals and open questions

None.
