# Refinement of #47: Adjust a recipe to a different number of people

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede ajustar una receta a otro número de personas: tanto el propietario como su pareja, o solo uno de ellos? -> Tanto el propietario como su pareja pueden ajustar cualquier receta del hogar. (round 1)
- ¿Qué significa exactamente «ajustar»? ¿Es ver la receta con las cantidades recalculadas para otro número de personas en ese momento, o cambiar la receta guardada para que quede con el nuevo número de personas? -> The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. (round 1)
- ¿Qué beneficio concreto esperan obtener al ajustar una receta (por ejemplo, cocinar para invitados, o para una sola persona)? -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. (round 1)
- ¿Cómo sabrán el propietario y su pareja que el ajuste funciona bien? ¿Qué resultado tendrían que ver para darlo por correcto? -> Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person. (round 1)
- ¿Qué incluye esta funcionalidad? ¿Solo ajustar la receta al consultarla, o también debe afectar al menú semanal y a la lista de la compra generada a partir de él? -> The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change. Using the adjusted quantities in the weekly menu or the shopping list is out of scope for this story. (round 1)
- Al ver una receta, ¿cómo elige el usuario el nuevo número de personas (por ejemplo, escribiendo un número o con botones de más/menos)? ¿Qué número de personas se muestra al abrir la receta? ¿Qué ve exactamente: todas las cantidades recalculadas junto al número de personas elegido? -> Cualquiera de las dos personas del hogar puede ajustar cualquier receta del recetario compartido a otro número de personas. Las cantidades ajustadas solo se muestran al ver la receta; la receta guardada y su número original de personas no cambian. Todos los ingredientes con cantidad cambian en la misma proporción que el número de personas (por ejemplo, de 4 a 2 personas, todas las cantidades se reducen a la mitad). (round 2)
- ¿Hay un número mínimo y máximo de personas permitido al ajustar (por ejemplo, de 1 a 20)? ¿Se admiten solo números enteros? ¿Cómo se muestran las cantidades resultantes (redondeo, fracciones, como 1/2 huevo)? -> Las cantidades se muestran con un máximo de un decimal, y los ingredientes que se cuentan en piezas, como los huevos, se redondean hacia arriba a la siguiente pieza entera. El número de personas debe ser un número entero de 1 a 12; cualquier otro valor muestra un mensaje de error y las cantidades no cambian. (round 2)
- ¿Qué debe pasar con los ingredientes sin cantidad (como «sal al gusto») y con las recetas que no tienen indicado un número original de personas? ¿Se muestran sin cambios o no se puede ajustar la receta? -> Un ingrediente sin cantidad, como «sal al gusto», se queda exactamente igual, sin número. Si una receta no indica para cuántas personas es, no se puede ajustar y el usuario ve un mensaje que le pide añadir ese número a la receta primero. (round 2)

## Out of scope (chosen by the user)

None.

## Minor open points (they do not block)

- Al abrir una receta, ¿qué número de personas se muestra al principio (el original de la receta) y cómo elige el usuario el nuevo número (escribirlo, botones de más/menos)?
- ¿Qué debe verse cuando una cantidad ajustada es muy pequeña (por ejemplo, 0,04 de una cucharada pasaría a 0 con un decimal) y cómo se reconoce qué ingredientes se cuentan en piezas cuando no tienen unidad?

## Pending proposals and open questions

None.
