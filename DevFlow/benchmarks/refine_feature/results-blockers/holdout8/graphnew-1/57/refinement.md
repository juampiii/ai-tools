# Refinement of #57: Download and delete my data when I leave the app

**Status:** Ready for technical planning
**Round:** 1

## Confirmed decisions

- ¿Quién puede descargar y eliminar sus datos al dejar la app: solo la persona titular del hogar, solo la pareja, o ambas? -> Solo la persona que se va puede descargar y eliminar sus propios datos; nadie más del hogar puede hacerlo por ella. (round 1)
- ¿Qué significa «dejar la app»: dejar el hogar compartido, cerrar la cuenta personal, o ambas cosas? -> Dejar la app significa dejar el hogar compartido y eliminar los datos personales de la cuenta. Si la persona titular se va y la pareja se queda, la pareja pasa a ser la titular del hogar automáticamente. Si la última persona del hogar elimina sus datos, se eliminan también el hogar completo y todo lo que contiene. La persona que queda recibe un aviso de que la otra ha dejado el hogar la próxima vez que abre la app. (round 1)
- ¿Qué datos se consideran «mis datos» y deben poder descargarse y eliminarse (por ejemplo, recetas, menús semanales, listas de compras, datos personales de la cuenta)? -> Los datos son el perfil de la persona, las recetas que creó y los menús que planificó. La descarga se entrega en un archivo que se puede abrir y leer sin la app. Las recetas creadas por la persona que se va permanecen en el recetario compartido del hogar, pero ya no muestran quién las creó. Los menús y la lista de la compra del hogar no se eliminan cuando una persona se va. (round 1)
- ¿Qué beneficio busca la persona usuaria con esto (por ejemplo, llevarse sus recetas a otro lugar, tener control sobre su información personal, o ambos)? -> Llevarse sus datos y tener la certeza de que han desaparecido de la app, sin perjudicar lo que sigue usando la otra persona. (round 1)
- ¿Cómo sabrá la persona usuaria que funcionó? Por ejemplo, ¿qué debe poder hacer con lo descargado y qué debe ver o recibir para saber que sus datos fueron eliminados? -> La persona recibe un archivo descargable y legible sin la app con su perfil, sus recetas y sus menús. Antes de eliminar, la app le pide confirmar escribiendo su correo electrónico; si no coincide, no se elimina nada y se muestra un mensaje de error. La eliminación es permanente e irreversible, y la app lo advierte antes de que la persona confirme. (round 1)
- ¿Esta historia incluye tanto la descarga como la eliminación, o alguna de las dos queda fuera del alcance? -> La historia incluye tanto la descarga como la eliminación de los datos de la persona que se va. Quedan fuera del alcance eliminar un hogar mientras ambas personas siguen en él y recuperar una cuenta después de eliminarla. (round 1)

## Out of scope (chosen by the user)

None.

## Minor open points (they do not block)

- Si la descarga o la eliminación falla por un problema inesperado, ¿qué debe ver la persona y se conserva su cuenta intacta para poder reintentarlo?
- ¿Qué debe pasar si ambas personas del hogar deciden irse a la vez, o si la persona elimina sus datos sin haber descargado el archivo antes?

## Pending proposals and open questions

None.
