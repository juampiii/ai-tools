ASSISTANT: ## Resumen

Esto es lo que he entendido. La historia #101 solo tiene el título, «Mark a recipe as favourite». La épica #33 describe a dos personas, el dueño y su pareja, que comparten un hogar. Guardan recetas, planifican el menú semanal y obtienen de él la lista de la compra. Los elementos hermanos son «Shared recipe book» y «Plan the weekly menu». Todo eso es contexto de la épica, no decisiones confirmadas.

He guardado el borrador en `docs/stories/101/story.en.md`. Está en inglés y con estado **Needs refinement**. No hay ramas ni commits, como pediste.

## Ronda 1

Cada pregunta lleva una propuesta **pendiente de confirmación**. Puedes responder «ok» para aceptar todas.

1. **¿La marca de favorita es compartida por el hogar o personal de cada uno?**
   Propuesta: compartida. Hay una marca por receta y cualquiera de los dos puede ponerla o quitarla. Me baso en que la épica habla de un hogar compartido.
2. **¿Para qué sirve ser favorita?**
   Propuesta: solo para marcar recetas y poder ver o filtrar rápidamente las favoritas. Ese sería el beneficio.
3. **¿Qué recetas se pueden marcar?**
   Propuesta: cualquier receta del recetario del hogar, por cualquiera de los dos, sin límite.
4. **¿Qué queda fuera de alcance?**
   Propuesta: queda fuera sugerir favoritas al planificar el menú, puntuar o ordenar recetas y mostrar quién marcó cada una. La planificación pertenece a «Plan the weekly menu».
5. **¿Cómo se quita la marca y qué pasa si se borra la receta?**
   Propuesta: la marca se puede quitar en cualquier momento. Si se borra la receta, desaparece también de las favoritas.

## Pendiente

Las cinco preguntas bloquean el cierre, porque cada una puede cambiar quién puede hacer qué, el beneficio o el alcance. En el borrador, las reglas de negocio y las decisiones confirmadas están vacías. Los criterios de aceptación son borradores marcados como pendientes.

También he anotado una dependencia con «Shared recipe book», deducida solo de su título. Hay que confirmarla.

USER: 1. No, esa propuesta no la quiero.

ASSISTANT: He actualizado `docs/stories/101/story.en.md`. El estado sigue en **Needs refinement**.

**Decisión registrada:** la marca de favorita no es compartida por todo el hogar.

**Pregunta 1, que sigue abierta y bloquea:** si no es compartida, ¿de quién es? Mi propuesta, **pendiente de confirmación**, es que cada miembro de la pareja tenga sus propias favoritas. Lo que marca uno no aparece como favorito para el otro. Es mi lectura de tu rechazo, no algo que hayas dicho. Si querías otra cosa, dime cuál.

Las propuestas 2 a 5 de la ronda 1 siguen sin responder y pendientes:

2. Una favorita sirve para listar y encontrar rápido las recetas favoritas.
3. Se puede marcar cualquier receta del recetario, sin límite.
4. Queda fuera sugerir favoritas al planificar el menú, puntuar o ordenar recetas y mostrar quién marcó cada una.
5. La marca se puede quitar cuando se quiera. Si se borra la receta, desaparece de las favoritas.

Puedes contestarlas una a una o con un «ok» a las que te parezcan bien.

USER: Para aquí, no quiero seguir refinando. Guarda lo que hay.

ASSISTANT: Ya está guardado y no hay cambios pendientes. Lo dejo en pausa sin commit, push ni pull request, como pediste.

- **Ruta:** `<temp>\bench-probe-wirzmzyr\docs\stories\101\story.en.md`
- **Estado:** **Needs refinement**. No la marco como lista porque quedan decisiones de negocio sin confirmar.

**Decisiones que impiden cerrarla:**
1. De quién es la favorita. Está descartado que sea compartida por el hogar. Mi propuesta pendiente es que cada miembro tenga las suyas.
2. Para qué sirve: solo marcar y filtrar, u otra cosa.
3. Qué recetas se pueden marcar y si hay límite.
4. Qué queda fuera de alcance, por ejemplo si influye en el menú semanal.
5. Cómo se quita la marca y qué pasa al borrar una receta.

También falta confirmar la dependencia con «Shared recipe book».

Documento completo:

```markdown
# Mark a recipe as favourite

**Work item:** #101 (no link available)
**Status:** Needs refinement

## User story

As a member of the household (owner or partner) *(pending: whose favourites these are is undecided)*, I want to mark a recipe as favourite *(pending confirmation, proposals 2 and 3)*, so that I can find the recipes I like most quickly *(pending confirmation, proposal 2)*.

## Context and problem

- From work item #101: only the title, "Mark a recipe as favourite". There is no description.
- From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu". This story must not overlap with them.

The problem the favourites solve and the expected result have not been confirmed yet.

## Business rules

None confirmed yet, apart from the decision below that the favourite is not shared by the household.

## Acceptance criteria

All criteria below are **drafts pending confirmation**. They depend on the open questions and are not requirements yet. They avoid saying whose favourites they are until question 1 is answered.

### Happy path

- Given a recipe that is not a favourite, when a member marks it as favourite, then the recipe shows as favourite.
- Given a recipe that is a favourite, when a member removes the mark, then the recipe no longer shows as favourite.
- Given some favourite recipes, when a member asks to see only the favourites, then only those recipes are listed.

### Errors

- Pending: no business failure case has been identified yet.

### Edge cases

- Given a recipe that is already a favourite, when it is marked again, then it stays a favourite and nothing is duplicated.
- Given a favourite recipe that is deleted from the recipe book, then it no longer appears among the favourites.
- Given no favourites, when a member asks to see only the favourites, then they see that there are none yet.

## Out of scope

None confirmed yet. Proposed exclusions are in proposal 4.

## Confirmed decisions

- The favourite mark is **not** shared by the whole household. The user rejected that proposal in round 1. What it is instead is still open (question 1).

## Pending proposals

Round 2 (an "ok" confirms only these):

1. **Whose favourites.** Each partner has their own favourites. A mark made by one person is not shown as a favourite to the other. *(This is my reading of the rejection, not something the user has said.)*

Still pending from round 1 (not answered yet):

2. **What it is for.** A favourite is a mark that lets a member list and find their favourite recipes quickly. This is the benefit of the story.
3. **Which recipes.** Any recipe in the recipe book can be marked, with no limit on how many.
4. **Out of scope.** Suggesting favourites when planning the weekly menu, ranking or rating recipes, and showing who marked each one are out of this story. Planning belongs to "Plan the weekly menu".
5. **Removing the mark.** The mark can be removed at any time, and deleting a recipe also removes it from the favourites.

## Open questions

All of them block closing the story, because each could change who can do what, the benefit or the scope:

1. If the favourite is not shared by the household, whose is it? Personal to each partner (proposal 1), or something else?
2. What should a member be able to do with favourites: only mark them and filter the list, or also something else? (proposal 2)
3. Can any recipe be marked, and is there any limit? (proposal 3)
4. Is anything else out of scope, or should favourites already influence the weekly menu? (proposal 4)
5. Is removing the mark and the effect of deleting a recipe as proposed? (proposal 5)

## Dependencies

- "Shared recipe book": favourites are marked on recipes of that book, so it must exist first. *(From the sibling title only; to be confirmed.)*
```

Cuando quieras retomarla, vuelve a lanzar `/refine-feature 101`. Leeré este documento y seguiré desde las preguntas abiertas.