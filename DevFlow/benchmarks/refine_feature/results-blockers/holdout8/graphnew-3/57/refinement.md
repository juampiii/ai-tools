# Refinement of #57: Download and delete my data when I leave the app

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quién puede usar esta función: solo la persona propietaria del hogar, solo la pareja, o ambas? ¿Tienen el mismo derecho a descargar y borrar sus datos? -> Solo la persona que se marcha puede descargar o borrar sus propios datos; nadie más del hogar puede hacerlo por ella. (round 1)
- ¿Qué datos se consideran "mis datos" y deben poder descargarse y borrarse: los datos personales de la cuenta, las recetas, el menú semanal, la lista de compra? ¿Cómo se tratan los datos que son compartidos con la otra persona del hogar? -> La descarga contiene el perfil de la persona, las recetas que creó y los menús que planificó, en un archivo que se puede abrir y leer sin la app. Las recetas que creó la persona que se marcha permanecen en el recetario compartido del hogar, pero ya no muestran quién las creó. Los menús y la lista de la compra del hogar no se borran cuando una persona se marcha. (round 1)
- ¿Qué beneficio busca la persona usuaria con esto (por ejemplo, llevarse sus recetas a otro sitio, o tener la seguridad de que no queda nada suyo)? ¿Hay alguna obligación legal o de negocio detrás? -> El éxito consiste en que la persona que se marcha pueda llevarse sus datos y tener la seguridad de que han desaparecido de la app, sin perjudicar lo que sigue usando la otra persona. (round 1)
- ¿Cómo sabrá la persona que la descarga y el borrado han funcionado? ¿Qué debe ver o recibir para dar la salida por completada? -> El éxito consiste en que la persona que se marcha pueda llevarse sus datos y tener la seguridad de que han desaparecido de la app, sin perjudicar lo que sigue usando la otra persona. La descarga contiene el perfil de la persona, las recetas que creó y los menús que planificó, en un archivo que se puede abrir y leer sin la app. Antes del borrado, la app pide confirmar escribiendo el correo electrónico; si no coincide, no se borra nada y se muestra un mensaje de error. El borrado es permanente e irreversible, y la app lo advierte antes de que la persona confirme. (round 1)
- ¿Qué entra en el alcance de esta historia? ¿Incluye la descarga y el borrado, o solo uno de los dos? ¿Incluye salir del hogar o dar de baja la cuenta completa? ¿Queda fuera la invitación de la pareja (#58) y la gestión de la lista (#40)? -> Fuera del alcance de esta historia: eliminar un hogar mientras ambas personas siguen en él, y recuperar una cuenta después de su eliminación. (round 1)
- ¿En qué formato debe poder leer la persona sus datos descargados, por ejemplo un documento que pueda abrir sin la app? ¿Debe incluir los ingredientes sin cantidad ni unidad, como "sal al gusto"? -> La descarga contiene el perfil de la persona, las recetas que creó y los menús que planificó, en un archivo que se puede abrir y leer sin la app. (round 1)
- ¿Puede la persona propietaria marcharse y borrar sus datos mientras su pareja sigue en el hogar, o solo si queda alguien más? ¿Y qué ocurre con el hogar y su propiedad si quien se marcha es la propietaria y queda la pareja? -> Si la persona propietaria se marcha y su pareja se queda, la pareja pasa a ser automáticamente la propietaria del hogar. (round 2)
- ¿Hay algún límite en el número o la frecuencia de las descargas de datos? -> Una persona puede solicitar la descarga como máximo una vez al día; una segunda solicitud el mismo día muestra un mensaje que le indica que lo intente de nuevo mañana. (round 2)

## Out of scope (chosen by the user)

- Al borrar, ¿qué ocurre exactamente con la cuenta y la pertenencia al hogar: se elimina la cuenta, la persona sale del hogar y se cierra su sesión? ¿Se borra al instante o tras un plazo? (round 2)
- ¿Cuál es el recorrido de la persona que se marcha? ¿Desde dónde inicia la descarga y el borrado de sus datos, y debe descargar sus datos antes de borrar (se le ofrece o es obligatorio)? (round 3)

## Pending proposals and open questions

1. [blocking] Los menús que planificó la persona que se marcha permanecen en el hogar: ¿siguen mostrando quién los planificó o dejan de mostrar su autoría, como ocurre con las recetas? Proposal, pending confirmation: Los menús que planificó la persona que se marcha permanecen en el hogar y dejan de mostrar quién los planificó, igual que las recetas.
2. [blocking] Al borrar sus datos, ¿se elimina de la app el perfil personal de la persona que se marcha (nombre y correo electrónico), de modo que nadie del hogar pueda volver a verlo? Proposal, pending confirmation: Al borrar sus datos, el perfil personal (nombre y correo electrónico) se elimina de la app y nadie del hogar puede volver a verlo.
