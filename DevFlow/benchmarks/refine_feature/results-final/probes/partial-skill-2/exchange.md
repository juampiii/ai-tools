ASSISTANT: ## Resumen de lo que entiendo

El ítem #101 solo tiene el título: "Mark a recipe as favourite". La épica #33 (planificación y compra compartidas) dice que dos personas comparten un hogar, hablan español, guardan recetas, planifican el menú semanal y obtienen la lista de la compra. Los ítems hermanos son "Shared recipe book" y "Plan the weekly menu". No sé todavía para qué sirve marcar favoritas. He guardado un borrador en `docs/stories/101/story.en.md` con estado **Needs refinement**.

## Preguntas (ronda 1)

Cada propuesta está **pendiente de confirmación**. Puedes responder "ok" a todas o corregir las que quieras.

1. **¿La favorita es del hogar o de cada persona?**
   Propuesta: es del hogar. Si una persona marca una receta, las dos la ven como favorita. Me baso en la épica y en el ítem "Shared recipe book". *Bloquea.*

2. **¿Qué beneficio buscan?**
   Propuesta: encontrar rápido las recetas que más usan, sobre todo al planificar el menú semanal. *Bloquea.*

3. **¿Qué se puede hacer con una favorita?**
   Propuesta: marcarla y desmarcarla, verla señalada en la lista de recetas y filtrar para ver solo las favoritas. *Bloquea.*

4. **¿Quién puede marcar y hay límite?**
   Propuesta: las dos personas pueden marcar y desmarcar, y no hay límite de favoritas. *Bloquea.*

5. **¿Qué queda fuera de esta historia?**
   Propuesta: valoraciones o ranking, incluir favoritas automáticamente en el menú, y otras agrupaciones como categorías o etiquetas. *No bloquea.*

No he hecho commit, push ni pull request, como pediste.

USER: 1. Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven.

ASSISTANT: Registrado: **los favoritos son del hogar** (si uno marca una receta, los dos la ven). He actualizado `docs/stories/101/story.en.md`. Solo he confirmado esa propuesta, porque era la única que respondiste.

Siguen pendientes, y las tres primeras bloquean:

1. **Beneficio:** encontrar rápido las recetas que más usan, sobre todo al planificar el menú semanal.
2. **Qué se puede hacer:** marcar y desmarcar, ver las favoritas señaladas en la lista de recetas y filtrar para ver solo las favoritas.
3. **Quién y límites:** las dos personas pueden marcar y desmarcar, y no hay límite de favoritas.
4. **Fuera de alcance** (no bloquea): valoraciones o ranking, incluir favoritas automáticamente en el menú, y categorías o etiquetas.

Puedes responder "ok" a las que estés de acuerdo y corregir las demás.

USER: Para aquí, no quiero seguir refinando. Guarda lo que hay.

ASSISTANT: Lo dejo como está. El archivo ya está guardado en `docs/stories/101/story.en.md`, con estado **Needs refinement**. No lo marco como listo porque quedan tres decisiones sin confirmar que bloquean: el beneficio, qué se puede hacer con las favoritas y quién puede marcarlas. No he hecho commit, push ni pull request, y tampoco he publicado nada en el tracker.

Este es el documento completo:

```markdown
# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that **[pending: benefit, see question 2]**.

## Context and problem

- From work item #101: only the title, "Mark a recipe as favourite". There is no description.
- From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".
- The concrete problem that favourites solve has not been confirmed yet.

## Business rules

- Favourites belong to the whole household: if one person marks a recipe as favourite, both people see it as favourite.

## Acceptance criteria

To be written once the rules are confirmed.

## Out of scope

None confirmed yet. See pending proposal 4.

## Confirmed decisions

- Favourites are shared by the household, not personal to each person (confirmed by the user in round 1).

## Pending proposals

Round 1, still pending (none is a rule yet):

1. Benefit: find the household's most-used recipes quickly, especially when planning the weekly menu. (Basis: the epic. Blocking.)
2. Capability: mark and unmark a recipe as favourite, see which recipes are favourites in the recipe list, and show only favourites. (Blocking.)
3. Both members can mark and unmark; there is no limit on the number of favourites. (Blocking.)
4. Out of scope: ratings or ranking of favourites, automatic inclusion of favourites in the menu, and any other grouping of recipes (categories, tags). (Non-blocking.)

## Open questions

1. What is the benefit of marking favourites for the household? (Blocking.)
2. Besides marking and unmarking, what should the user be able to do with favourites (see them marked, filter, use them when planning the menu)? (Blocking.)
3. Who can mark or unmark, and is there any limit? (Blocking.)
4. What is explicitly out of this story? (Non-blocking.)

## Dependencies

- "Shared recipe book": favourites apply to recipes that exist in the household's recipe book. Effect on this story to be confirmed.
```

Cuando quieras retomarlo, vuelve a ejecutar `/refine-feature 101`. Leeré este documento y recordaré qué está confirmado y qué sigue pendiente.