# Refinement of #39: Generate a shopping list from the weekly menu

**Status:** Needs refinement
**Round:** 3

## Confirmed decisions

- ¿Cómo debe aparecer en la lista un ingrediente sin cantidad ni unidad, como «sal al gusto»? ¿Se muestra solo con el nombre, se omite o se trata de otra forma? -> Mostrarlo solo con su nombre, sin cantidad, porque los ingredientes pueden no tener cantidad ni unidad. (round 1)
- ¿Quién puede generar la lista: solo el titular o también su pareja? ¿Y ambos ven la misma lista compartida? -> Que ambas personas del hogar puedan generarla y vean la misma lista. (round 1)
- ¿Qué comidas del menú semanal entran en la lista: todas las de la semana, o la persona elige días o comidas concretas? ¿Y qué debe ocurrir si el menú está vacío o incompleto? -> Entran todas las comidas de la semana planificada; no se pueden elegir días ni comidas concretas. Si el menú está vacío, la persona ve un mensaje indicando que no hay nada que generar. Qué pasa si el menú está incompleto: fuera de alcance por ahora. (round 2)
- Cuando varias recetas comparten un ingrediente, ¿se suma en una sola línea (por ejemplo, 200 g + 300 g = 500 g)? ¿Qué debe pasar si las unidades son distintas (gramos y cucharadas) o el nombre está escrito de otra forma? -> Si varias recetas comparten un ingrediente con la misma unidad, se suma en una sola línea. Si las unidades son distintas, cada una aparece en su propia línea y no se convierte nada. Qué pasa si el nombre está escrito de otra forma: fuera de alcance por ahora. (round 2)
- Si el menú cambia después de generar la lista, o ya existe una lista con productos añadidos o marcados a mano, ¿qué debe pasar: se sustituye, se añaden los nuevos productos o se pregunta a la persona? -> Si el menú cambia, la persona regenera la lista cuando lo pide, y los productos ya marcados como comprados se conservan. Cómo tratar los productos añadidos a mano: fuera de alcance por ahora, porque añadir a mano corresponde a la historia #40. (round 2)

## Out of scope (chosen by the user)

None.

## Pending proposals and open questions

1. [blocking] Cuando hay más de una semana planificada, ¿de cuál se genera la lista: la semana actual, la siguiente o la última planificada?
2. [blocking] Al regenerar la lista, si un producto ya marcado como comprado cambia de cantidad en el nuevo menú (por ejemplo, comprado 500 g y ahora hacen falta 700 g) o desaparece del menú, ¿qué debe ocurrir: se conserva tal cual, se añade una línea con la diferencia o se hace otra cosa?
3. [blocking] Al regenerar la lista, ¿los productos sin comprar se sustituyen por los del menú actual?
4. [blocking] Si un ingrediente sin cantidad aparece en varias recetas (por ejemplo, «sal al gusto» en tres), ¿sale en una sola línea o en varias? Y si el mismo ingrediente tiene cantidad en una receta y no en otra («sal 1 cucharadita» y «sal al gusto»), ¿cómo se muestra?
5. [blocking] Si un mismo ingrediente tiene cantidad pero no unidad en varias recetas (por ejemplo, «2 huevos» y «3 huevos»), ¿se suman en una sola línea? Proposal, pending confirmation: Sumarlos (2 + 3 = 5), tratando la ausencia de unidad como la misma unidad.
