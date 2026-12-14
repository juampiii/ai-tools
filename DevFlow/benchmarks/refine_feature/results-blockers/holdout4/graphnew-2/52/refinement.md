# Refinement of #52: Send a recipe to someone outside the household

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede enviar una receta: solo el titular del hogar, o también su pareja? -> Cualquier persona del hogar puede enviar cualquier receta del recetario compartido: el titular del hogar o su pareja. (round 1)
- ¿Quién es el destinatario: cualquier persona, tenga o no la app, o solo personas que ya usan la app? ¿Cómo se la hace llegar el remitente (por ejemplo, con las aplicaciones de mensajería de su móvil)? -> La receta se envía como un enlace que quien envía elige cómo compartir (por ejemplo, por una aplicación de mensajería o por correo electrónico). La persona destinataria no necesita cuenta ni la app para ver la receta. (round 1)
- ¿Qué recibe exactamente la persona destinataria: la receta completa (título, ingredientes, pasos y foto si la tiene) o solo una parte? -> La persona destinataria recibe una copia de solo lectura con título, ingredientes, pasos y foto (si la tiene). No puede editarla ni ver nada más del hogar. Las notas privadas del hogar nunca se incluyen en lo que se envía. (round 1)
- ¿Qué beneficio busca el remitente al enviar una receta fuera del hogar? -> Compartir una receta con familia o amistades sin tener que copiarla a mano. (round 1)
- ¿Cómo sabremos que la función funciona: qué debe poder hacer el remitente y qué debe ver el destinatario para darla por buena? -> La función funciona si el hogar puede compartir una receta con familia o amistades sin copiarla a mano: cualquier persona del hogar puede enviar cualquier receta del recetario compartido mediante un enlace que elige cómo compartir (por ejemplo, por mensajería o correo), y la persona destinataria ve una copia de solo lectura con título, ingredientes, pasos y foto, sin poder editarla ni ver nada más del hogar. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? Por ejemplo: ¿la persona destinataria puede guardar la receta en su propio recetario, o solo leerla? ¿Se puede enviar más de una receta a la vez? -> Dentro del alcance: la persona destinataria ve una copia de solo lectura con título, ingredientes, pasos y foto, sin poder editarla ni ver nada más del hogar. Fuera del alcance: importar una receta recibida al recetario de otro hogar, y enviar un menú semanal completo o una lista de la compra a personas externas. (round 1)
- ¿El enlace de una receta enviada caduca después de un tiempo o funciona indefinidamente? -> El enlace deja de funcionar 30 días después de enviarse, y entonces la persona destinataria ve un mensaje indicando que la receta ya no está disponible. (round 2)
- Si el hogar edita la receta después de enviarla, ¿la persona destinataria sigue viendo la versión que se envió (copia fija) o ve los cambios? -> El enlace muestra la receta tal como estaba cuando se envió; los cambios posteriores en la receta del hogar no se reflejan. (round 2)
- Si el hogar elimina la receta después de enviarla, ¿la persona destinataria sigue viendo la receta o deja de verla? -> Si la receta se elimina del recetario del hogar, sus enlaces enviados también dejan de funcionar. (round 2)

## Out of scope (chosen by the user)

- ¿Puede el hogar dejar de compartir una receta ya enviada (desactivar el enlace) y, en ese caso, quién puede hacerlo: solo quien la envió, o cualquier persona del hogar? (round 2)

## Minor open points (they do not block)

- ¿Qué ve la persona destinataria si abre un enlace de una receta que ya fue eliminada, o si el enlace no es válido? ¿Y qué ve quien envía si no consigue compartir el enlace?
- ¿Qué pasa si el hogar envía la misma receta más de una vez (enlaces distintos, cada uno con sus 30 días) o si el destinatario reenvía el enlace a otras personas (puede abrirlo cualquiera que lo tenga, sin límite de veces)?

## Pending proposals and open questions

None.
