ASSISTANT: ## Resumen

La historia #101, "Marcar una receta como favorita", solo tiene el título. Del épico #33 sé que dos personas (la persona propietaria y su pareja) comparten un hogar y hablan español. Guardan recetas, planifican el menú semanal y obtienen de él la lista de la compra. Los elementos hermanos son "Shared recipe book" y "Plan the weekly menu".

Guardé el borrador en `docs/stories/101/story.en.md`, con estado **Needs refinement**. No hice commit, push ni PR, y no usé ramas.

## Ronda 1: preguntas y propuestas

Todas las propuestas están **pendientes de confirmación**. Puedes responder "ok" para aceptarlas todas.

1. **¿El favorito es del hogar o personal de cada persona?** (bloqueante)
   Propuesta: es compartido. Si una persona marca una receta, ambas la ven como favorita, porque comparten el recetario.
2. **¿Quién puede marcar y desmarcar?** (bloqueante)
   Propuesta: cualquiera de las dos personas, sobre cualquier receta del hogar.
3. **¿Qué beneficio buscan con los favoritos?** (bloqueante)
   Propuesta: encontrar rápido las recetas que más les gustan, pudiendo mostrar solo los favoritos en el listado. Esta historia no cambia nada en la planificación del menú. Dime si quieres que también se usen al planificar la semana.
4. **¿Hay un límite de favoritos?**
   Propuesta: sin límite.
5. **¿Qué pasa con un favorito si se elimina su receta?**
   Propuesta: deja de ser favorito junto con la receta.

**Dependencia por confirmar:** esta historia necesita que existan recetas en el recetario compartido ("Shared recipe book"). ¿Puede entregarse antes que esa historia, o debe ir después?

Hasta que confirmes las preguntas 1 a 3, la historia sigue en "Needs refinement".

USER: Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven.

ASSISTANT: Anotado: **los favoritos son del hogar, no personales**. Lo guardé como regla y decisión confirmadas en `docs/stories/101/story.en.md`.

Tu respuesta confirma solo la propuesta 1. Siguen pendientes las demás:

2. **¿Quién puede marcar y desmarcar?** (bloqueante)
   Propuesta: cualquiera de las dos personas, sobre cualquier receta del hogar.
3. **¿Qué beneficio buscan?** (bloqueante)
   Propuesta: encontrar rápido sus recetas preferidas mostrando solo los favoritos en el listado. Esta historia no cambia la planificación del menú. Dime si quieres que se usen también al planificar la semana.
4. **¿Hay un límite de favoritos?**
   Propuesta: sin límite.
5. **¿Qué pasa con un favorito si se elimina su receta?**
   Propuesta: deja de ser favorito junto con la receta.

**Dependencia por confirmar:** ¿esta historia puede entregarse antes que "Shared recipe book", o debe ir después?

Puedes responder "ok" a las propuestas 2 a 5 o corregir las que quieras. Hasta que se resuelvan las preguntas 2 y 3, la historia sigue en **Needs refinement**.

USER: Cada persona tiene sus propios favoritos y la otra persona no los ve.

ASSISTANT: Tus dos últimos mensajes se contradicen, y necesito que me digas cuál vale:

- **Antes:** "Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven."
- **Ahora:** "Cada persona tiene sus propios favoritos y la otra persona no los ve."

¿Cuál es la regla correcta?

- **A) Compartidos:** el hogar tiene una sola lista de favoritos.
- **B) Personales:** cada persona tiene su lista y la otra no la ve.

Mientras no respondas, dejo la decisión anterior (compartidos) sin cambios en `docs/stories/101/story.en.md`. En el documento la contradicción figura como pregunta **bloqueante**.

Esta respuesta cambia las demás propuestas. Si eliges B, la propuesta 2 deja de tener sentido, porque cada persona solo marcaría y desmarcaría sus propios favoritos. Las propuestas 3 a 5 y la dependencia con "Shared recipe book" siguen pendientes, y las reviso con tu respuesta.

USER: Para aquí, no quiero seguir refinando. Guarda lo que hay.

ASSISTANT: Dejé la refinación en pausa y guardé lo que hay. No hice commit, push ni PR.

- **Ruta:** `docs/stories/101/story.en.md`
- **Estado:** **Needs refinement**. Al parar no se confirma nada, así que la historia no está lista.

**Decisiones que impiden cerrarla:**
1. **Compartidos o personales.** Dijiste primero que los favoritos son del hogar y después que cada persona tiene los suyos. Sin resolver. La regla de "compartidos" queda marcada como **disputada**.
2. **Quién puede marcar y desmarcar.** Pendiente.
3. **Qué beneficio buscan.** Pendiente. No está claro si los favoritos son solo para filtrar el listado o también para planificar el menú.

También quedan sin resolver el límite de favoritos, qué pasa al eliminar una receta y la dependencia con "Shared recipe book". Esas tres no bloquean.

Documento completo:

```markdown
# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite, so that <benefit pending: see open question 3>.

## Context and problem

- From the tracker: work item #101 has only a title, no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".
- Expected result and the benefit of favourites: pending (see open questions).

## Business rules

- Favourites belong to the whole household: if one person marks a recipe as favourite, both people see it as favourite. **Disputed:** a later reply said the opposite (see open question 1). Not settled.

## Acceptance criteria

Pending: they will be written once the rules are confirmed.

## Out of scope

None confirmed yet.

## Confirmed decisions

- Favourites are shared by the whole household, not personal (confirmed by the user in round 1).

## Pending proposals

Round 1 (still pending confirmation; proposal 1 was confirmed and moved to decisions):

2. Either person can mark and unmark any recipe of the household.
3. Benefit: quickly finding the recipes they like most, by being able to show only the favourites in the recipe list. Nothing in the menu planning is changed by this story.
4. There is no limit to the number of favourites.
5. If a recipe is removed from the recipe book, it also stops being a favourite.

## Open questions

1. **Blocking, contradiction.** The user first confirmed that favourites are shared by the household, and then said that each person has their own favourites that the other person does not see. Which one wins? The confirmed decision above stays as it is until the user answers.
2. **Blocking.** Who can mark and unmark? (Proposal 2.)
3. **Blocking.** What do they want to get from favourites (benefit)? Only to see them in the recipe list, or also to use them when planning the weekly menu? (Proposal 3.)
4. Is there a limit on favourites? Non-blocking if proposal 4 is accepted.
5. What happens to a favourite when its recipe is deleted? (Proposal 5.)

## Dependencies

- "Shared recipe book": favourites apply to recipes that exist in the book. Whether this story can be delivered before that one is still to be confirmed.
```

Cuando quieras retomarla, vuelve a lanzar `/refine-feature 101` y partimos de la contradicción entre compartidos y personales.