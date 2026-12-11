# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Ready for technical planning
**Round:** 2

## Confirmed decisions

- ¿Quién puede generar la lista de la compra: solo quien creó el hogar, o también su pareja? -> Cualquiera de las dos personas del hogar puede generar la lista, y ambas ven la misma. (round 1)
- ¿Qué debe contener exactamente la lista generada? ¿Todos los ingredientes de todas las recetas del menú de la semana? ¿Qué pasa cuando un mismo ingrediente aparece en varias recetas? ¿Se junta en una sola línea o se muestra por separado? -> La lista incluye todas las recetas de la semana planificada. Si un mismo ingrediente aparece en varias recetas y tiene la misma unidad, se suma en una sola línea. Si las unidades son distintas, aparece en líneas separadas, sin convertir nada. (round 1)
- ¿Cómo debe aparecer un ingrediente sin cantidad o sin unidad, como "sal al gusto"? ¿Aparece como una línea sin número? ¿Se omite? -> Un ingrediente sin cantidad, como "sal al gusto", aparece una sola vez, sin número. (round 1)
- ¿Qué beneficio concreto buscan las personas del hogar con esta función? -> El objetivo es que las dos personas dejen de calcular a mano qué comprar. (round 1)
- ¿Cómo sabrán que la función es correcta? ¿Qué debe poder comprobar una persona del hogar para dar la lista por buena? -> La función es correcta si las dos personas ya no necesitan calcular a mano qué comprar. Si el menú está vacío, deben ver un mensaje que indique que no hay nada que generar. (round 1)
- ¿Qué queda dentro y fuera de esta historia? ¿Se limita a generar la lista desde el menú de la semana? ¿Editar la lista, marcar productos como comprados o añadir productos a mano quedan para la historia #40? -> Dentro de la historia: generar la lista a partir del menú semanal y regenerarla cuando el usuario lo pida tras un cambio en el menú, manteniendo los productos ya marcados como comprados. Fuera de la historia: lo que el hogar ya tiene en casa (fuera de alcance) y añadir productos a mano, marcar como comprados y vaciar la lista, que corresponden a la historia #40. (round 1)
- ¿Para qué semana se genera la lista: solo para la semana actual, o la persona puede elegir otra semana planificada? ¿Qué se entiende exactamente por «la semana planificada»? -> La lista cubre todas las recetas de la semana planificada. Elegir otra semana planificada queda fuera de alcance por ahora. (round 2)
- ¿Cuándo se considera que dos ingredientes son «el mismo» para sumarlos en una sola línea? Por ejemplo, ¿«Tomate» y «tomates», o «Sal» y «sal», van juntos? ¿Y un ingrediente con cantidad pero sin unidad, como «2 huevos», se suma con otro igual? -> Los ingredientes iguales de recetas distintas se suman en una sola línea cuando la unidad es la misma. Si la unidad es distinta, van en líneas separadas y no se convierte nada. Si «Tomate» y «tomates» cuentan como el mismo ingrediente, y cómo tratar un ingrediente con cantidad pero sin unidad, queda fuera de alcance por ahora. (round 2)
- Al regenerar la lista tras un cambio en el menú, ¿qué pasa con un producto ya marcado como comprado si su cantidad cambia? ¿Y si desaparece del menú? ¿Se conserva marcado, se muestra de nuevo la cantidad que falta o se elimina? -> Al regenerar la lista, los productos ya marcados como comprados se mantienen. Qué pasa si cambia su cantidad o si desaparecen del menú queda fuera de alcance por ahora. Marcar como comprado es parte de la historia #40. (round 2)
- Si la misma receta aparece varias veces en la semana, ¿sus ingredientes se cuentan cada vez? Y si un ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo «sal» y «sal al gusto»), ¿cómo debe verse en la lista? -> Cómo se cuentan las recetas repetidas en la semana queda fuera de alcance por ahora. Un ingrediente sin cantidad (como «sal al gusto») aparece una sola vez, sin número. Cómo combinarlo con la misma cantidad de otra receta queda fuera de alcance por ahora. (round 2)
- Si las dos personas regeneran la lista a la vez, ¿qué debe ver cada una al terminar? -> Ambas personas ven la misma lista, porque es compartida por todo el hogar. Qué ocurre exactamente si regeneran a la vez queda fuera de alcance por ahora. (round 2)

## Out of scope (chosen by the user)

- ¿La lista se conserva de una semana a otra? Cuando empieza una semana nueva o se planifica otra, ¿la lista anterior se sustituye, se archiva o se borra? (round 2)

## Pending proposals and open questions

None.
