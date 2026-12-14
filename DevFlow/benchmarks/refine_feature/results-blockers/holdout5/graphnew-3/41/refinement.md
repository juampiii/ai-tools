# Refinement of #41: Import a recipe from a web page

**Status:** Ready for technical planning
**Round:** 1

## Confirmed decisions

- ¿Quién puede importar una receta desde una página web: cualquiera de las dos personas del hogar (la persona titular y su pareja), o solo la titular? -> Las dos personas del hogar pueden importar recetas. (round 1)
- ¿Qué obtiene la persona al importar? ¿Se crea una receta en el recetario del hogar con nombre, número de raciones, lista de ingredientes y pasos de preparación? -> Cualquiera de las dos personas del hogar puede importar una receta, y la receta importada va al recetario compartido que ven ambas. El nombre, las raciones, los ingredientes y los pasos se toman de la página. Los ingredientes conservan la cantidad y la unidad tal como aparecen, sin conversión. Antes de guardar, la persona ve la receta importada y puede corregir cualquier campo; no se añade nada al recetario hasta que confirma. Un ingrediente sin número en la página (por ejemplo, "sal al gusto") se importa sin cantidad. (round 1)
- ¿La persona puede revisar y corregir la receta antes de guardarla, o se guarda directamente tal como se ha leído de la página? -> La persona puede revisar y corregir cualquier campo de la receta antes de guardarla. No se añade nada al recetario hasta que confirma. (round 1)
- ¿Qué beneficio concreto busca la persona con esta funcionalidad? -> Guardar en el recetario una receta que encuentra mientras navega por una web de cocina, sin tener que escribirla a mano. (round 1)
- ¿Cómo sabrán las personas usuarias que la importación ha funcionado? ¿Qué debe verse en la receta importada para darla por buena (por ejemplo, que estén completos el nombre, las raciones, los ingredientes y los pasos)? -> Se considera correcta una importación cuando el nombre, las raciones, los ingredientes y los pasos se han tomado de la página, con las cantidades y unidades tal como aparecen, sin conversión. Antes de guardar, la persona ve la receta y la confirma. Si la página no tiene una receta reconocible, la persona ve un mensaje que indica que no se ha encontrado ninguna receta y puede crearla a mano. Si la página no se puede abrir (dirección incorrecta, página eliminada o sin conexión), la persona ve un mensaje que indica que no se pudo acceder a la página y no se guarda nada. (round 1)
- ¿Cuál es el alcance de la importación? ¿Vale cualquier página web de recetas o solo algunas, y deben admitirse páginas en otros idiomas además del español? ¿Debe guardarse también el enlace de la página original? -> Para importar, la persona pega la dirección de una página web; una dirección importa exactamente una receta. Se guarda con la receta la dirección web original, para que cualquiera de las dos personas pueda abrir la página de origen después. Si la página no tiene una receta reconocible, se muestra un mensaje que indica que no se ha encontrado ninguna receta y puede crearla a mano. Fuera de alcance en esta historia: importar fotos o vídeos de la página, traducir recetas al español, e importar desde fotos, PDF o publicaciones de redes sociales. La edición o eliminación de una receta guardada corresponde a la historia hermana #42. (round 1)

## Out of scope (chosen by the user)

None.

## Minor open points (they do not block)

- Si la persona abandona la importación sin confirmar, o importa una página que ya importó antes (misma dirección), ¿qué debe pasar: se descarta sin guardar nada, y se permite o se avisa de la receta duplicada?
- Si la página tiene recetas incompletas (por ejemplo, sin raciones o sin pasos) o varias recetas, ¿qué debe ver la persona: se importa lo que haya y se deja el resto vacío para completar antes de guardar?

## Pending proposals and open questions

None.
