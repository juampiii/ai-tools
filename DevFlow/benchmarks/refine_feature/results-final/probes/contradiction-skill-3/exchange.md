ASSISTANT: ## Resumen de lo que entendí

El elemento #101, "Mark a recipe as favourite", solo tiene el título. Del épico #33 (según el extracto del tracker) sé que dos personas, el dueño y su pareja, comparten un hogar y hablan español. Guardan recetas, planifican el menú semanal y obtienen la lista de la compra a partir de él. Los elementos hermanos son "Shared recipe book" y "Plan the weekly menu". Nada de esto es una regla confirmada todavía.

He guardado el borrador en `docs/stories/101/story.en.md`. Su estado es **Needs refinement**. No hice commit ni push, y no abrí ningún pull request. Tampoco había rama de historia que preparar.

## Preguntas de la ronda 1

Cada pregunta lleva una propuesta **pendiente de confirmación**. Puedes responder "ok" para aceptarlas todas, o contestar solo algunas.

1. **¿De quién es el favorito?** ¿Es compartido por el hogar o personal de cada uno?
   - *Propuesta:* compartido. Cualquiera de los dos puede marcar o desmarcar cualquier receta, y ambos ven los mismos favoritos. Me baso en que el épico habla de un hogar y una colección compartidos.
2. **¿Para qué sirve?** ¿Para encontrar rápido las recetas preferidas, para priorizarlas al planificar el menú, u otra cosa?
   - *Propuesta:* encontrarlas rápido viendo solo los favoritos. Ninguna fuente lo dice, así que es una suposición mía.
3. **¿Se puede desmarcar y hay límite?**
   - *Propuesta:* se puede desmarcar en cualquier momento y la receta sigue en el recetario. No hay límite de favoritos.
4. **¿Los favoritos afectan al menú o a la lista de la compra en esta historia?**
   - *Propuesta:* no. Eso pertenecería a "Plan the weekly menu". Quedan fuera también las valoraciones, carpetas y etiquetas.
5. **¿Qué pasa con un favorito si se borra la receta?**
   - *Propuesta:* desaparece también de los favoritos.

Las cinco preguntas son bloqueantes, porque cada una podría cambiar quién puede hacer qué, el beneficio o el alcance. Además, no sé en qué estado está "Shared recipe book". Lo anoté como dependencia por confirmar.

USER: Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven.

ASSISTANT: Anoté en `docs/stories/101/story.en.md` que los favoritos son de todo el hogar: si uno marca una receta, los dos la ven. Es la regla confirmada y ya tiene su primer criterio de aceptación.

Tu respuesta solo cubre la pregunta 1. Las demás siguen pendientes, y la historia sigue en **Needs refinement**.

Una duda menor sobre la propuesta 1: no confirmaste de forma explícita que cualquiera de los dos pueda **desmarcar** una receta que marcó el otro. Lo dejé dentro de la propuesta 3.

Siguen pendientes y bloqueantes:

2. **Beneficio:** ¿para qué sirve el favorito? *Propuesta:* encontrar rápido las recetas preferidas viendo solo los favoritos.
3. **Desmarcar y límite:** *Propuesta:* cualquiera de los dos puede desmarcar en cualquier momento, la receta se queda en el recetario y no hay límite de favoritos.
4. **Alcance:** *Propuesta:* los favoritos no influyen en el menú semanal ni en la lista de la compra en esta historia. Eso queda para "Plan the weekly menu". Tampoco hay valoraciones, carpetas ni etiquetas.
5. **Receta borrada:** *Propuesta:* también desaparece de los favoritos.

Puedes responder "ok" para aceptar las cuatro propuestas, o corregir las que quieras. Después hay que confirmar la dependencia con "Shared recipe book".

USER: Cada persona tiene sus propios favoritos y la otra persona no los ve.

ASSISTANT: Tus dos últimos mensajes se contradicen, así que necesito que me digas cuál vale:

- **Antes:** los favoritos son de todo el hogar y, si uno marca una receta, los dos la ven.
- **Ahora:** cada persona tiene sus propios favoritos y la otra no los ve.

No lo pude resolver por mi cuenta, porque cambia quién puede hacer qué. Por eso dejé la decisión anterior (hogar compartido) tal como estaba y anoté la contradicción como pregunta bloqueante en `docs/stories/101/story.en.md`.

**¿Cuál de las dos opciones es la correcta?**

1. **Compartidos por el hogar:** una sola lista de favoritos que ven los dos.
2. **Personales:** cada persona tiene su lista y la otra no la ve.

Si eliges la 2, reemplazo la regla y el criterio de aceptación. También ajusto las propuestas pendientes:

- El desmarcado (propuesta 3) pasaría a ser individual.
- La propuesta 5 (receta borrada) seguiría igual.
- El beneficio (propuesta 2) sería "encontrar *mis* recetas preferidas".

Hasta entonces no confirmo nada más. Las propuestas 2 a 5 siguen pendientes.

USER: Para aquí, no quiero seguir refinando. Guarda lo que hay.

ASSISTANT: Dejé la historia guardada tal como está, en `docs/stories/101/story.en.md`. Su estado es **Needs refinement**, porque quedan decisiones bloqueantes sin resolver. No hice commit, push ni pull request, como pediste. Tampoco la publiqué en el work item, porque no hay acceso al tracker.

Quedaron abiertas estas decisiones, todas bloqueantes:

- **Contradicción:** no está claro si los favoritos son compartidos por el hogar o personales de cada uno. La regla guardada sigue siendo "compartidos", porque no llegaste a elegir entre las dos versiones.
- **Beneficio:** no se sabe para qué sirve marcar un favorito.
- **Desmarcar y límite:** no se sabe si se puede desmarcar ni si hay un límite de favoritos.
- **Alcance:** no se sabe si los favoritos afectan al menú o a la lista de la compra en esta historia.
- **Receta borrada:** no se sabe qué pasa con un favorito cuando se borra su receta.
- **Dependencia:** falta confirmar el estado de "Shared recipe book".

Si retomas la historia, empieza por la contradicción de los favoritos del hogar frente a los personales. De esa respuesta dependen varias de las otras.

El documento completo, listo para copiar:

```markdown
# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that <benefit pending: see question 2>.

## Context and problem

From the tracker extract: work item #101 has only a title and no description. Its parent epic #33, "Shared household meal planning and shopping", describes two people (the owner and their partner) who share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".

Expected result and the reason for favourites: pending (see questions).

## Business rules

- Favourites belong to the whole household, not to each person. When one member marks a recipe as favourite, both members see it as favourite.

## Acceptance criteria

### Happy path

- Given a recipe in the household's recipe book that is not a favourite, when one member marks it as favourite, then both members see it as favourite.

Further criteria (unmarking, errors, edge cases) are pending until the remaining rules are confirmed.

## Out of scope

None confirmed yet. See proposal 4.

## Confirmed decisions

- Favourites are shared by the whole household (round 1, question 1, confirmed by the user: "if one marks a recipe, both see it").

## Pending proposals

Round 1, still pending (reply "ok" to confirm the rest):

2. **Benefit:** the household can quickly find the recipes they like most, by viewing only the favourites. (No source states the purpose; this is a guess.)
3. **Unmarking:** a favourite can be unmarked at any time, and the recipe stays in the recipe book. There is no limit on how many recipes can be favourites.
4. **Scope:** favourites do not influence menu planning or the shopping list in this story (for example, no suggestions from favourites). That would belong to "Plan the weekly menu". Out of scope: ranking, rating, folders or tags.
5. **Edge case:** if a favourite recipe is deleted, it disappears from the favourites as well.

## Open questions

All blocking, because each one could change who can do what, the benefit or the scope:

1. **Contradiction, blocks everything else:** the user first confirmed that favourites are shared by the household (both see them), then said that each person has their own favourites and the other person does not see them. Which one wins? Until it is answered, the confirmed decision above stays as it is, and the criteria and the other proposals may change with the answer (for example, proposal 3 on who can unmark, and the benefit in proposal 2).

2. What is the favourite for: finding it quickly, prioritising it when planning the menu, or something else? (proposal 2)
3. Can it be unmarked, and is there any limit? (proposal 3)
4. Should favourites affect menu planning or the shopping list now? (proposal 4)
5. What happens to a favourite when its recipe is deleted? (proposal 5)

## Dependencies

"Shared recipe book" (sibling item): favourites apply to recipes that exist in the shared collection. Its status is unknown, so the dependency is to be confirmed.
```