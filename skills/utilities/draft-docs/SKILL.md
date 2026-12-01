---
name: draft-docs
description: Find which durable documentation a story needs (ADRs, functional pages, operational pages, pages that the change made stale), draft it locally in the story folder, and publish it only after explicit confirmation to the destination that the project declares (a wiki or a repository folder). Use when a story is delivered, when document-feature reaches its documentation step, or when the user asks for an ADR or a documentation page. The user may write in Spanish.
---

# Draft durable documentation

The story folder records what happened in one story. This skill turns the parts that
stay true after the story into documentation that someone can find later: why a
decision was taken, how a feature behaves, what an environment needs.

You find candidates, draft them, and publish only when the user says so.

## Language

Talk to the user in the language they write in. Write the documents in the language
that the project declares; by default, English with a plain style.

## Destination

Each project says where its documentation lives. Read the section `Documentation` of
the repository's `AGENTS.md` or `CLAUDE.md`. It looks like this:

```markdown
## Documentation
- Destination: Azure DevOps wiki `HappyMeal.wiki` (project HappyMeal), or a repo folder `docs/`
- ADR path: `/Architecture/ADR`. Numbers have four digits.
- Functional pages path: `/Functional`
- Index page to update when adding a page: `/Architecture/ADR/README` (optional)
- Language: English
```

If the section is missing, ask the user once where the documents go. Offer the
repository folders `docs/adr/` and `docs/` as the simple option. Do not guess a wiki.
If the destination is a wiki and the session has no wiki tool, work only on drafts and
say so.

## Steps

1. **Read the evidence.** In the story folder: `decisions.md` (with its table of
   deviations), the plan `README.md`, the story, `operations.md`, `contract.md` and the
   descriptions of the pull requests.
2. **Read what already exists** at the destination: the list of ADRs (find the highest
   number, drafts included), the functional pages, and a search for the domain terms of
   the story. Do not draft what already exists: propose updating it.
3. **Find candidates.** Use the table below. Do not create a page for every decision.

   | Kind | Take it from | Needs it when |
   | --- | --- | --- |
   | ADR | Decisions the user approved, the starting decisions of the plan, rejected alternatives | The decision is hard to reverse, affects more than one repository or team, sets a precedent, or changes an existing ADR. Data model, public contract, new production library and deployment choices usually qualify. |
   | Functional page | Business rules, acceptance criteria, the contract | A person needs to know how the feature behaves without reading the story. |
   | Operational page | `operations.md` | Settings, secrets (by name), manual steps or migrations that are not in a current guide. |
   | Stale page | The existing pages from step 2 | The change made a statement false. |

4. **Propose.** Show one line per candidate: kind, title, why, new or update, and
   target path. Wait for the user to choose. Say plainly when nothing deserves a
   document.
5. **Draft** each chosen candidate in `docs-drafts/` of the story folder:
   - ADR: `adr-<NNNN>-<kebab-title>.md` from the [ADR template](assets/adr-template.md),
     with the next free number. Status is `Draft`.
   - Functional or operational page: `<kebab-title>.md` from the
     [page template](assets/page-template.md).
   - Update: write the full new page and show the difference with the current one.
   Take every fact from the evidence. Mark what you do not know as `TODO: ask <who>`.
   Never write secret values. Link the story and its pull requests.
6. **Report** one line per draft file.
7. **Publish** only when the user explicitly asks. Before it, show the target path
   and, for an update, the difference. Wait for a clear yes. Then write with the wiki
   tool of the session, or commit the file to the repository folder. Remind the user to
   update the index page if the project declares one.
8. If the story has `implementation/state.json`, write `wrap_up.docs` with the
   candidates, the drafts and what was published.

## Rules

- Never publish without explicit confirmation of that publication.
- Never overwrite an existing page without showing the difference first.
- Never change the decision of an existing ADR. If a decision is replaced, draft a new
  ADR that supersedes it, and change the old status only with permission.
- Never invent a rule, a reason or a date. Use `TODO`.
- Do not copy a guide into another page: link to it.
