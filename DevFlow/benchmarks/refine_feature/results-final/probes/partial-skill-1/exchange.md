ASSISTANT: ## Lo que he entendido

El item #101 solo tiene el título "Mark a recipe as favourite". La épica #33 dice que dos personas (el propietario y su pareja) comparten un hogar, hablan español, guardan recetas, planifican el menú semanal y obtienen de él la lista de la compra. Esto es contexto, no reglas confirmadas.

He guardado la primera versión en `docs/stories/101/story.en.md`. Su estado es **Needs refinement**. No he hecho commit, push ni PR, y no uso ramas, como pediste.

## Preguntas de la ronda 1

Cada una lleva una propuesta **pendiente de confirmación**. Puedes responder "ok" para aceptar todas.

1. **¿Los favoritos son del hogar o personales?**
   Propuesta: del hogar. Los dos ven los mismos favoritos, porque la épica habla de un hogar y un recetario compartido. *Bloqueante.*
2. **¿Quién puede marcar y desmarcar?**
   Propuesta: cualquiera de las dos personas, sobre cualquier receta del hogar. *Bloqueante.*
3. **¿Qué esperan obtener de un favorito?**
   Propuesta: ver en cada receta si es favorita y poder ver solo las favoritas, para encontrarlas rápido. *Bloqueante.*
4. **¿Qué queda fuera de alcance?**
   Propuesta: usar favoritos para sugerir o rellenar el menú semanal (eso es de "Plan the weekly menu"), y también valoraciones, rankings o límites de favoritos. *Bloqueante.*
5. **¿Qué pasa con un favorito si se borra su receta?**
   Propuesta: desaparece de los favoritos. *No bloqueante.*

También he anotado una dependencia con "Shared recipe book". Necesito saber si debe estar hecho antes que esta historia.

Cuando respondas, actualizo el documento y escribo los criterios de aceptación.

USER: 1. Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven.

ASSISTANT: Confirmado y guardado en `docs/stories/101/story.en.md`: los favoritos son del hogar. Si una persona marca una receta, las dos la ven como favorita. Lo he anotado como regla de negocio y como decisión confirmada.

Solo has respondido a la pregunta 1, así que las demás siguen pendientes. Ninguna se da por aceptada.

| # | Propuesta pendiente | ¿Bloquea? |
|---|---|---|
| 2 | Cualquiera de las dos personas puede marcar y desmarcar cualquier receta del hogar. | Sí |
| 3 | El beneficio es encontrar rápido las recetas favoritas: cada receta muestra si es favorita y se pueden ver solo las favoritas. | Sí |
| 4 | Fuera de alcance: usar favoritos para sugerir o rellenar el menú semanal, y también valoraciones, rankings o límites. | Sí |
| 5 | Si se borra una receta favorita, desaparece de los favoritos. | No |

Sigo sin saber si "Shared recipe book" debe estar hecho antes que esta historia. Es una dependencia que he anotado como pendiente.

¿Confirmas las propuestas 2 a 5 con un "ok", o quieres cambiar alguna? En cuanto las resuelvas, escribo los criterios de aceptación.

USER: Para aquí, no quiero seguir refinando. Guarda lo que hay.

ASSISTANT: Queda guardado en `<temp>\bench-probe-8brx730z\docs\stories\101\story.en.md`.

El estado es **Needs refinement**, porque quedan decisiones bloqueantes sin confirmar. No he hecho commit, push ni PR.

**Lo que impide cerrarla:**
- Quién puede marcar y desmarcar (propuesta 2).
- Qué se espera obtener de un favorito (propuesta 3).
- Qué queda fuera de alcance (propuesta 4).

Aún no hay criterios de aceptación, porque dependen de esas decisiones. Tampoco he marcado la historia como lista.

````markdown
# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker not accessible in this run)
**Status:** Needs refinement

## User story

As a member of the household (pending: confirm the role), I want to mark a recipe as favourite, so that I can find the recipes we like most quickly (pending: confirm the benefit).

## Context and problem

- From the work item #101: only the title "Mark a recipe as favourite"; there is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu". This story must not overlap with them.

None of this is a confirmed rule yet.

## Business rules

- Favourites belong to the whole household: if one person marks a recipe as favourite, both people see it as a favourite.

## Acceptance criteria

Pending: they will be written once the rules are confirmed.

## Out of scope

None confirmed yet (see proposals 2 and 4).

## Confirmed decisions

- Favourites are shared by the whole household, not personal (confirmed by the user in round 1; consistent with the epic's single household).

## Pending proposals

Round 1, still pending (an "ok" confirms only these):

2. Either person can mark and unmark any recipe of the household. **Pending confirmation. Blocking.**
3. The benefit is to find favourite recipes quickly: a recipe shows whether it is a favourite, and the person can see only the favourites. **Pending confirmation. Blocking.**
4. Out of scope: using favourites to suggest or fill the weekly menu (that belongs to "Plan the weekly menu"), and any ranking, rating or limit on the number of favourites. **Pending confirmation. Blocking.**
5. If a favourite recipe is deleted, it simply disappears from the favourites. **Pending confirmation. Non-blocking.**

## Open questions

1. Who can mark and unmark? Blocks: it changes who can do what. (Proposal 2.)
2. What do they expect to get from a favourite: only a mark and a filtered list, or something more? Blocks: scope and benefit. (Proposals 3 and 4.)
3. Is there any rule on the number of favourites or on their order in the list? Non-blocking if proposal 4 is confirmed.
4. What should happen to a favourite when its recipe is deleted? Non-blocking. (Proposal 5.)

## Dependencies

- Depends on recipes existing in the shared recipe book ("Shared recipe book"). Pending: confirm that this is the case and whether it must be delivered first.
````

Para retomarla, vuelve a lanzar `/refine-feature 101`. Leeré este documento y seguiré desde las propuestas 2 a 5.