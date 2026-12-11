# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede registrar y modificar las restricciones alimentarias: cada persona solo las suyas, o cualquiera de las dos puede editar también las de la otra? -> Each person has their own dietary profile and edits only their own. Nobody edits the other person's restrictions. (round 1)
- ¿Qué tipos de restricción se deben poder registrar por persona? ¿Alergias y dietas, o también otras como intolerancias o preferencias o gustos personales? -> A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy, shellfish allergy. Free text is out of scope. Allergies are 'strict' (warning shown in red); diets are 'preference' (warning shown in yellow). (round 1)
- ¿Cómo se determina que una receta entra en conflicto con una restricción? Por ejemplo, ¿alguien indica en la receta qué restricciones incumple, o se deduce de sus ingredientes? -> A recipe carries tags for the restrictions it respects, set by the person who creates it. Detecting restrictions from ingredients is out of scope. A recipe without tags is 'not checked' and shows a neutral warning that it was not checked. (round 1)
- ¿En qué momento debe aparecer el aviso: al consultar una receta del recetario compartido, al añadirla al menú semanal, o en ambos casos? -> The warning appears when a recipe is added to the weekly menu and conflicts with either person's profile. (round 1)
- ¿Qué debe poder hacer la persona cuando recibe el aviso? ¿Solo ser informada y seguir adelante, o se debe impedir añadir la receta al menú? -> The user sees a warning naming the person and the restriction, and the recipe can still be added. The warning never blocks. (round 1)
- ¿Cómo sabrán las dos personas que la funcionalidad funciona bien? Por ejemplo, ¿qué situación concreta deberían poder comprobar? -> Success is: nobody cooks a recipe they cannot eat without being warned beforehand. (round 1)
- ¿Qué beneficio concreto buscan las personas con esto, además de evitar recetas no adecuadas para alguna de ellas? -> Success is: nobody cooks a recipe they cannot eat without being warned beforehand. (The reply repeats the answer given to question 6; it does not name a separate benefit.) (round 1)
- ¿Puede una persona tener varias restricciones a la vez en su perfil? Y si una persona es vegetariana y la receta solo está etiquetada como vegana (o al revés), ¿la receta se considera adecuada o en conflicto? -> Un perfil tiene restricciones elegidas de una lista fija: vegetariana, vegana, sin gluten, sin lactosa, alergia a frutos secos y alergia a mariscos. El texto libre queda fuera de alcance. (round 2)
- Si una persona cambia o elimina una restricción de su perfil, o se modifican las etiquetas de una receta que ya está en el menú semanal, ¿debe actualizarse el aviso de esa receta en el menú o mantenerse el que se mostró al añadirla? -> Cuando cambia un perfil, los avisos del menú actual se recalculan la próxima vez que se abre el menú. Los menús ya planificados no se modifican. (round 2)
- Si una receta entra en conflicto con las restricciones de las dos personas, o con varias restricciones de una misma persona, ¿se muestra un aviso por cada conflicto o uno solo que los reúna? -> Al añadir una receta al menú semanal que entra en conflicto con el perfil de cualquiera de las dos personas, el usuario ve un aviso que nombra a la persona y la restricción. La receta se puede añadir igualmente, ya que el aviso nunca bloquea. (round 2)
- Si una persona aún no ha registrado ninguna restricción, ¿se considera que no tiene ninguna y no se le muestran avisos? -> Un perfil nuevo está vacío, por lo que no genera avisos. (round 2)
- Si una receta tiene algunas etiquetas pero no la que corresponde a la restricción de la persona, ¿se considera en conflicto o «no comprobada»? -> Una receta lleva etiquetas de las restricciones que respeta; las define la persona que crea la receta. Una receta sin etiquetas cuenta como «no comprobada» y muestra un aviso neutro de que no se ha comprobado. (round 3)
- ¿Cuándo se muestra el aviso neutro de «no comprobada»? ¿Siempre que la receta no tenga etiquetas, o solo cuando al menos una de las dos personas tiene alguna restricción registrada? -> Una receta sin etiquetas cuenta como «no comprobada» y muestra un aviso neutro de que no se ha comprobado. Un perfil nuevo está vacío, así que no produce avisos. (round 3)
- ¿Qué restricciones de la lista son alergias (aviso estricto, en rojo) y cuáles son dietas (aviso de preferencia, en amarillo)? En particular, ¿sin gluten y sin lactosa son dietas o se tratan como estrictas? -> La alergia a frutos secos y la alergia a mariscos son estrictas (rojo). Vegetariana, vegana, sin gluten y sin lactosa son de preferencia (amarillo). (round 3)

## Out of scope (chosen by the user)

- ¿Entra en el alcance de esta historia la lista de la compra generada desde el menú semanal (#39), o solo el recetario compartido y el menú semanal? (round 1)
- ¿Quién puede modificar las etiquetas de una receta ya creada: solo quien la creó o cualquiera de las dos personas? ¿Qué pasa con las etiquetas y con su presencia en el menú semanal si la receta se edita o se elimina? (round 2)
- Si una persona es vegetariana y la receta solo está etiquetada como vegana (o al revés), ¿la receta se considera adecuada o en conflicto? (round 3)
- Cuando una receta entra en conflicto con las dos personas o con varias restricciones de una misma persona, ¿se muestra un aviso por cada conflicto o uno solo que los reúna? Y si hay a la vez conflictos estrictos (rojo) y de preferencia (amarillo), ¿se muestra solo el más grave o se muestran ambos? (round 3)
- Si no se puede guardar el perfil de restricciones o no se puede calcular el aviso de una receta, ¿qué debe ver la persona y cómo sabe que el aviso no se pudo calcular? (round 3)

## Pending proposals and open questions

None.
