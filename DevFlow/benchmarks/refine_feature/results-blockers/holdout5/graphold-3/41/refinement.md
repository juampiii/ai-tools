# Refinement of #41: Import a recipe from a web page

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Quién puede importar una receta desde una página web: solo la persona titular del hogar, o también su pareja? -> Tanto la persona titular como su pareja pueden importar recetas, y la receta importada queda en el recetario compartido del hogar. (round 1)
- ¿Qué hace exactamente la persona usuaria al importar? Por ejemplo, ¿indica la dirección de una página y obtiene una receta ya rellenada, o comparte la página desde el navegador del móvil hacia la aplicación? -> To import, the user pastes the address of a web page; one address imports exactly one recipe. Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. (round 1)
- ¿Qué datos de la receta debe traer la importación? -> La importación trae el nombre, el número de raciones, la lista de ingredientes (con cantidad y unidad cuando existan) y los pasos de preparación. (round 1)
- ¿Qué beneficio busca la persona usuaria con esta función? -> Guardar en el recetario una receta que encontró navegando, sin tener que reescribirla a mano. (round 1)
- ¿Cómo sabrán la persona titular y su pareja que la importación funciona? ¿Qué resultado concreto consideran aceptable? -> Success is: the household no longer copies recipes from websites by hand. (round 1)
- ¿Antes de guardar la receta importada, la persona usuaria puede revisarla y corregirla, o se guarda directamente tal como llega? ¿Corregirla después queda cubierto por «Editar y eliminar recetas» (#42)? -> Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. Importing from photos, PDFs or social media posts is out of scope; editing or deleting a saved recipe belongs to the sibling story #42. (round 1)
- ¿Qué páginas entran en el alcance? ¿Cualquier web de cocina, o solo algunas? ¿Solo en español, o también en otros idiomas? -> To import, the user pastes the address of a web page; one address imports exactly one recipe. If the page has no recognisable recipe, the user sees a message saying no recipe was found and can create the recipe by hand instead. Photos and videos from the page are NOT imported in this story (out of scope), and recipes are not translated into Spanish. Importing from photos, PDFs or social media posts is out of scope; editing or deleting a saved recipe belongs to the sibling story #42. (round 1)
- Si la receta que se quiere importar ya existe en el recetario del hogar (misma dirección de página o mismo nombre), ¿qué debe ocurrir: se avisa y se deja decidir, se bloquea la importación o se permite duplicarla sin más? -> Si ya existe una receta con el mismo nombre en el recetario, se avisa a la persona usuaria y esta elige entre guardarla como receta nueva o cancelar; las recetas existentes nunca se sobrescriben. (round 2)

## Out of scope (chosen by the user)

- Si la página trae datos incompletos (por ejemplo, sin número de raciones o sin pasos de preparación), ¿se puede guardar la receta así o hay datos obligatorios que deban completarse antes de confirmar? ¿Cuáles serían obligatorios? (round 3)

## Pending proposals and open questions

None.
