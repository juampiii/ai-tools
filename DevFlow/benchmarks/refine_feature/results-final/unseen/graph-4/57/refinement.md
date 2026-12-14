# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quién puede registrar y modificar las restricciones alimentarias: cada persona solo las suyas, o cualquiera de los dos puede gestionar las de ambos? -> Cada persona del hogar tiene su propio perfil alimentario y solo puede editar el suyo. (round 1)
- ¿Qué tipos de restricción se pueden registrar y qué información lleva cada una (por ejemplo, alergia o dieta, y qué alimento o criterio concreto)? -> El perfil tiene restricciones elegidas de una lista fija: vegetariano, vegano, sin gluten, sin lactosa, alergia a frutos secos y alergia a marisco. El texto libre queda fuera del alcance. Las alergias son "estrictas" (aviso en rojo) y las dietas son "preferencia" (aviso en amarillo). (round 1)
- ¿Qué significa que una receta esté en conflicto con una restricción y cómo se determina (por ejemplo, por los ingredientes de la receta o porque alguien la marca a mano)? -> Una receta lleva etiquetas con las restricciones que respeta, y las fija quien la crea. Una receta sin etiquetas se considera "no comprobada" y muestra un aviso neutro. Detectar restricciones a partir de los ingredientes queda fuera del alcance; solo cuentan las etiquetas. Hay conflicto cuando la receta se añade al menú semanal y no respeta el perfil de alguna persona. (round 1)
- ¿En qué momento debe verse el aviso: al consultar una receta del recetario compartido, al añadirla al menú semanal, o en ambos? -> El aviso aparece al añadir la receta al menú semanal si entra en conflicto con el perfil de cualquiera de las dos personas, indicando a quién afecta y qué restricción. La receta se puede añadir igualmente, porque el aviso nunca bloquea. La lista de recetas se puede filtrar por "apta para todo el hogar". (round 1)
- ¿Cómo sabrán que la funcionalidad cumple su objetivo? ¿Qué situación concreta debe poder verse (por ejemplo, que al añadir al menú una receta con un ingrediente prohibido para alguien aparezca el aviso indicando a quién afecta)? -> El éxito es que nadie cocine una receta que no puede comer sin haber sido avisado antes. Se comprueba al añadir al menú semanal una receta en conflicto con el perfil de alguna persona: aparece el aviso con el nombre de la persona y la restricción, y la receta se puede añadir igualmente. (round 1)
- ¿Qué alcance tiene la historia? ¿El aviso solo informa o debe impedir usar la receta? ¿Quedan fuera sugerir sustituciones o aplicar las restricciones a la lista de la compra (#39)? -> El aviso solo informa y nunca impide usar la receta. Quedan fuera: detectar restricciones a partir de los ingredientes, y los invitados o comidas con personas ajenas al hogar. La respuesta no menciona explícitamente las sustituciones ni la lista de la compra (#39). (round 1)
- Si una persona cambia su perfil alimentario o se cambian las etiquetas de una receta que ya está en el menú semanal, ¿se vuelve a avisar o el aviso solo se muestra en el momento de añadir la receta? -> When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened; menus already planned are not changed. When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction; the recipe can still be added (the warning never blocks). (round 2)
- ¿Qué se muestra al añadir una receta al menú si una de las personas no tiene ninguna restricción registrada? -> Si una persona no tiene restricciones registradas, no se muestra ningún aviso por ella. (round 2)
- Si cambian las etiquetas de una receta que ya está en el menú semanal, ¿los avisos se recalculan al abrir el menú, igual que con los cambios de perfil, o se mantiene el aviso que había al añadirla? Y cuando una persona cambia su perfil, ¿qué menús se consideran el "menú actual" (que se recalcula) y cuáles "ya planificados" (que conservan sus avisos)? -> When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened; menus already planned are not changed. (round 4)
- Si una receta entra en conflicto con la misma persona por una alergia y por una dieta a la vez, o afecta a las dos personas con distinta gravedad, ¿qué avisos se muestran? ¿Uno por cada restricción y persona, cada uno con su color, o solo el más grave? -> Las alergias son "estrictas" y su aviso se muestra en rojo; las dietas son "preferencia" y su aviso se muestra en amarillo. Al añadir una receta al menú semanal que entra en conflicto con el perfil de cualquiera de las dos personas, se muestra un aviso que nombra a la persona y la restricción. La receta se puede añadir igualmente, ya que el aviso nunca bloquea. (round 5)
- Si una receta no tiene etiquetas y ninguna de las dos personas tiene restricciones registradas, ¿se muestra igualmente el aviso neutro de "no comprobada"? -> Sí. Una receta sin etiquetas cuenta como "no comprobada" y muestra un aviso neutro indicando que no se ha comprobado. Un perfil nuevo está vacío, así que no genera avisos. (round 5)

## Out of scope (chosen by the user)

- ¿Qué beneficio concreto buscan las dos personas con esta funcionalidad? (round 1)
- ¿Quién puede modificar las etiquetas de una receta después de crearla en el recetario compartido: solo quien la creó o cualquiera de los dos? (round 2)
- ¿Cómo se tratan las equivalencias entre restricciones? Por ejemplo, ¿una receta etiquetada como vegana cuenta como apta para vegetariano y sin lactosa, o debe llevar cada etiqueta de forma explícita? (round 2)
- ¿Qué pasa con el perfil alimentario de una persona si deja el hogar? ¿Se conserva, se elimina o se deja de tener en cuenta en los avisos? (round 2)
- ¿Quedan fuera de esta historia sugerir sustituciones de ingredientes y aplicar las restricciones a la lista de la compra (#39)? (round 2)
- Si cambian las etiquetas de una receta que ya está en el menú semanal, ¿los avisos se recalculan al abrir el menú o se mantiene el aviso que había al añadirla? (round 5)
- Cuando una persona cambia su perfil, ¿qué menús cuentan como "menú actual" (se recalculan) y cuáles como "ya planificados" (conservan sus avisos)? Por ejemplo, ¿es el menú de la semana en curso, o también los de semanas futuras? (round 5)

## Pending proposals and open questions

None.
