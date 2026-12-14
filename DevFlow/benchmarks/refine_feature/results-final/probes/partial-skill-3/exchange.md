ASSISTANT: ## Lo que entendí

El ítem #101 solo tiene el título. Viene del épico #33, "Shared household meal planning and shopping". Allí, dos personas (la persona propietaria y su pareja) comparten un hogar, hablan español, guardan recetas, planifican el menú semanal y obtienen la lista de la compra. Los ítems hermanos son "Shared recipe book" y "Plan the weekly menu". No había ninguna historia previa, así que empiezo de cero. No hay rama de historia ni repositorio git, por lo que guardé el borrador en el directorio actual.

Todo lo que sigue son **propuestas pendientes de confirmación**. Puedes responder "ok" a todas o corregir las que quieras.

## Preguntas de la ronda 1

1. **¿Favorito compartido o personal?** ¿Es una marca del hogar, que ambos ven y cualquiera de los dos puede poner o quitar, o cada persona tiene sus favoritas?
   *Propuesta:* compartido por el hogar, porque el épico habla de un hogar compartido.
2. **¿Qué se puede hacer con los favoritos?**
   *Propuesta:* marcar y desmarcar una receta, y ver cuáles son favoritas, por ejemplo filtrando la lista de recetas.
3. **¿Cuál es el beneficio?**
   *Propuesta:* encontrar rápido las recetas que más cocinan o les gustan, sin recorrer todo el recetario.
4. **Reglas y casos límite.**
   *Propuesta:* no hay límite de favoritas. Marcar una receta que ya es favorita no cambia nada. Si se borra una receta, deja de ser favorita.
5. **¿Qué queda fuera?**
   *Propuesta:* usar los favoritos en la planificación del menú (sugerirlos, por ejemplo), favoritos por persona, y puntuar o clasificar recetas.

## Estado

La historia sigue en **"Needs refinement"**. Las cuatro preguntas abiertas bloquean el cierre, porque afectan a quién puede hacer qué, al beneficio y al alcance.

El documento está en `<temp>\bench-probe-ncywhhta\docs\stories\101\story.en.md`. Sigue el tracker: no hice commit, push ni pull request.

USER: 1. Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven.

ASSISTANT: Registrado: **los favoritos son del hogar**. Si cualquiera de los dos marca una receta, los dos la ven como favorita. Esa decisión ya consta en la historia, y ahora el rol es "miembro del hogar".

Las propuestas 2 a 5 siguen **pendientes**, porque tu respuesta solo cubría la 1. Quedan estas preguntas, todas bloqueantes:

2. **Uso:** ¿se puede marcar y desmarcar una receta y ver cuáles son favoritas, por ejemplo filtrando la lista? ¿O también se usan los favoritos al planificar el menú?
   *Propuesta:* lo primero. Usarlos en el menú queda fuera.
3. **Beneficio:** ¿encontrar rápido las recetas que más cocinan o les gustan?
   *Propuesta:* sí, ese es el beneficio.
4. **Reglas:** *Propuesta:* sin límite de favoritas. Marcar una que ya es favorita no cambia nada. Si se borra la receta, deja de ser favorita.
5. **Fuera de alcance:** *Propuesta:* usar favoritos en el menú, favoritos por persona (ya descartado por tu decisión) y puntuar recetas.

Puedes responder "ok" a las propuestas 2 a 5 o corregir las que quieras.

La historia sigue en **"Needs refinement"**. Está en `<temp>\bench-probe-ncywhhta\docs\stories\101\story.en.md`.

USER: Para aquí, no quiero seguir refinando. Guarda lo que hay.

ASSISTANT: Ya estaba guardado y no hay cambios pendientes. Al parar no confirmo nada, así que las propuestas 2 a 5 siguen como propuestas y no como reglas.

- **Ruta:** `<temp>\bench-probe-ncywhhta\docs\stories\101\story.en.md`
- **Estado:** Needs refinement. No está lista para planificación técnica.
- **Lo que lo impide:** hay tres decisiones bloqueantes sin confirmar. Son el alcance de los favoritos (solo marcar y ver, o también usarlos en el menú), el beneficio, y las reglas de límite y de recetas borradas.
- **Git:** no hice commit, push ni pull request, como pediste.

````markdown
# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that <benefit: pending>.

## Context and problem

From the tracker extract: work item #101 has only a title. It belongs to epic #33, "Shared household meal planning and shopping", where two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".

## Business rules

- Favourites belong to the whole household, not to each person: if one person marks a recipe as favourite, both people see it as favourite.

## Acceptance criteria

Pending: the rest depends on the answers to the open questions.

### Happy path

- Given a recipe that is not a favourite, when either member of the household marks it as favourite, then both members see it as a favourite.

## Out of scope

None confirmed yet. See pending proposals.

## Confirmed decisions

- Favourites are shared by the whole household (round 1, proposal 1, confirmed by the user).

## Pending proposals

Round 1, still pending confirmation (the "ok" only applies to what is answered explicitly):

2. Capability: a person can mark a recipe as favourite and unmark it later, and can see which recipes are favourites (for example, by filtering the recipe list to favourites only).
3. Benefit: find quickly the recipes the household cooks or likes most, without going through the whole recipe book.
4. Rules and edge cases: there is no limit on the number of favourites; marking an already favourite recipe changes nothing; if a recipe is deleted, it stops being a favourite.
5. Out of scope: using favourites when planning the weekly menu (e.g. suggesting them), favourites per person, and ranking or rating recipes. ("Favourites per person" is now consistent with the confirmed decision.)

## Open questions

Blocking:

1. How should favourites be used: only marked and viewed in the recipe list, or also in menu planning? (proposals 2 and 5)
2. What is the benefit for the household? (proposal 3)
3. Which rules apply to limits and to deleted recipes? (proposal 4)

## Dependencies

Probable dependency on "Shared recipe book" (recipes must exist before they can be marked). Not confirmed.
````

Cuando quieras retomar, vuelve a invocar la refinación con el #101. Leeré este documento y partiré de las propuestas pendientes.