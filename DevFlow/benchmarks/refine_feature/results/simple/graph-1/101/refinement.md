# Refinement of #101: Mark a recipe as favourite

**Status:** Needs refinement
**Round:** 4

## Confirmed decisions

- ¿Quién puede marcar y desmarcar una receta como favorita: solo el titular, o también su pareja? -> Que ambas personas del hogar puedan marcar y desmarcar. Base: el epic #33 describe a dos personas que comparten el hogar. No es una regla confirmada. (round 1)
- ¿Las recetas favoritas son compartidas por todo el hogar (lo que marca una persona lo ve la otra) o cada persona tiene sus propias favoritas? -> Favoritas compartidas por todo el hogar. (round 2)
- ¿Qué beneficio busca el hogar al marcar favoritas: encontrarlas más rápido en el recetario, priorizarlas al planificar el menú semanal u otro uso? -> El beneficio es encontrar más rápido las recetas que más cocinan en el recetario, sin tener que recorrer todo el libro. Priorizarlas en el menú semanal está fuera de alcance por ahora, porque las favoritas no cambian el menú semanal ni la lista de compras. (round 3)
- ¿Qué alcance tiene esta historia: solo marcar y desmarcar, o también ver la lista de favoritas y usarlas al planificar el menú? -> El alcance incluye marcar y desmarcar desde la página de la receta con un toque, y filtrar la lista de recetas para ver solo las favoritas. Usarlas al planificar el menú está fuera de alcance por ahora. (round 3)
- ¿Hay reglas o límites, por ejemplo un número máximo de favoritas? -> No hay límite de favoritas. Las favoritas son del hogar: si una persona marca una receta, las dos la ven como favorita, y cualquiera de las dos puede marcarla o desmarcarla. (round 3)
- ¿Qué debe pasar con una favorita si la receta se elimina del recetario? -> Si la receta se elimina, también desaparece de las favoritas. (round 3)

## Out of scope (chosen by the user)

None.

## Pending proposals and open questions

1. [blocking] ¿Cómo se activa y se quita el filtro de favoritas en la lista de recetas, y la lista indica de algún modo cuáles son favoritas cuando no se filtra?
2. [blocking] Tras marcar o desmarcar con un toque, ¿qué debe ver la persona en la página de la receta para saber que quedó guardado, y debe ver la otra persona el cambio al abrir la receta o la lista? Proposal, pending confirmation: Que la página muestre claramente si la receta es favorita o no, y que la otra persona vea el mismo estado, porque las favoritas son compartidas por todo el hogar.
3. [blocking] Si no se puede guardar el cambio de favorita, ¿qué debe pasar? Por ejemplo, ¿se avisa a la persona de que el cambio no se aplicó y la receta conserva su estado anterior?
4. [blocking] Al filtrar por favoritas cuando el hogar todavía no tiene ninguna, ¿qué debe mostrarse?
5. [non-blocking] Si las dos personas marcan o desmarcan la misma receta casi a la vez, ¿qué estado debe quedar? Y si una persona elimina una receta mientras la otra la tiene abierta, ¿qué debe ver la segunda al intentar marcarla?
