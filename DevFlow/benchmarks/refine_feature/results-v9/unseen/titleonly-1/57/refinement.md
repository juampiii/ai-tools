# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quiénes son los usuarios que intervienen y qué rol tiene cada uno? Por ejemplo, quién registra las restricciones y quién consulta las recetas. ¿Una persona registra sus propias restricciones o también las de otras personas, como familiares o clientes? -> Each person of the household has their own dietary profile, and each person edits only their own. (round 1)
- ¿Qué restricciones alimentarias se pueden registrar? Por ejemplo, alergias, intolerancias, dietas por religión o por elección, o condiciones médicas. ¿Hay una lista cerrada o puede escribirse cualquiera? -> A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. (round 1)
- ¿Cuándo y cómo debe avisar el sistema de que una receta entra en conflicto? Por ejemplo, al ver una receta, al elegirla para un menú o al compartirla. ¿El aviso solo informa o también impide usar la receta? -> When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction; the recipe can still be added (the warning never blocks). (round 1)
- ¿Cómo sabremos que la función cumple su objetivo? ¿Qué resultado concreto debe poder comprobar un usuario o el negocio? -> Success is: nobody cooks a recipe they cannot eat without being warned beforehand. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta primera entrega? Por ejemplo, si se incluyen sugerencias de recetas alternativas, planes de comidas para varias personas o listas de la compra. -> Out of scope: detecting restrictions from the ingredients of a recipe (only the tags count), and guests or meals with people outside the household. (round 1)
- ¿Cómo se determina que una receta entra en conflicto con una restricción? Por ejemplo, ¿por los ingredientes declarados de la receta? ¿Qué debe pasar si la receta no tiene la información suficiente para decidirlo? -> A recipe carries tags for the restrictions it respects; the person who creates the recipe sets them. A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked. Detecting restrictions from the ingredients of a recipe is out of scope; only the tags count. (round 1)
- ¿Qué beneficio busca el negocio con esta función? Por ejemplo, evitar riesgos para la salud, ahorrar tiempo al elegir recetas o cumplir con una obligación. -> El beneficio es evitar que alguien del hogar cocine una receta que no puede comer, evitando riesgos para la salud. (round 2)
- ¿Cómo registra una persona sus restricciones en su perfil? Por ejemplo, ¿puede marcar varias a la vez, cambiarlas y quitarlas? ¿Cómo etiqueta la persona que crea una receta las restricciones que respeta? ¿Qué ve el usuario al añadir una receta que no entra en conflicto con ninguna persona del hogar? -> Each person of the household has their own dietary profile, and each person edits only their own. A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. A recipe carries tags for the restrictions it respects; the person who creates the recipe sets them. (round 3)
- ¿Qué debe pasar si una persona del hogar aún no ha registrado ninguna restricción? ¿Se considera «sin restricciones» o «sin comprobar»? ¿Qué debe pasar si una receta tiene etiquetas parciales, es decir, respeta algunas restricciones de la persona pero no otras? -> A new profile is empty, so it produces no warnings. A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked. (round 3)
- ¿Qué ocurre con los avisos ya mostrados y con las recetas que ya están en el menú semanal si una persona cambia sus restricciones o si se cambian las etiquetas de la receta después de añadirla? ¿Se vuelve a avisar y cuándo? -> When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened; menus already planned are not changed. (round 3)
- Si la receta entra en conflicto con ambas personas a la vez, ¿se muestra un aviso por persona o un único aviso que nombre a las dos? -> Se muestra un aviso por cada persona en conflicto, cada uno con el nombre de la persona y la restricción. (round 4)
- Si una receta tiene algunas etiquetas pero no incluye la restricción de una persona (por ejemplo, solo «sin gluten» y la persona es vegetariana), ¿se avisa de conflicto con esa persona? -> Si la receta tiene etiquetas pero no incluye alguna restricción de la persona, se avisa de conflicto con esa persona, nombrándola y indicando la restricción. (round 5)
- Si la receta no tiene etiquetas y la persona no tiene restricciones, ¿se muestra el aviso neutro de «no comprobada» o ningún aviso? -> A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked. A new profile is empty, so it produces no warnings. (round 5)

## Out of scope (chosen by the user)

- ¿Quién además de la propia persona puede ver las restricciones de su perfil? Por ejemplo, ¿las otras personas del hogar pueden verlas? Solo la propia persona las edita. (round 2)
- ¿Qué debe pasar con las restricciones de una persona si se elimina su perfil o deja de usar el servicio? Por ejemplo, ¿se borran de inmediato, se conservan un tiempo o se mantienen? (round 2)
- ¿Cuántas personas componen un hogar y cómo se incorpora una persona a él? Las decisiones hablan de «ambas personas»: ¿el límite es de dos personas o puede haber más? (round 3)
- ¿Hay combinaciones de restricciones que deban tratarse de forma especial? Por ejemplo, ¿«vegana» implica «vegetariana» y «sin lactosa», de modo que una receta con etiqueta vegana sirva para quien es vegetariano o no tolera la lactosa? (round 3)
- Si no se pueden guardar las restricciones del perfil, o no se puede comprobar una receta al añadirla al menú, ¿qué debe ver el usuario y debe poder añadir la receta igualmente? (round 4)
- Si quien creó la receta cambia sus etiquetas después de que la receta ya esté en el menú semanal, ¿se recalculan los avisos al abrir el menú, igual que cuando cambia un perfil, o se mantienen los avisos anteriores? (round 5)

## Pending proposals and open questions

None.
