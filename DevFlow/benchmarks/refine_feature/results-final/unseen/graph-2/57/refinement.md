# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede registrar y modificar las restricciones alimentarias: cada persona solo las suyas, o cualquiera de los dos puede gestionar las de ambos? -> Each household member has their own dietary profile, and each person edits only their own profile. (round 1)
- ¿Qué tipos de restricción se deben poder registrar? -> A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy, and shellfish allergy. Free text is out of scope. Allergies are 'strict' (warning shown in red); diets are 'preference' (warning shown in yellow). (round 1)
- ¿Qué beneficio concreto esperan obtener con esto? -> Success means nobody cooks a recipe they cannot eat without being warned beforehand. (round 1)
- ¿Cómo sabrán que funciona correctamente? ¿Qué ejemplo concreto de receta en conflicto debería provocar el aviso y qué debería ver la persona? -> When a recipe is added to the weekly menu and conflicts with either person's profile, the user sees a warning naming the person and the restriction. The recipe can still be added; the warning never blocks. Allergy warnings are red (strict); diet warnings are yellow (preference). Success is that nobody cooks a recipe they cannot eat without being warned beforehand. (round 1)
- ¿En qué momentos debe aparecer el aviso: al consultar el recetario compartido, al planificar el menú semanal, o en ambos? ¿Queda fuera la lista de la compra (#39)? -> The warning appears when a recipe is added to the weekly menu (same warning as in question 4; it never blocks). The recipe list can be filtered by 'suitable for everyone in the household'. The user did not address the shopping list (#39). (round 1)
- ¿Con qué información se decide que una receta entra en conflicto con una restricción? ¿Quién la indica y cómo? -> A recipe carries tags for the restrictions it respects, set by the person who creates the recipe. A recipe without tags counts as 'not checked' and shows a neutral warning that it was not checked. Detecting restrictions from recipe ingredients is out of scope; only tags count. (round 1)
- Ante un conflicto, ¿el aviso solo informa o debe impedir añadir la receta al menú? -> El aviso solo informa; la persona puede añadir la receta al menú igualmente. (round 1)
- Si una restricción se cambia o se elimina, ¿qué debe pasar con los menús ya planificados y con los avisos existentes? -> When a profile changes, the current menu's warnings are recalculated the next time the menu is opened. Menus already planned are not changed. (round 1)
- ¿Puede una persona tener varias restricciones a la vez (por ejemplo, vegetariana y sin lactosa) y una receta llevar varias etiquetas? ¿Cómo se trata una restricción que implica otra (vegano implica vegetariano y sin lactosa)? -> A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. A recipe carries tags for the restrictions it respects; the person who creates the recipe sets them. (The reply does not say how a restriction that implies another, such as vegan implying vegetarian and lactose-free, is handled.) (round 2)
- ¿Cómo se crea el perfil de cada persona (al incorporarse al hogar o la primera vez que lo usa) y cómo añade, cambia o elimina sus restricciones? -> Each person of the household has their own dietary profile, and each person edits only their own. A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. A new profile is empty, so it produces no warnings. (round 2)
- ¿Qué avisos debe ver la persona cuando no hay ninguna restricción registrada en ningún perfil, cuando una receta entra en conflicto con ambas personas a la vez y cuando una misma receta tiene varios conflictos? -> Allergies are "strict" (the warning is shown in red) and diets are "preference" (the warning is shown in yellow). A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked. When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction; the recipe can still be added (the warning never blocks). A new profile is empty, so it produces no warnings. (round 2)
- En el filtro «apto para todos en el hogar», ¿qué pasa con las recetas sin etiquetas? -> A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked. The recipe list can be filtered by "suitable for everyone in the household". (round 2)

## Out of scope (chosen by the user)

- Una vez creada una receta, ¿quién puede añadir, cambiar o quitar sus etiquetas de restricciones: solo quien la creó o cualquiera de los dos? (round 2)
- Si se editan las etiquetas de una receta que ya está en el menú, ¿qué debe pasar con sus avisos? (round 2)
- ¿Qué debe ver la persona si no se pueden comprobar los avisos o si no se pueden guardar las restricciones o las etiquetas? (round 2)
- ¿Debe la lista de la compra (#39) mostrar o tener en cuenta los avisos de restricciones, o queda fuera de esta historia? Y en el recetario compartido, fuera del filtro, ¿se muestra algún aviso o etiqueta? (round 2)
- Si una persona es vegana, ¿debe considerarse también vegetariana y sin lactosa, de modo que una receta etiquetada solo como «vegetariana» o «sin lactosa» genere aviso para ella? ¿O cada restricción se compara únicamente con su etiqueta exacta? (round 3)
- En el filtro «apto para todos en el hogar», ¿las recetas sin etiquetas (no comprobadas) aparecen en los resultados o quedan excluidas? (round 3)

## Pending proposals and open questions

3. [non-blocking] Cuando una receta tiene varios conflictos, o entra en conflicto con ambas personas a la vez, ¿se muestra un aviso por cada conflicto o un único aviso agrupado? Proposal, pending confirmation: Se muestra un aviso por cada conflicto, indicando la persona y la restricción.
