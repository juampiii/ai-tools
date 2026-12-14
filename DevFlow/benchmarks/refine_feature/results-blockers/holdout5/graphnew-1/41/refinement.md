# Refinement of #41: Import a recipe from a web page

**Status:** Ready for technical planning
**Round:** 1

## Confirmed decisions

- ¿Quién puede importar una receta: tanto la persona titular como su pareja? ¿La receta importada queda disponible para las dos en el hogar? -> Cualquiera de las dos personas del hogar puede importar una receta, y queda disponible para ambas. (round 1)
- ¿Cómo indica la persona la página de la que quiere importar la receta? Por ejemplo, pegando el enlace de la página o compartiéndola desde el navegador del móvil. -> To import, the user pastes the address of a web page; one address imports exactly one recipe. (round 1)
- ¿Qué datos de la receta se deben traer de la página? -> Se importan el nombre, el número de raciones, la lista de ingredientes (nombre, y cantidad y unidad cuando existan) y los pasos de preparación. (round 1)
- ¿Cuál es el beneficio que esperan de la importación? -> Ahorrar el trabajo de escribir a mano las recetas que encuentran mientras navegan por webs de cocina. (round 1)
- ¿Cómo sabrán que la importación ha funcionado? ¿Qué deben ver al terminar? -> Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. Success is: the household no longer copies recipes from websites by hand. (round 1)
- ¿Qué alcance tiene esta historia? ¿Sirve cualquier página web de recetas o solo algunas? ¿Se limita a páginas en español? ¿La persona puede revisar y corregir la receta antes de guardarla, o eso queda para la historia #42 de edición? -> To import, the user pastes the address of a web page; one address imports exactly one recipe. Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. If the page has no recognisable recipe, the user sees a message saying no recipe was found and can create the recipe by hand instead. Photos and videos from the page are NOT imported in this story (out of scope), and recipes are not translated into Spanish. Importing from photos, PDFs or social media posts is out of scope; editing or deleting a saved recipe belongs to the sibling story #42. (round 1)

## Out of scope (chosen by the user)

None.

## Minor open points (they do not block)

- Si la receta importada ya existe en el recetario del hogar (por ejemplo, la misma dirección importada antes), ¿se avisa a la persona, se impide o se permite sin más?
- Si la dirección no es válida o la página no se puede abrir, ¿qué debe ver la persona y qué puede hacer a continuación?
- Si la página solo trae parte de los datos (por ejemplo, sin número de raciones o sin pasos), ¿se puede guardar la receta incompleta o es obligatorio completar esos campos antes de confirmar?

## Pending proposals and open questions

None.
