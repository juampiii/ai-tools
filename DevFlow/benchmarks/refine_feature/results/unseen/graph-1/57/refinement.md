# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Needs refinement
**Round:** 5

## Confirmed decisions

- ¿Quién puede registrar y modificar las restricciones alimentarias: cada persona solo las suyas, o cualquiera de las dos puede gestionar las de ambas? -> Each person of the household has their own dietary profile, and each person edits only their own. (round 1)
- ¿Qué se entiende por restricción alimentaria y qué datos se guardan de cada una (por ejemplo, tipo de alergia o dieta y qué alimentos afecta)? -> A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. Allergies are "strict" (the warning is shown in red) and diets are "preference" (the warning is shown in yellow). Each person of the household has their own dietary profile, and each person edits only their own. (round 1)
- ¿En qué momento y lugar se debe mostrar el aviso de receta en conflicto (al ver la receta en el recetario, al añadirla al menú semanal, u otro) y qué debe indicar? -> When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction; the recipe can still be added (the warning never blocks). A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked. The recipe list can be filtered by "suitable for everyone in the household". (round 1)
- ¿Qué beneficio concreto esperan obtener las dos personas con esta funcionalidad? -> Success is: nobody cooks a recipe they cannot eat without being warned beforehand. (round 1)
- ¿Cómo sabrán que funciona correctamente? ¿Qué situación concreta debe darse para dar la historia por buena? -> Success is: nobody cooks a recipe they cannot eat without being warned beforehand. (round 1)
- ¿Cuál es el alcance: el aviso solo informa y deja decidir, o debe impedir añadir la receta al menú? ¿Entra también la lista de la compra (#39)? -> When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction; the recipe can still be added (the warning never blocks). (round 1)
- ¿Cómo se indica qué restricciones afectan a cada receta (etiquetas en la receta, con la misma lista fija de restricciones) y quién puede añadir o cambiar esas etiquetas: cualquiera de las dos personas, o se resuelve en la historia del recetario compartido? -> A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. A recipe carries tags for the restrictions it respects; the person who creates the recipe sets them. (round 2)
- Si una persona cambia su perfil o se cambian las etiquetas de una receta que ya está en el menú semanal, ¿debe actualizarse o mostrarse de nuevo el aviso de esa receta en el menú? ¿O el aviso solo se muestra en el momento de añadirla? -> When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened; menus already planned are not changed. (round 2)
- Si una persona aún no ha rellenado su perfil, ¿cómo se trata: sin restricciones, o se avisa de que su perfil está pendiente? ¿Y cómo cuenta para el filtro "apta para todo el hogar"? -> A new profile is empty, so it produces no warnings. (round 2)
- Una vez creada la receta, ¿quién puede cambiar sus etiquetas de restricciones: solo quien la creó o cualquiera de las dos personas? Y si las etiquetas cambian, ¿se recalculan los avisos del menú igual que cuando cambia un perfil? -> A recipe carries tags for the restrictions it respects; the person who creates the recipe sets them. When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened; menus already planned are not changed. (round 3)
- Una vez creada la receta, ¿quién puede cambiar o quitar sus etiquetas de restricciones: solo la persona que la creó o cualquiera de las dos personas del hogar? -> Una receta lleva etiquetas de las restricciones que respeta; la persona que crea la receta es quien las establece. (round 4)

## Out of scope (chosen by the user)

- Si una persona deja el hogar o borra su perfil, ¿qué pasa con sus restricciones y con los avisos de recetas que dependían de ellas? (round 2)
- El aviso nombra a la persona y su restricción. ¿Puede cada persona ver las restricciones de la otra únicamente a través de ese aviso, o también puede consultar su perfil completo? (round 2)
- Si una receta choca con ambas personas, o con una alergia y una dieta a la vez, ¿qué debe ver el usuario: un aviso por cada persona y restricción, o uno solo? ¿De qué color se muestra cuando hay alergia y dieta juntas? (round 2)
- ¿Una receta etiquetada como apta para veganos se considera también apta para vegetarianos (y una sin gluten o sin lactosa se trata por separado), o cada restricción se evalúa solo por su propia etiqueta? (round 2)
- ¿Quedan fuera de esta historia la lista de la compra (#39) y el aviso al ver una receta en el recetario, de modo que solo se avisa al añadir al menú y en el filtro de la lista de recetas? (round 2)
- Has decidido que, cuando cambia un perfil, los avisos del menú actual se recalculan al abrirlo y los menús ya planificados no cambian. ¿Qué menú se considera el «actual» y cuál un menú «ya planificado»? Por ejemplo, ¿es el de la semana en curso frente a las semanas futuras, o el que se está editando frente a los guardados? Además, ¿esto también se aplica cuando cambian las etiquetas de una receta? (round 4)

## Pending proposals and open questions

None.
