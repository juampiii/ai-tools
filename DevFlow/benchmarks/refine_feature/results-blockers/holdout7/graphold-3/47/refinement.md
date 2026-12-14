# Refinement of #47: Adjust a recipe to a different number of people

**Status:** Ready for technical planning
**Round:** 3

## Confirmed decisions

- ¿Quién puede ajustar una receta a otro número de personas: solo la persona titular, o también su pareja? -> Tanto la persona titular como su pareja pueden ajustar cualquier receta del hogar. (round 1)
- ¿Qué quiere poder hacer exactamente la persona usuaria? Por ejemplo, indicar para cuántas personas cocina y ver las cantidades de los ingredientes recalculadas. ¿Debe cada receta tener un número de personas de partida? -> Cualquier persona del hogar puede ajustar cualquier receta del libro de recetas compartido a un número distinto de personas. Todas las cantidades de ingredientes se cambian en la misma proporción (por ejemplo, de 4 a 2 personas, cada cantidad se reduce a la mitad). El número de personas debe ser un entero de 1 a 12; cualquier otro valor muestra un mensaje de error y las cantidades no cambian. Si una receta no indica para cuántas personas es, no se puede ajustar y la persona usuaria ve un mensaje que le pide añadir ese número a la receta antes. (round 1)
- ¿Qué beneficio se espera? ¿Por qué quieren ajustar las recetas: cocinar para más o menos comensales, evitar sobras, comprar justo lo necesario u otro motivo? -> Éxito: las dos personas dejan de recalcular a mano las cantidades de ingredientes cuando cocinan para invitados o para una sola persona. (round 1)
- ¿Cómo sabrán la persona titular y su pareja que la función funciona bien? ¿Qué resultado concreto tendrían que ver al ajustar una receta para dar la función por buena? -> Éxito: las dos personas dejan de recalcular a mano las cantidades de ingredientes cuando cocinan para invitados o para una sola persona. (round 1)
- ¿Hasta dónde llega el alcance? ¿El ajuste solo cambia lo que se ve en ese momento al cocinar, o debe guardarse en la receta, reflejarse en el menú semanal y en la lista de la compra? -> Las cantidades ajustadas solo se muestran mientras se consulta la receta; la receta guardada y su número de personas original no cambian nunca. Los tiempos de cocción y el texto de los pasos de preparación NO se ajustan en esta historia (fuera de alcance). Usar las cantidades ajustadas en el menú semanal o en la lista de la compra queda fuera de alcance para esta historia. (round 1)
- Al ajustar una receta, ¿qué debe ver la persona usuaria en los ingredientes sin cantidad, como "sal al gusto"? -> Los ingredientes sin cantidad se muestran igual que en la receta original, sin cambios. (round 2)
- ¿Cómo se muestran las cantidades que no salen exactas, por ejemplo 3 huevos para 4 personas ajustados a 2 o a 5 personas: se redondean, se muestran como fracciones o con decimales? -> Las cantidades se muestran con un máximo de un decimal, y los ingredientes que se cuentan por piezas, como los huevos, se redondean hacia arriba a la siguiente pieza entera. (round 2)

## Out of scope (chosen by the user)

- Cuando al reducir una receta una cantidad pequeña quedaría en 0 con un solo decimal (por ejemplo, 0,02 de una cucharadita), ¿qué debe ver la persona usuaria? (round 3)
- ¿Cómo se decide qué ingredientes se cuentan por piezas (huevos, cebollas...) y se redondean hacia arriba, frente a los que no (harina, leche)? Por ejemplo, ¿lo determina la unidad del ingrediente, o lo indica la persona al escribir la receta? (round 3)

## Pending proposals and open questions

None.
