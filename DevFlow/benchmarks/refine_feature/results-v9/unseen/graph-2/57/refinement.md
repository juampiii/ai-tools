# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede registrar y modificar las restricciones alimentarias: cada persona solo las suyas, o cualquiera de las dos puede editar las de ambas? -> Each person of the household has their own dietary profile, and each person edits only their own. (round 1)
- ¿Qué tipos de restricción hay que poder registrar? Por ejemplo, alergias y dietas, y si hace falta algún otro tipo. -> Se pueden registrar restricciones de dos tipos: alergia y dieta. (round 1)
- ¿Cómo se decide que una receta entra en conflicto con la restricción de una persona? Por ejemplo, por los ingredientes de la receta, por una marca que se pone a mano en la receta, o de otra forma. -> A recipe carries tags for the restrictions it respects; the person who creates the recipe sets them. A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked. Detecting restrictions from the ingredients of a recipe is out of scope; only the tags count. (round 1)
- ¿En qué momento debe aparecer el aviso: al consultar una receta en el recetario compartido, al añadirla al menú semanal, o en ambos? -> When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction; the recipe can still be added (the warning never blocks). (round 1)
- ¿Qué beneficio concreto se espera? ¿Es evitar que alguien coma algo que no le conviene, ahorrar tiempo al planificar el menú, o ambas cosas? -> El beneficio es comer de forma segura al planificar el menú de la semana, evitando recetas que no convienen a alguna de las dos personas. (round 1)
- ¿Cómo sabrán las personas usuarias que la funcionalidad cumple su objetivo? ¿Qué resultado tendría que ver el hogar para darla por buena? -> Success is: nobody cooks a recipe they cannot eat without being warned beforehand. (round 1)
- ¿El aviso solo informa, o también debe impedir añadir la receta en conflicto al menú? ¿Se debe indicar a qué persona y qué restricción afecta? -> El sistema solo avisa del conflicto y no impide usar la receta. El aviso indica a qué persona afecta. (round 1)
- ¿Cómo se registra una restricción: se elige de una lista predefinida (por ejemplo, «alergia a los frutos secos», «dieta vegetariana») o se escribe libremente? ¿Cómo se determina que una restricción de una persona corresponde a una etiqueta de una receta? -> Las restricciones de un perfil se eligen de una lista cerrada: vegetariana, vegana, sin gluten, sin lactosa, alergia a los frutos secos y alergia al marisco. El texto libre queda fuera de alcance. Una receta lleva etiquetas de las restricciones que respeta, y las pone quien crea la receta. (round 2)
- ¿Las etiquetas de las recetas salen de una lista cerrada o pueden ser libres? ¿Hay un máximo de restricciones por persona o de etiquetas por receta, y se permite repetir la misma restricción? -> Las restricciones de un perfil se eligen de una lista cerrada: vegetariana, vegana, sin gluten, sin lactosa, alergia a los frutos secos y alergia al marisco. El texto libre queda fuera de alcance. Una receta lleva etiquetas de las restricciones que respeta, y las pone quien crea la receta. (round 2)
- ¿Puede cada persona modificar o eliminar una restricción ya registrada en su perfil? ¿Puede quien creó una receta cambiar sus etiquetas después, o puede hacerlo también la otra persona? -> Cada persona del hogar tiene su propio perfil alimentario y cada una edita solo el suyo. Una receta lleva etiquetas de las restricciones que respeta, y las pone quien crea la receta. (round 2)
- Si una persona elimina o cambia una restricción, o se cambian las etiquetas de una receta que ya está en el menú semanal, ¿se actualizan los avisos de ese menú para reflejar la situación actual? -> Cuando cambia un perfil, los avisos del menú actual se recalculan la próxima vez que se abre el menú; los menús ya planificados no se modifican. (round 2)
- Si una receta tiene etiquetas pero ninguna corresponde a la restricción de una persona (por ejemplo, está etiquetada como vegetariana y una persona es alérgica a los frutos secos), ¿cuenta como conflicto, como «no comprobada» o como apta? -> Una receta con etiquetas que no incluyen la restricción de una persona cuenta como conflicto con esa persona, porque las etiquetas indican solo las restricciones que la receta respeta. (round 2)
- Si una persona no tiene restricciones registradas, ¿la receta se considera apta para ella sin aviso? Y si una receta entra en conflicto con las dos personas a la vez, ¿se muestra un único aviso que nombre a ambas o un aviso por persona? -> Al añadir una receta al menú semanal, si entra en conflicto con el perfil de cualquiera de las dos personas, se muestra un aviso que nombra a la persona y la restricción; la receta se puede añadir igualmente (el aviso nunca bloquea). Un perfil nuevo está vacío, por lo que no produce avisos. (round 2)

## Out of scope (chosen by the user)

- ¿Entra en el alcance de este ítem la lista de la compra (#39) o las demás funcionalidades hermanas (menú semanal, recetario), o solo el registro de restricciones y el aviso sobre recetas? (round 1)
- Si una persona deja el hogar, ¿qué ocurre con su perfil y sus restricciones? ¿Se conservan, se eliminan, o se dejan de tener en cuenta en los avisos? (round 2)
- Una vez creada la receta, ¿quien la creó puede cambiar o quitar sus etiquetas después? ¿Puede hacerlo también la otra persona? (round 3)
- Si se cambian las etiquetas de una receta que ya está en el menú actual, ¿se recalculan sus avisos igual que cuando cambia un perfil? (round 3)

## Pending proposals and open questions

1. [blocking] ¿Puede una persona tener varias restricciones a la vez en su perfil y una receta varias etiquetas? ¿Hay un máximo en alguno de los dos casos? Proposal, pending confirmation: Una persona puede registrar varias restricciones de la lista cerrada y una receta puede llevar varias etiquetas, sin repetir la misma, y sin más máximo que el tamaño de la lista.
2. [blocking] Si una receta entra en conflicto con las dos personas, o con varias restricciones de una misma persona, ¿se muestra un único aviso que lo recoja todo o un aviso por persona y restricción?
3. [blocking] Si la receta no tiene etiquetas («no comprobada») pero el perfil de una persona está vacío, ¿se muestra igualmente el aviso neutro de que no se comprobó, o no se muestra ningún aviso para esa persona?
