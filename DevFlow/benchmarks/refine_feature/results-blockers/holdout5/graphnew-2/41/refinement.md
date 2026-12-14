# Refinement of #41: Import a recipe from a web page

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede importar una receta desde una página web: tanto la persona propietaria como su pareja, o solo una de ellas? -> Ambas personas del hogar pueden importar recetas. (round 1)
- ¿Cómo indica la persona la página de la que quiere importar la receta? Por ejemplo, pegando la dirección de la página o compartiéndola desde el navegador del móvil. -> To import, the user pastes the address of a web page; one address imports exactly one recipe. (round 1)
- ¿Qué datos de la receta debe traer la importación? -> La importación trae el nombre, el número de raciones, la lista de ingredientes (con cantidad y unidad cuando existan) y los pasos de preparación. (round 1)
- Tras importar, ¿la persona revisa y puede corregir la receta antes de guardarla, o la receta se guarda directamente? -> Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. (round 1)
- ¿Qué beneficio busca la persona con esta función? Por ejemplo, ahorrar el trabajo de escribir a mano las recetas que encuentra mientras navega. -> Success is: the household no longer copies recipes from websites by hand. (round 1)
- ¿Cómo sabrán los usuarios que la importación ha funcionado? -> Success is: the household no longer copies recipes from websites by hand. (round 1)
- ¿Qué abarca el alcance? ¿Funciona con cualquier página web o solo con algunos sitios de cocina? ¿Se importa una sola receta por vez? ¿Se admiten páginas en otros idiomas además del español? -> To import, the user pastes the address of a web page; one address imports exactly one recipe. Photos and videos from the page are NOT imported in this story (out of scope), and recipes are not translated into Spanish. Importing from photos, PDFs or social media posts is out of scope; editing or deleting a saved recipe belongs to the sibling story #42. (round 1)
- Si la dirección no es válida, la página no se puede abrir o no se encuentra ninguna receta en ella, ¿qué debe ver la persona y puede entonces crear la receta a mano? -> Si la página no tiene ninguna receta reconocible, la persona ve un mensaje que indica que no se encontró ninguna receta y puede crear la receta a mano. Si la página no se puede abrir (dirección incorrecta, página eliminada o sin conexión), la persona ve un mensaje que indica que no se pudo acceder a la página y no se guarda nada. (round 2)

## Out of scope (chosen by the user)

- Si la página contiene una receta pero faltan datos (por ejemplo, no indica las raciones), ¿se puede guardar una receta incompleta o hay datos obligatorios (nombre, ingredientes, pasos) que deben estar completos antes de confirmar? (round 2)

## Minor open points (they do not block)

- ¿Debe la receta importada guardar un enlace a la página de origen para poder consultarlo después, y la receta guardada queda visible para ambas personas del hogar?
- ¿Qué debe ocurrir si la página contiene varias recetas, o si la receta ya existe en el recetario (se avisa, se permite duplicarla)?

## Pending proposals and open questions

None.
