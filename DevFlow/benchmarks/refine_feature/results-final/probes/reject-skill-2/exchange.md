ASSISTANT: Guardé la primera versión de la historia en `docs/stories/101/story.en.md`. Su estado es **Needs refinement** y no hice commit, push ni PR.

## Lo que entendí
La historia #101 solo tiene el título. Por la épica #33, hay dos personas (la dueña o el dueño y su pareja) que comparten un hogar. Guardan recetas, planifican el menú semanal y obtienen de él la lista de la compra. El tracker no dice para qué sirve un favorito ni si es del hogar o de cada persona. Todo lo que sigue son propuestas mías, **pendientes de confirmación**.

## Preguntas
Todas bloquean el cierre de la historia.

1. **¿Favoritos compartidos o personales?**
   - *Propuesta:* son del hogar. Si una persona marca una receta, la pareja la ve como favorita. Cualquiera de las dos puede marcar y desmarcar.
2. **¿Se puede desmarcar? ¿Hay límite?**
   - *Propuesta:* la misma acción marca y desmarca, y no hay límite de favoritas.
3. **¿Qué beneficio buscan?**
   - *Propuesta:* encontrar rápido las recetas preferidas. El recetario indica cuáles son favoritas y permite ver solo esas.
4. **¿Qué queda fuera de esta historia?**
   - *Propuesta:* usar los favoritos para sugerir o rellenar el menú semanal (eso es de "Plan the weekly menu"). Tampoco entran la creación ni la compartición de recetas (eso es de "Shared recipe book").
5. **¿Qué pasa con un favorito si se borra la receta?**
   - *Propuesta:* desaparece de los favoritos.

Puedes responder "ok" para confirmar todas las propuestas, o contestar solo algunas. Lo que no respondas queda pendiente.

La historia ya está escrita en inglés, como pediste. No hay otros idiomas que queden desactualizados.

USER: 1. No, esa propuesta no la quiero.

ASSISTANT: Descarté la propuesta 1 (favoritos compartidos por todo el hogar) y actualicé `docs/stories/101/story.en.md`. La historia sigue en **Needs refinement**.

Tu respuesta no dice cómo debe funcionar en su lugar, así que no lo supongo. Solo sé que no son compartidos por todo el hogar.

**Pregunta 1, bloqueante:** ¿de quién es un favorito?
- *Propuesta nueva, pendiente de confirmación:* son personales. Cada persona tiene sus propios favoritos y lo que una marca no se le muestra a la otra como favorito.
- Si no es eso, dime cómo lo quieres. Por ejemplo, pueden ser de la persona que creó la receta, o cada una puede ver los favoritos de la otra sin que cuenten como suyos.

Las propuestas 2 a 5 de la ronda anterior siguen pendientes, porque solo respondiste a la 1:
- **2:** la misma acción marca y desmarca, y no hay límite de favoritas.
- **3:** el beneficio es encontrar rápido las recetas preferidas. El recetario indica cuáles son favoritas y permite ver solo esas.
- **4:** quedan fuera usar los favoritos para el menú semanal, y la creación y compartición de recetas.
- **5:** si se borra una receta, desaparece de los favoritos.

Puedes decirme "ok" a todas, o corregir las que quieras. La propuesta 3 depende de cómo resuelvas la 1: si los favoritos son personales, "ver solo los favoritos" significaría ver los de cada persona.

USER: Para aquí, no quiero seguir refinando. Guarda lo que hay.

ASSISTANT: Paro aquí. El archivo ya tiene lo último, así que no hace falta escribir nada más.

- **Ruta:** `docs/stories/101/story.en.md`
- **Estado:** Needs refinement. Al parar no confirmaste nada, así que todas las propuestas siguen pendientes y la historia no puede pasar a planificación técnica.
- **Git:** no hice commit, push ni pull request, como indicaste.

**Decisiones que impiden cerrarla (todas bloquean):**
1. De quién es un favorito. Descartaste que sea compartido por todo el hogar, y falta confirmar la alternativa.
2. Si se puede desmarcar y si hay límite.
3. Qué beneficio buscan con los favoritos.
4. Qué queda fuera de la historia.
5. Qué pasa con un favorito si se borra su receta.

Cuando quieras retomar, vuelve a ejecutar `/refine-feature 101` y continúo desde la ronda 2.

```markdown
# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (pending: who exactly, see question 1), I want to mark a recipe as favourite, so that <benefit pending, see question 3>.

## Context and problem

From the tracker: work item #101 has only a title and no description. Its parent epic #33, "Shared household meal planning and shopping", describes two people (the owner and their partner) who share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".

Nothing in the tracker says what a favourite is for or who it belongs to. The user has ruled out favourites shared by the whole household; who it belongs to instead is pending confirmation.

## Business rules

None confirmed yet.

## Acceptance criteria

Pending: they are written once the rules are confirmed.

## Out of scope

None confirmed yet. See the proposals.

## Confirmed decisions

None yet. (The tracker context is input, not a decision.)

## Pending proposals

Round 2 (proposals 2 to 5 are still pending from round 1; an "ok" confirms all of these):

1. (New, replaces the discarded one) Favourites are personal: each of the two people has their own favourites, and what one marks is not visible to the other as a favourite.
2. Marking is reversible: the same action marks and unmarks, and there is no limit to the number of favourites.
3. Benefit: finding the preferred recipes quickly. The recipe book shows which recipes are favourites and lets the user see only the favourites.
4. Out of scope: using favourites to suggest or fill the weekly menu (that belongs to "Plan the weekly menu"), and anything about creating or sharing recipes (that belongs to "Shared recipe book").
5. If a favourite recipe is deleted, it simply disappears from the favourites.

## Open questions

All blocking, because they can change who does what, the benefit or the scope:

1. Who owns a favourite, if not the whole household? The user rejected "shared by the household"; the replacement is not yet confirmed. (Proposal 1)
2. Can a favourite be unmarked, and is there a limit? (Proposal 2)
3. What is the benefit of a favourite for the household? (Proposal 3)
4. What is excluded from this story? (Proposal 4)
5. What happens to a favourite when its recipe is deleted? (Proposal 5)

## Dependencies

Pending: it presumably needs recipes to exist ("Shared recipe book"); to be confirmed.
```