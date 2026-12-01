# Page template

Use this for a functional or an operational page. Remove the sections that do not apply.
Take the content from the evidence of the story; use `TODO: ask <who>` for what is not
there.

```markdown
# {Title}

**Status:** Draft
**Story:** [identifier and link]

## What it is

[Two or three sentences for someone who does not know the feature.]

## How it behaves

[The rules and the flow, as observable behavior. From the story and its acceptance
criteria. Include the errors and the edge cases that matter.]

## Configuration and operation

[Settings and secrets by name and purpose, never their values. Manual steps,
migrations and checks. From `operations.md`. Link the current operating guide instead
of copying it.]

## Where it lives

[The main files, endpoints, tables or screens, with links.]

## Decisions and limits

[Links to the ADRs and a short list of the accepted limits.]
```
