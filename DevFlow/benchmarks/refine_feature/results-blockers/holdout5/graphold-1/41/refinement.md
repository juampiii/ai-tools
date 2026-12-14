# Refinement of #41: Import a recipe from a web page

**Status:** Ready for technical planning
**Round:** 5

## Confirmed decisions

- ¿Quién puede importar una receta: tanto la persona propietaria como su pareja, con los mismos permisos? -> Los dos miembros del hogar (la persona propietaria y su pareja) pueden importar recetas, con los mismos permisos. (round 1)
- ¿Qué debe poder hacer exactamente la persona usuaria al importar? ¿Qué datos de la página se esperan en la receta resultante? -> La persona indica la dirección de una página web con una receta y la app crea una receta con nombre, número de raciones, lista de ingredientes y pasos de preparación. (round 1)
- ¿Cuál es el beneficio buscado con esta funcionalidad? -> El hogar ya no copia recetas de páginas web a mano. (round 1)
- ¿Cómo sabrán la persona usuaria y el negocio que la importación funciona bien? ¿Qué resultado es aceptable? -> El hogar ya no copia recetas de páginas web a mano. (round 1)
- ¿Antes de guardar la receta importada, la persona debe poder revisarla y corregirla, o se guarda directamente tal como se importó? -> Antes de guardar, la persona ve la receta importada y puede corregir cualquier campo; no se añade nada al recetario hasta que la persona confirma. (round 1)
- ¿Qué páginas entran en el alcance? ¿Cualquier página con una receta, o solo algunas webs concretas? ¿Se limita a páginas en español? -> Se pega la dirección de una página web y cada dirección importa exactamente una receta. Si la página no tiene una receta reconocible, se muestra un mensaje que indica que no se encontró ninguna receta y la persona puede crearla a mano. Fuera de alcance en esta historia: importar fotos y vídeos de la página, importar desde fotos, PDFs o publicaciones de redes sociales, y traducir las recetas al español. Editar o eliminar una receta guardada corresponde a la historia hermana #42. (round 1)
- ¿Dónde queda la receta importada? ¿Pasa a ser visible para los dos miembros del hogar, como el resto de recetas? -> La receta importada se guarda en el recetario compartido del hogar y ambas personas la ven. (round 1)
- ¿Qué debe pasar si la dirección ya se importó antes o si ya existe una receta con el mismo nombre en el recetario: se avisa a la persona, se bloquea la importación o se permite sin más? -> Si ya existe una receta con el mismo nombre en el recetario, se avisa a la persona y esta elige entre guardarla como receta nueva o cancelar; las recetas existentes nunca se sobrescriben. (round 2)
- ¿La receta guardada debe conservar la dirección de la página de origen para consultarla después? ¿Qué pasa con la receta del hogar si la página original cambia o desaparece? -> La dirección web original se conserva con la receta para que cualquiera de las dos personas pueda abrir la página de origen más tarde. (round 2)
- ¿Qué mensaje debe ver la persona si la dirección no es válida, la página no se puede abrir o la importación falla por otro motivo, y qué puede hacer entonces? -> Si la página no se puede abrir (dirección incorrecta, página eliminada o sin conexión), se muestra un mensaje indicando que no se pudo acceder a la página y no se guarda nada. Si la página no tiene una receta reconocible, se muestra un mensaje indicando que no se encontró ninguna receta y la persona puede crearla a mano. (round 2)
- ¿Qué debe pasar si la receta importada llega incompleta, por ejemplo sin raciones, sin pasos o con ingredientes sin cantidad? ¿Se puede guardar así o hay datos obligatorios? -> Una línea de ingrediente sin número en la página (como "sal al gusto") se importa sin cantidad. Antes de guardar, la persona ve la receta importada y puede corregir cualquier campo; no se añade nada al recetario hasta que la persona confirma. (round 2)
- Si la página está en un idioma distinto del español, ¿se importa la receta igualmente? -> La receta se importa en el idioma original de la página, sin traducirla. (round 2)
- Si la página contiene varias recetas, ¿qué se importa? -> La persona pega la dirección de una página web y cada dirección importa exactamente una receta. (round 4)
- ¿Cómo sabrá el hogar que la importación funciona bien? Por ejemplo, ¿qué proporción de importaciones debe dar una receta utilizable sin muchas correcciones, o qué resultado concreto da la historia por lograda? -> La historia se da por lograda cuando el hogar ya no copia recetas de páginas web a mano. (round 5)
- Si la página original cambia o desaparece, ¿la receta guardada permanece tal como se importó, sin actualizarse nunca? ¿Se conserva la dirección de origen aunque la página ya no exista? -> La dirección web original se conserva con la receta para que cualquiera de las dos personas pueda abrir la página de origen más tarde. (round 5)
- Si la persona abandona la importación a mitad, sin confirmar, ¿qué pasa con la receta importada? -> Si la persona abandona la importación sin confirmar, no se añade nada al recetario. (round 5)

## Out of scope (chosen by the user)

- ¿Qué datos son obligatorios para poder guardar la receta importada: nombre, raciones, ingredientes, pasos? ¿Se puede guardar con las raciones o los pasos vacíos? (round 5)
- Si la persona pega una dirección que ya importó antes, aunque la receta se haya renombrado, ¿qué debe ocurrir: se avisa, se bloquea o se permite sin más? (round 5)

## Pending proposals and open questions

5. [non-blocking] Si la persona deja la dirección vacía o escribe algo que no tiene formato de dirección web, ¿qué mensaje ve y qué puede hacer?
