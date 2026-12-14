# Refinement of #41: Import a recipe from a web page

**Status:** Ready for technical planning
**Round:** 6

## Confirmed decisions

- ¿Quién puede importar una receta: solo la persona titular del hogar o también su pareja? -> Tanto la persona titular como su pareja pueden importar recetas, y la receta importada queda en el recetario compartido del hogar. (round 1)
- ¿Qué hace exactamente la persona para importar: indica la dirección de una página web concreta, o hay otra forma de partir de la página que está viendo? -> La persona indica la dirección de una página web con una receta y la aplicación crea una receta con nombre, raciones, ingredientes y pasos tomados de esa página. (round 1)
- ¿Qué beneficio buscan las personas usuarias con esta función? -> Success is: the household no longer copies recipes from websites by hand. (round 1)
- ¿Cómo sabrán que la importación ha funcionado bien? ¿Qué debe verse en la receta resultante para darla por correcta? -> The name, servings, ingredients and preparation steps are taken from the page; ingredients keep their quantity and unit exactly as written, nothing is converted. Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. (round 1)
- ¿La receta importada se guarda directamente o la persona la revisa y puede corregirla antes de guardarla? -> Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. (round 1)
- ¿Qué queda fuera del alcance de esta historia? Por ejemplo: importar varias recetas a la vez, importar desde una foto o un documento, o importar desde una aplicación. -> Photos and videos from the page are NOT imported in this story (out of scope). Importing from photos, PDFs or social media posts is out of scope. Editing or deleting a saved recipe belongs to the sibling story #42. (round 1)
- ¿Con qué páginas web debe funcionar la importación: con cualquier web de cocina o solo con algunas concretas? ¿Deben incluirse páginas que no estén en español? -> La importación se hace pegando la dirección de una página web, y cada dirección importa exactamente una receta. Si la página no contiene una receta reconocible, se muestra un mensaje de que no se ha encontrado ninguna receta y la persona puede crear la receta a mano. Las recetas no se traducen al español. (round 2)
- ¿La receta guardada conserva el enlace a la página original? Y si la página cambia o desaparece después, ¿la receta guardada se mantiene tal cual? -> La dirección web original se guarda con la receta para que cualquiera de las dos personas pueda abrir la página de origen más tarde. (round 3)
- Si la dirección no es válida o la página no se puede abrir o leer (distinto de que no contenga receta), ¿qué mensaje debe ver la persona? ¿Puede reintentar o crear la receta a mano? -> Si no se puede abrir la página (dirección errónea, página eliminada o sin conexión), se muestra un mensaje de que no se ha podido acceder a la página y no se guarda nada. (round 3)
- Si la misma dirección ya se importó antes y la receta existe en el recetario, ¿se avisa a la persona, se permite igualmente o se impide? -> Si en el recetario ya existe una receta con el mismo nombre, se avisa a la persona y esta elige entre guardarla como receta nueva o cancelar; nunca se sobrescriben las recetas existentes. (round 3)
- Si la página contiene una receta incompleta (por ejemplo, sin raciones o sin pasos), ¿qué se muestra en esos campos y puede la persona completarlos antes de guardar? -> Antes de guardar, la persona ve la receta importada y puede corregir cualquier campo; no se añade nada al recetario hasta que la persona confirma. (round 4)
- Una vez guardada la receta importada, ¿se mantiene tal cual aunque la página original cambie o desaparezca? ¿Y el enlace a la página original se conserva igualmente aunque la página ya no exista? -> La dirección web original se guarda con la receta para que cualquiera de las dos personas pueda abrir la página de origen más tarde. (round 5)
- Si la persona abandona la importación antes de confirmar (por ejemplo, pulsa cancelar o cierra la aplicación), ¿se descarta todo lo importado y no se añade nada al recetario? -> Si la persona abandona la importación antes de confirmar, se descarta todo lo importado y no se añade nada al recetario. (round 6)
- Una vez guardada la receta importada, ¿es una copia independiente de la página, de modo que si la página cambia o desaparece la receta se mantiene tal cual y el enlace original se conserva? -> The name, servings, ingredients and preparation steps are taken from the page; ingredients keep their quantity and unit exactly as written, nothing is converted. Before saving, the user sees the imported recipe and can correct any field; nothing is added to the recipe book until the user confirms. The original web address is kept with the recipe so either person can open the source page later. (round 6)

## Out of scope (chosen by the user)

- Cuando la página contiene una receta incompleta (sin raciones, sin pasos o con ingredientes que no se han podido leer), ¿se dejan esos campos vacíos y se permite guardar así, o hay campos obligatorios (nombre, raciones, ingredientes, pasos) que la persona debe completar antes de confirmar? (round 6)
- Si la página contiene varias recetas, ¿cuál se importa? (round 6)

## Pending proposals and open questions

None.
