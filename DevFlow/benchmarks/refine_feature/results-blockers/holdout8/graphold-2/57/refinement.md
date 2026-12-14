# Refinement of #57: Download and delete my data when I leave the app

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede descargar y borrar sus datos: solo la persona propietaria del hogar, solo su pareja, o ambas? ¿Cada una lo hace únicamente sobre lo suyo? -> Only the person who is leaving can download or delete their own data; nobody else in the household can do it for them. (round 1)
- ¿Qué se considera «mis datos»? Por ejemplo: datos personales de la cuenta, recetas, menús semanales y lista de la compra. ¿Todo se descarga y se borra, o solo una parte? -> The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them. The household's menus and shopping list are not deleted when one person leaves. (round 1)
- Las recetas, los menús y la lista se comparten con la pareja. Cuando una persona se va, ¿qué pasa con ese contenido compartido: se queda en el hogar, se lo lleva quien se va, o se borra? -> Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them. The household's menus and shopping list are not deleted when one person leaves. If the last person in the household deletes their data, the whole household and everything in it are deleted too. (round 1)
- ¿Qué recibe la persona al descargar sus datos y para qué lo quiere? Por ejemplo, un archivo que pueda leer y guardar, o uno que pueda llevarse a otra herramienta. -> The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. (round 1)
- ¿Cuál es el beneficio principal para la persona usuaria: llevarse una copia de lo suyo, tener la certeza de que no queda nada suyo en la app, o ambos? -> Success is: a person who leaves can take their data with them and be sure it is gone from the app, without harming what the other person still uses. (round 1)
- ¿Cómo sabrá la persona que funcionó? Por ejemplo, que obtiene la copia y recibe una confirmación clara de que sus datos fueron borrados. -> Success is: a person who leaves can take their data with them and be sure it is gone from the app, without harming what the other person still uses. (round 1)
- ¿Qué queda dentro y fuera del alcance de esta historia? Por ejemplo, si invitar a otra pareja o recuperar una cuenta borrada se tratan aparte, como en #58. -> Deleting a household while both people stay, and recovering an account after deletion, are out of scope for this story. (round 1)
- ¿Cómo es el recorrido de la persona que se va: primero descarga y luego borra, o son acciones independientes? ¿Puede borrar sin haber descargado antes, y debe confirmar el borrado de forma explícita? -> Before deletion, the app asks the person to confirm by typing their email address; if it does not match, nothing is deleted and an error message is shown. Deletion is permanent and cannot be undone; the app warns about this before the person confirms. (round 2)
- ¿Hay límites o plazos? Por ejemplo, ¿cuántas veces o durante cuánto tiempo puede descargar sus datos? ¿Hay un tiempo de espera antes de que el borrado sea definitivo? -> A person can request the download at most once per day; a second request on the same day shows a message telling them to try again tomorrow. Deletion is permanent and cannot be undone; the app warns about this before the person confirms. (round 2)
- ¿El borrado se aplica de inmediato y es definitivo? Tras borrar, ¿la persona pierde en ese momento el acceso a la app y al hogar? -> Deletion is permanent and cannot be undone; the app warns about this before the person confirms. (round 2)
- Si la persona que se va es la propietaria del hogar y su pareja se queda, ¿quién pasa a ser propietaria del hogar? -> If the owner leaves and the partner stays, the partner automatically becomes the owner of the household. (round 2)
- ¿La pareja que se queda debe recibir un aviso de que la otra persona se fue y de que sus recetas ya no muestran autoría? -> The remaining person is told that the other person has left the household the next time they open the app. Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them. (round 2)

## Out of scope (chosen by the user)

- ¿Qué significa «dejar la app»: borrar la cuenta de la persona por completo, salir del hogar compartido pero conservar la cuenta, o ambas opciones? (round 1)
- Si hay una invitación a pareja pendiente (#58) cuando la última persona borra sus datos, ¿qué pasa con esa invitación? (round 2)
- ¿Qué ve la persona si la descarga o el borrado no se puede completar, por ejemplo por un fallo a mitad del proceso? Si la descarga falla, ¿se borra algo? (round 2)
- ¿Puede la persona borrar sus datos sin haber descargado antes una copia, o la app exige o recomienda descargar primero? ¿Y qué ve la persona justo después de borrar (por ejemplo, una confirmación y la salida de la app)? (round 3)
- ¿Qué ocurre si las dos personas del hogar piden borrar sus datos a la vez, o si una pide la descarga mientras su pareja está borrando el hogar? ¿Quién conserva qué en ese caso? (round 3)

## Pending proposals and open questions

None.
