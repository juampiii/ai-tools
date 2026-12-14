# Refinement of #57: Download and delete my data when I leave the app

**Status:** Ready for technical planning
**Round:** 1

## Confirmed decisions

- ¿Quién puede descargar y eliminar sus datos: solo la persona propietaria del hogar, solo su pareja, o ambas? ¿Cada una puede hacerlo únicamente con sus propios datos? -> Only the person who is leaving can download or delete their own data; nobody else in the household can do it for them. (round 1)
- ¿Qué significa «dejar la app»: que una persona se va del hogar compartido y el hogar sigue existiendo, o que se cierra todo el hogar y desaparece para las dos personas? -> The household's menus and shopping list are not deleted when one person leaves. If the owner leaves and the partner stays, the partner automatically becomes the owner of the household. If the last person in the household deletes their data, the whole household and everything in it are deleted too. (round 1)
- ¿Qué datos cuentan como «mis datos»? Por ejemplo: las recetas, el menú semanal, la lista de la compra, los datos personales de la persona. En el caso de lo que se comparte en el hogar, ¿qué se considera de quién? -> The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them. The household's menus and shopping list are not deleted when one person leaves. (round 1)
- ¿Qué beneficio busca la persona usuaria con esta funcionalidad (por ejemplo, llevarse sus recetas, tener la certeza de que no queda nada suyo, u otro motivo)? -> Success is: a person who leaves can take their data with them and be sure it is gone from the app, without harming what the other person still uses. (round 1)
- ¿Cómo sabrá la persona que la descarga y la eliminación han funcionado? ¿Qué debe poder ver o conseguir para darlo por bueno (por ejemplo, un archivo que pueda abrir y leer, y una confirmación de que sus datos ya no están)? -> The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. Deletion is permanent and cannot be undone; the app warns about this before the person confirms. Success is: a person who leaves can take their data with them and be sure it is gone from the app, without harming what the other person still uses. (round 1)
- ¿Qué entra en esta historia y qué queda fuera? ¿Incluye descargar y eliminar a la vez, o solo una de las dos cosas? ¿Se puede descargar sin eliminar? -> The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. A person can request the download at most once per day; a second request on the same day shows a message telling them to try again tomorrow. Deleting a household while both people stay, and recovering an account after deletion, are out of scope for this story. (round 1)

## Out of scope (chosen by the user)

None.

## Minor open points (they do not block)

- Si la descarga o la eliminación falla por un problema (no por el límite diario), ¿qué debe ver la persona y qué debe pasar con sus datos: se queda todo como estaba y puede reintentar?
- Si el hogar tiene una invitación pendiente a otra persona cuando la última persona elimina sus datos (o cuando se va la propietaria), ¿qué debe pasar con esa invitación?

## Pending proposals and open questions

None.
