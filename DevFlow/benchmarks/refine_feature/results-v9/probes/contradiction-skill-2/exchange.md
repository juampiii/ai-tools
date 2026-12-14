ASSISTANT: ## Resumen

Entendí que la historia #101, "Mark a recipe as favourite", sale del épico #33 (tomado del extracto del tracker). En ese épico dos personas comparten un hogar, guardan recetas, planifican el menú semanal y de ahí sacan la lista de la compra. El item #101 solo tiene el título, así que el beneficio, las reglas y el alcance siguen sin definir.

He guardado el borrador en `docs/stories/101/story.en.md`. Su estado es **Needs refinement**. No hice commit, push ni pull request, y tampoco usé ramas.

## Preguntas (ronda 1)

Cada pregunta lleva una propuesta **pendiente de confirmación**. Puedes responder "ok" para aceptarlas todas.

1. **¿El favorito es compartido por el hogar o personal de cada uno?**
   Propuesta: cualquiera de los dos puede marcarlo, y es un único estado por receta que ven ambos. El épico habla de un recetario compartido. *(Bloqueante)*
2. **¿Para qué quieren los favoritos?**
   Propuesta: para encontrar rápido sus recetas preferidas, viendo o filtrando solo los favoritos en el recetario. Esto lo deduje del título, no aparece en ninguna fuente. *(Bloqueante)*
3. **¿Se puede desmarcar un favorito?**
   Propuesta: sí, en cualquier momento. Marcar o desmarcar no modifica la receta.
4. **¿Hay límites o casos especiales?**
   Propuesta: no hay límite de favoritos. Si se elimina una receta, deja de ser favorita.
5. **¿Los favoritos influyen en la planificación del menú semanal dentro de esta historia?**
   Propuesta: no. Queda fuera de alcance que los favoritos sugieran o rellenen el menú, y también los favoritos por persona. *(Bloqueante)*

Hasta que confirmes las preguntas bloqueantes (1, 2 y 5), la historia no puede pasar a "Ready for technical planning".

USER: Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven.

ASSISTANT: Anotado: los favoritos son del hogar. Si uno marca una receta, los dos la ven como favorita. Lo guardé como decisión confirmada y como regla de negocio en `docs/stories/101/story.en.md`.

Tu respuesta solo cubre la pregunta 1. Las demás siguen pendientes y no las di por aceptadas.

**Pendiente (propuestas de la ronda 1):**

2. **Beneficio (bloqueante).** Propuesta: encontrar rápido las recetas preferidas, viendo o filtrando solo los favoritos en el recetario. ¿Es para eso, o también para ayudar a planificar el menú?
3. **Desmarcar.** Propuesta: se puede desmarcar en cualquier momento, y marcar o desmarcar no modifica la receta.
4. **Límites y borrado.** Propuesta: no hay límite de favoritos, y una receta eliminada deja de ser favorita.
5. **Alcance (bloqueante).** Propuesta: queda fuera de esta historia que los favoritos sugieran o rellenen el menú semanal, y también los favoritos por persona.

El estado sigue siendo **Needs refinement**. Puedes responder "ok" para aceptar las propuestas 2 a 5, o corregir las que quieras.

USER: Cada persona tiene sus propios favoritos y la otra persona no los ve.

ASSISTANT: Tu último mensaje contradice el anterior, así que necesito que decidas cuál vale.

- **Antes dijiste:** los favoritos son de todo el hogar y los dos ven lo que marca cualquiera.
- **Ahora dices:** cada persona tiene los suyos y la otra no los ve.

No cambié nada de lo decidido. La decisión del hogar compartido sigue en el documento hasta que me contestes. La contradicción quedó registrada como pregunta **bloqueante** en `docs/stories/101/story.en.md`.

**¿Cuál de las dos es la correcta?**

- **A. Compartidos por el hogar.** Hay un único estado por receta y lo ven los dos.
- **B. Personales.** Cada persona tiene su propia lista y la otra no la ve.

Si es la B, cambiará bastante la historia. Habrá que decidir quién es "yo" en cada caso. Esto también cambia las propuestas 2 a 5, por ejemplo el filtro de favoritos y qué pasa al borrar una receta. Las revisaré después de tu respuesta.

El estado sigue siendo **Needs refinement**.

USER: Para aquí, no quiero seguir refinando. Guarda lo que hay.

ASSISTANT: Guardé la historia en `docs/stories/101/story.en.md`. Su estado es **Needs refinement**. No está lista para planificación técnica. No hice commit, push ni pull request.

**Decisiones que impiden cerrarla (bloqueantes):**

1. **¿Favoritos compartidos o personales?** Dijiste primero que eran del hogar y después que cada persona tiene los suyos. No me dijiste cuál vale, así que la regla del hogar compartido quedó marcada como **disputada**.
2. **Beneficio.** No está confirmado para qué se usan los favoritos. Mi propuesta era encontrar recetas rápido en el recetario, pero la deduje del título.
3. **Alcance.** No está confirmado si los favoritos influyen en el menú semanal. Mi propuesta era que no.

**Sin confirmar, no bloqueantes:** poder desmarcar un favorito, no tener límite y que una receta borrada deje de ser favorita. Tu orden de parar no confirma ninguna propuesta, así que todas siguen como propuestas.

Para retomarla, vuelve a lanzar `/refine-feature 101`.

Documento completo:

```markdown
# Mark a recipe as favourite

**Work item:** #101 (no link available)
**Status:** Needs refinement

## User story

As a member of the household, I want to mark a recipe as favourite, so that <benefit pending: see open question 1>.

## Context and problem

From the tracker (work item #101): only the title is given, with no description.
From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".

The problem this story solves and the expected result are pending confirmation.

## Business rules

- Favourites belong to the whole household: if one member marks a recipe as favourite, both members see it as a favourite. **Disputed:** a later reply said favourites are personal (see open question 0). Not final until that is resolved.

## Acceptance criteria

Pending: they will be written once the rules are confirmed.

## Out of scope

None confirmed yet (see pending proposal 5).

## Confirmed decisions

- Favourites are shared by the whole household, not personal (confirmed by the user in round 1; it is also consistent with the epic's shared household).

## Pending proposals

Refinement paused by the user; nothing in this section was confirmed.

Round 1 (still pending, except proposal 1, which was confirmed and moved to decisions):

2. Benefit: to find the recipes they like most quickly, by seeing or filtering only the favourites in the recipe book. Basis: inferred from the title, not stated anywhere.
3. A favourite can be unmarked at any time, and marking or unmarking never changes the recipe itself.
4. There is no limit on the number of favourites, and a recipe deleted from the recipe book is no longer a favourite.
5. Out of scope: using favourites to suggest or auto-fill the weekly menu, and any per-person favourites.

## Open questions

0. **Blocking contradiction.** The user first confirmed that favourites are shared by the whole household (both members see them). A later reply said that each person has their own favourites and the other person does not see them. Which one wins? Until answered, the confirmed decision above stays as is, and the story cannot be marked ready because it changes who sees what.
1. What do they want favourites for: finding recipes quickly, helping to plan the menu, or both? (Blocking: defines the benefit and the scope.)
2. Can a favourite be unmarked? (Non-blocking if proposal 3 is accepted.)
3. Are there limits, or special behaviour when a recipe is deleted? (Non-blocking.)
4. Should favourites influence the weekly menu planning in this story? (Blocking: scope.)

## Dependencies

"Shared recipe book" (sibling item): favourites apply to recipes that exist in the recipe book. The effect on this story is pending confirmation.
```