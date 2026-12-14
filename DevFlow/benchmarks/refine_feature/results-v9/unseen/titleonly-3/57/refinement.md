# Refinement of #57: Record dietary restrictions per person and warn about conflicting recipes

**Status:** Needs refinement
**Round:** 5

## Confirmed decisions

- ¿Quiénes son los actores que intervienen y qué rol tiene cada uno? Por ejemplo: quién registra las restricciones (la propia persona, un responsable del hogar o grupo, un administrador) y quién consulta las recetas. -> Cada persona del hogar tiene su propio perfil alimentario y solo edita el suyo. Al añadir una receta al menú semanal que entre en conflicto con el perfil de cualquiera de las personas, el usuario ve un aviso que nombra a la persona y la restricción; la receta puede añadirse igualmente (el aviso nunca bloquea). (round 1)
- ¿Qué puede hacer exactamente cada actor con las restricciones alimentarias de una persona: registrarlas, modificarlas, eliminarlas, consultarlas? -> Cada persona del hogar tiene su propio perfil alimentario y solo puede editar el suyo. (round 1)
- ¿Qué tipos de restricciones deben poder registrarse (alergias, intolerancias, dietas por motivos religiosos o éticos, preferencias personales) y cuáles quedan fuera? -> El perfil tiene restricciones elegidas de una lista fija: vegetariano, vegano, sin gluten, sin lactosa, alergia a frutos secos y alergia a marisco. El texto libre queda fuera del alcance. Las alergias son "estrictas" (aviso en rojo) y las dietas son "preferencia" (aviso en amarillo). (round 1)
- ¿Cuál es el beneficio buscado para el usuario con este aviso (por ejemplo, evitar riesgos de salud o ahorrar tiempo al elegir recetas)? -> Éxito: nadie cocina una receta que no puede comer sin haber sido avisado antes. (round 1)
- ¿Cómo sabremos que la funcionalidad funciona correctamente? ¿Qué resultado concreto debe ver el usuario (por ejemplo, que al ver o elegir una receta se indique qué restricción de qué persona entra en conflicto)? -> Al añadir una receta al menú semanal que entre en conflicto con el perfil de cualquiera de las personas, el usuario ve un aviso que nombra a la persona y la restricción; la receta puede añadirse igualmente (el aviso nunca bloquea). Éxito: nadie cocina una receta que no puede comer sin haber sido avisado antes. (round 1)
- ¿Cuál es el alcance? ¿El aviso se muestra solo al consultar una receta, o también al planificar comidas o al elegir para varias personas a la vez? ¿Qué queda fuera de esta historia? -> Al añadir una receta al menú semanal que entre en conflicto con el perfil de cualquiera de las personas, el usuario ve un aviso que nombra a la persona y la restricción; la receta puede añadirse igualmente (el aviso nunca bloquea). La lista de recetas se puede filtrar por "apta para todo el hogar". Invitados y comidas con personas ajenas al hogar quedan fuera del alcance. (round 1)
- ¿Cómo se determina que una receta entra en conflicto con una restricción (según los ingredientes declarados, etiquetas de la receta u otro criterio) y el aviso impide o solo advierte sobre el uso de la receta? -> Una receta lleva etiquetas de las restricciones que respeta; las establece la persona que crea la receta. Una receta sin etiquetas cuenta como "no comprobada" y muestra un aviso neutro de que no fue comprobada. Al añadir una receta al menú semanal que entre en conflicto con el perfil de cualquiera de las personas, el usuario ve un aviso que nombra a la persona y la restricción; la receta puede añadirse igualmente (el aviso nunca bloquea). Detectar restricciones a partir de los ingredientes queda fuera del alcance; solo cuentan las etiquetas. (round 1)
- ¿Quién etiqueta las recetas que ya existen y quién puede cambiar las etiquetas de una receta después de crearla? -> Una receta lleva etiquetas de las restricciones que respeta; las establece la persona que crea la receta. (round 2)
- Si una persona cambia su perfil, o se cambian las etiquetas de una receta que ya está en el menú semanal, ¿se actualizan los avisos de esa receta? ¿Qué pasa con los avisos cuando una persona se incorpora al hogar? -> Un perfil nuevo está vacío, por lo que no produce avisos. Cuando un perfil cambia, los avisos del menú actual se recalculan la próxima vez que se abra el menú; los menús ya planificados no se modifican. (round 2)
- Cuando una receta entra en conflicto con varias personas o varias restricciones a la vez, ¿los avisos se muestran agrupados o por separado? ¿Cuál tiene prioridad entre rojo y amarillo? ¿Qué se muestra si una receta sin etiquetas se añade y hay personas con alergias, o si una receta solo tiene algunas etiquetas? -> Una receta sin etiquetas muestra el aviso neutro de que no fue comprobada. (round 2)
- ¿Qué ve el usuario si falla el guardado del perfil o si no se puede comprobar una receta al añadirla al menú? ¿Qué ocurre si una persona intenta editar el perfil de otra? -> Una persona no puede editar el perfil de otra; solo edita el suyo. (round 2)

## Out of scope (chosen by the user)

- ¿Puede cada persona del hogar ver el perfil alimentario de las demás, o solo ve el suyo y los avisos que nombran a otras personas? (round 2)
- ¿Cuándo se considera una receta "apta para todo el hogar" en el filtro de la lista? ¿Entran las recetas sin etiquetas o etiquetadas solo con algunas restricciones? (round 2)
- Si una persona sale del hogar o se elimina su perfil, ¿qué pasa con sus restricciones y con los avisos que la nombran? Si cambia quien creó la receta, ¿quién mantiene las etiquetas? (round 2)
- ¿Una persona puede tener varias restricciones a la vez en su perfil? ¿Alguna restricción de la lista implica otras (por ejemplo, vegano implica vegetariano y sin lactosa), o cada una se trata de forma independiente? (round 5)

## Pending proposals and open questions

None.
