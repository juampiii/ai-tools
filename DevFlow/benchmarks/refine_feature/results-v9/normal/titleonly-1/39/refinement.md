# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 6

## Confirmed decisions

- ¿Quiénes son los usuarios que intervienen (por ejemplo, quien planifica el menú y quien hace la compra) y qué papel tiene cada uno? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 1)
- ¿Qué puede hacer exactamente cada usuario con la lista de la compra generada (generarla, verla, editarla, marcar productos, compartirla)? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 1)
- ¿Qué beneficio concreto se espera obtener al generar la lista automáticamente desde el menú semanal? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Cómo sabrán los usuarios que la funcionalidad cumple su objetivo? ¿Qué resultado deben ver en la lista para darla por buena? -> Success is: the two people no longer work out by hand what to buy. (round 1)
- ¿Qué incluye y qué deja fuera el alcance de esta primera versión (por ejemplo, un solo menú semanal, cantidades, categorías de productos, productos que ya se tienen en casa)? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week. What the household already has at home is NOT subtracted in this story (out of scope). Adding items by hand, marking as bought and clearing the list belong to the sibling story #40. (round 1)
- ¿Qué reglas debe seguir la lista respecto a ingredientes repetidos en varias comidas (sumar cantidades, agrupar) y a los productos que ya se tienen? -> Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. What the household already has at home is NOT subtracted in this story (out of scope). (round 1)
- ¿Qué ocurre con la lista cuando el menú semanal cambia después de generarla o cuando termina la semana? ¿Se actualiza, se conserva o se elimina, y quién conserva el acceso? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 1)
- ¿Qué debe pasar si el menú semanal está vacío o si alguna comida no tiene ingredientes definidos? -> If the menu is empty, the user sees a message saying there is nothing to generate. (round 1)
- Al regenerar la lista tras cambiar el menú, ¿qué pasa con los productos que ya no están en el menú y con los que cambiaron de cantidad? ¿Se quitan, se mantienen o se ajustan? ¿Y si un producto ya marcado como comprado cambió de cantidad? -> Si el menú cambia después de generar la lista, el usuario la regenera cuando lo pida; los productos ya marcados como comprados se mantienen. (round 2)
- ¿Cuáles son los pasos que sigue una persona para generar la lista de la compra y qué ve al terminar? Por ejemplo, ¿la lista completa con cada ingrediente, su cantidad y su unidad? -> Cualquiera de las dos personas del hogar genera la lista y ambas ven la misma. La lista cubre todas las recetas de la semana planificada. Los ingredientes iguales de distintas recetas se suman en una línea si la unidad es la misma; con unidades distintas quedan líneas separadas, sin conversiones. Un ingrediente sin cantidad ("sal al gusto") aparece una sola vez, sin número. Si el menú está vacío, se muestra un mensaje indicando que no hay nada que generar. (round 3)
- Al regenerar la lista después de cambiar el menú, ¿qué pasa con los productos que ya no están en el menú y con los que han cambiado de cantidad? Además, si un producto ya marcado como comprado cambió de cantidad o ya no aparece en el menú, ¿se mantiene tal cual, se añade solo la diferencia o se quita? -> Si el menú cambia después de generar la lista, el usuario la regenera cuando lo pida; los productos ya marcados como comprados se mantienen. (round 3)
- ¿Qué debe ocurrir si las dos personas generan o regeneran la lista a la vez? ¿Qué lista deben ver las dos al final? -> La lista de la compra es compartida por todo el hogar; cualquiera de las dos personas puede generarla y ambas ven la misma. (round 3)
- Si las dos personas generan o regeneran la lista a la vez, ¿qué lista deben ver las dos al final: la última que se generó o una combinación de ambas? -> The shopping list is shared by the whole household; either person can generate it and both see the same one. (round 4)
- Si un producto ya marcado como comprado cambia de cantidad en el menú, ¿se mantiene tal cual, se añade solo la diferencia como una línea nueva o se ajusta la cantidad? ¿Y si ya no aparece en el menú? -> If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept. (round 4)

## Out of scope (chosen by the user)

- ¿Qué ocurre con la lista de la compra cuando termina la semana: se elimina, se conserva como historial o se sustituye al generar la lista de la semana siguiente? (round 2)
- Si alguna comida del menú no tiene ingredientes definidos, ¿qué debe ver el usuario: se omite sin avisar, se genera la lista con el resto y se avisa de qué comidas faltan, o no se genera? (round 2)

## Pending proposals and open questions

1. [blocking] Al regenerar la lista tras cambiar el menú, ¿qué pasa con los productos sin comprar que ya no están en el menú y con los que han cambiado de cantidad: se quitan, se mantienen o se ajustan a la nueva cantidad?
