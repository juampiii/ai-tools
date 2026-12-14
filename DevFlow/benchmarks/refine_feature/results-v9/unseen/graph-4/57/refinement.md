# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede registrar y modificar las restricciones de cada persona: cada una solo las suyas, o cualquiera de las dos puede editar las de ambas? -> Cada persona del hogar tiene su propio perfil de restricciones alimentarias y solo puede editar el suyo. (round 1)
- ¿Qué tipos de restricción se deben poder registrar y con qué nivel de detalle (por ejemplo alergia a un alimento concreto, dieta como vegetariana o sin gluten, o un texto libre)? -> El perfil admite restricciones de una lista fija: vegetariano, vegano, sin gluten, sin lactosa, alergia a frutos secos y alergia a marisco. El texto libre queda fuera del alcance. Las alergias son estrictas (aviso en rojo) y las dietas son preferencias (aviso en amarillo). (round 1)
- ¿Qué beneficio concreto buscan con esto y cómo sabrán que funciona? Por ejemplo, que no se planifique por error una receta que una de las dos personas no puede comer. -> El éxito es que nadie cocine una receta que no puede comer sin haber sido avisado antes. (round 1)
- ¿En qué momento debe aparecer el aviso: al consultar una receta del recetario, al añadirla al menú semanal, o en ambos casos? -> El aviso aparece al añadir una receta al menú semanal si entra en conflicto con el perfil de alguna de las dos personas. Indica la persona y la restricción. El aviso nunca bloquea: la receta se puede añadir igualmente. La lista de recetas se puede filtrar por "apta para todo el hogar". (round 1)
- ¿Qué información de una receta se usa para decidir que entra en conflicto con una restricción (por ejemplo sus ingredientes, o etiquetas que ponen las personas)? -> Cada receta lleva etiquetas de las restricciones que respeta, que establece la persona que crea la receta. Una receta sin etiquetas se considera "no comprobada" y muestra un aviso neutro. La detección de restricciones a partir de los ingredientes queda fuera del alcance: solo cuentan las etiquetas. (round 1)
- ¿Qué entra en el alcance? Por ejemplo, ¿el aviso solo informa y deja añadir la receta de todos modos, o debe impedirlo? ¿Y la lista de la compra (#39) queda fuera? -> El aviso solo informa y no impide añadir la receta al menú semanal. La detección de restricciones a partir de los ingredientes queda fuera del alcance: solo cuentan las etiquetas. Los invitados y las comidas con personas ajenas al hogar quedan fuera del alcance. (round 1)
- Si una persona cambia o elimina una restricción, ¿qué pasa con las recetas ya incluidas en el menú semanal? ¿Se avisa de los nuevos conflictos? -> Al cambiar un perfil, los avisos del menú actual se recalculan la próxima vez que se abre el menú. Los menús ya planificados no se modifican. (round 1)
- Cuando una receta entra en conflicto con las dos personas a la vez, o con una alergia y una dieta de la misma persona, ¿qué avisos y qué colores se muestran? -> Se muestra un aviso por cada persona y restricción en conflicto, cada uno con su color: rojo si es alergia y amarillo si es dieta. (round 2)
- ¿Debe la lista de la compra (#39) o la consulta del recetario mostrar algún aviso de restricciones, o queda explícitamente fuera de esta historia? -> El aviso solo aparece al añadir una receta al menú semanal; la lista de la compra y la consulta del recetario no muestran avisos de restricciones. El recetario solo ofrece el filtro «apta para todo el hogar». (round 3)
- ¿La creación de recetas y el etiquetado por quien las crea forman parte de esta historia o de la del recetario compartido? -> Cada receta lleva etiquetas de las restricciones que respeta, y las establece la persona que crea la receta. (round 3)
- ¿Puede una persona marcar varias restricciones a la vez en su perfil? -> Cada persona puede marcar varias restricciones a la vez de la lista fija, por ejemplo una alergia y una dieta. (round 6)
- Si ninguna de las dos personas tiene restricciones registradas, ¿se sigue mostrando el aviso neutro de «no comprobada» en las recetas sin etiquetas? -> Una receta sin etiquetas cuenta como «no comprobada» y muestra el aviso neutro. Un perfil nuevo está vacío, por lo que no genera avisos de conflicto. (round 6)

## Out of scope (chosen by the user)

- ¿Quién puede cambiar las etiquetas de una receta después de crearla: solo quien la creó o cualquiera de las dos personas? (round 2)
- Si se cambian las etiquetas de una receta que ya está en el menú semanal, ¿se recalcula su aviso? (round 5)

## Pending proposals and open questions

1. [blocking] ¿Cuándo se considera que una receta entra en conflicto con una persona? Por ejemplo, si una persona es vegetariana y la receta solo lleva la etiqueta «sin gluten», ¿se avisa como conflicto o como «no comprobada»? ¿Una receta «vegana» cuenta como apta para una persona vegetariana y para una «sin lactosa»?
3. [blocking] ¿Qué diferencia hay entre el «menú actual», cuyos avisos se recalculan al cambiar un perfil, y los «menús ya planificados», que no se modifican? ¿Qué semanas o menús entran en cada caso?
