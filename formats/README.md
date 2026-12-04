# Text formats

[Back to AI tools](../README.md)

The formats of the texts that the story skills publish, and how a skill gets a text
written by the [story-writer](../agents/story-writer.md) agent. Each format has four
parts: audience, context needed, sections and rules.

| Type | Format | Title |
| --- | --- | --- |
| Pull request description | [pull-request.md](pull-request.md) | Yes |
| Card comment | [card-comment.md](card-comment.md) | No |
| New follow-up card | [new-card.md](new-card.md) | Yes |
| Wiki page | [wiki-page.md](wiki-page.md) | Yes |

## How a skill uses the writer

1. **Choose the format.** If the project has `.workflow/formats/<type>.md`, it replaces
   the default of the same name as a whole. Otherwise use the file in this folder.
2. **Gather the context** that the format asks for, as absolute paths and facts written
   in the task. The writer only reads: it cannot run `git` or open the tracker. Write
   command output, such as a log and diff, to a file in a temporary folder outside the
   repository and add that folder to the inventory of the run, when there is one.
3. **Choose the language.** Use the one the skill states for that text. When it states
   none, use the language of the story document.
4. **Launch the `story-writer` agent** with this task:

   ```text
   - Type: <type>
   - Format file: <absolute path>
   - Language: <language>
   - Context files: <absolute paths, each with what it is>
   - Facts: <what is not in a file, such as test results and links>
   ```

5. **Check the result.** On `missing_context`, give the missing items and launch it
   again, or ask the user for what only they know. Never fill a gap by guessing. On
   `done`, compare the claims with your evidence before you use the text.
6. **Publish as the skill says.** The writer never publishes. The skill chooses the
   target and keeps its own permissions and confirmations.

If the client does not offer the agent, launch a general-purpose subagent with the body
of its definition before the task, or write the text yourself following the format, and
tell the user once that the agent is not installed.
