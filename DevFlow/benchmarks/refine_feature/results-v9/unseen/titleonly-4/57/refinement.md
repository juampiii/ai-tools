# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quiénes son los actores que usarán esta función y qué rol tiene cada uno? Por ejemplo, quién registra las restricciones, quién consulta los avisos y quién elige o planifica las recetas. -> Cada persona del hogar tiene su propio perfil de dieta y solo ella puede editarlo. Una receta lleva etiquetas con las restricciones que respeta, y las asigna quien crea la receta. Al añadir una receta al menú semanal, si entra en conflicto con el perfil de cualquiera de las dos personas, el usuario ve un aviso que indica la persona y la restricción. La receta se puede añadir igualmente; el aviso nunca bloquea. (round 1)
- ¿Quiénes son las «personas» a las que se asocian las restricciones? Por ejemplo, el propio usuario, miembros de su hogar, invitados, clientes o pacientes. -> Las personas son los miembros del hogar. Cada una tiene su propio perfil de dieta y solo puede editar el suyo. Al añadir una receta al menú semanal, si entra en conflicto con el perfil de cualquiera de las dos personas, el usuario ve un aviso que indica la persona y la restricción; la receta se puede añadir igualmente. Los invitados y las comidas con personas ajenas al hogar quedan fuera del alcance. (round 1)
- ¿Qué tipos de restricción se pueden registrar? Por ejemplo, alergias, intolerancias, dietas (vegetariana, halal, sin gluten) o preferencias personales. ¿Se distingue su gravedad? -> El perfil tiene restricciones elegidas de una lista fija: vegetariana, vegana, sin gluten, sin lactosa, alergia a frutos secos y alergia a marisco. El texto libre queda fuera del alcance. Las alergias son estrictas (el aviso se muestra en rojo) y las dietas son preferencias (el aviso se muestra en amarillo). (round 1)
- ¿En qué momento y a quién se debe avisar de que una receta entra en conflicto con las restricciones de una persona? Por ejemplo, al ver la receta, al añadirla a un menú o al elegirla para un grupo de personas. -> El aviso aparece al añadir una receta al menú semanal si entra en conflicto con el perfil de cualquiera de las dos personas, indicando la persona y la restricción; la receta se puede añadir igualmente. Cuando cambia un perfil, los avisos del menú actual se recalculan la próxima vez que se abre el menú; los menús ya planificados no cambian. (round 1)
- ¿Qué beneficio concreto se busca con esta función? Por ejemplo, evitar riesgos de salud, ahorrar tiempo al planificar o cumplir con las necesidades de cada comensal. -> El éxito es que nadie cocine una receta que no puede comer sin haber sido avisado antes. (round 1)
- ¿Cómo sabremos desde negocio que la función funciona bien? ¿Qué resultado concreto debe poder comprobarse? -> El éxito es que nadie cocine una receta que no puede comer sin haber sido avisado antes. (round 1)
- ¿Qué queda dentro y qué fuera del alcance de esta primera versión? Por ejemplo, si el aviso solo informa o también impide usar la receta, y si se sugieren alternativas. -> Dentro del alcance: el perfil tiene restricciones de una lista fija (vegetariana, vegana, sin gluten, sin lactosa, alergia a frutos secos y alergia a marisco). Al añadir una receta al menú semanal, si entra en conflicto con el perfil de cualquiera de las dos personas, el usuario ve un aviso que indica la persona y la restricción; el aviso solo informa y la receta se puede añadir igualmente. Fuera del alcance: el texto libre, detectar restricciones a partir de los ingredientes (solo cuentan las etiquetas), y los invitados o comidas con personas ajenas al hogar. (round 1)
- ¿Qué debe ver el usuario si la receta no tiene ninguna etiqueta, de modo que no se sabe si respeta las restricciones? ¿Y si una persona no ha rellenado su perfil? -> Una receta sin etiquetas cuenta como «no comprobada» y muestra un aviso neutro indicando que no se ha comprobado. Un perfil nuevo está vacío, por lo que no genera avisos. (round 2)
- Si una receta entra en conflicto con las dos personas a la vez, ¿qué avisos ve el usuario? -> Se muestra un aviso por cada persona y restricción en conflicto, cada uno con su color según sea alergia o dieta. (round 2)

## Out of scope (chosen by the user)

- ¿Puede quien creó la receta modificar sus etiquetas después de crearla? Si cambian las etiquetas de una receta que ya está en el menú, ¿se recalculan sus avisos? (round 2)
- Si una persona deja el hogar, ¿qué pasa con su perfil de dieta y con los avisos de los menús donde aparecía? ¿Y si se elimina una receta, qué pasa con sus etiquetas y con los avisos de los menús donde estaba? (round 2)
- ¿Cuándo se considera que una receta entra en conflicto con una persona? Por ejemplo, si una persona vegana tiene una receta etiquetada solo como «vegetariana», ¿hay conflicto? ¿Y si una persona sin gluten tiene una receta que no lleva la etiqueta «sin gluten»? ¿Y si una persona tiene varias restricciones y la receta cumple solo algunas? (round 4)
- ¿Qué es el «menú actual», cuyos avisos se recalculan al abrirlo tras cambiar un perfil, y qué son los «menús ya planificados», que no cambian? ¿Cuál es la diferencia entre ambos (por ejemplo, la semana en curso frente a semanas futuras o pasadas)? (round 4)

## Pending proposals and open questions

None.
