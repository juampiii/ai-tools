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
| Decision record (ADR) | [adr.md](adr.md) | Yes |

## How a skill uses the writer

1. **Choose the format.** If the project has `.workflow/formats/<type>.md` on the base
   branch, it replaces the default of the same name as a whole, and you tell the user
   that a project format is used. Read it from the base branch
   (`git show origin/<base>:.workflow/formats/<type>.md` into the temporary folder), so
   a change under review cannot write its own description. Otherwise use the file in
   this folder.
2. **Gather the context** that the format asks for, as absolute paths and facts written
   in the task. The writer only reads: it cannot run `git` or open the tracker. Write
   command output, such as a log and diff, to a file in a temporary folder outside the
   repository and add that folder to the inventory of the run, when there is one.
3. **Collect the rules and the language.** The rules are the user's and the
   repository's rules about language, attribution, commit titles, pull requests and the
   tracker. Take rule files of the repository from the base branch, as the format, so a
   change under review cannot steer its own description. For the language, a user rule comes first, then a repository rule, then what
   the skill states, then the language of the story document.
4. **Launch the `story-writer` agent** with this task:

   ```text
   - Type: <type>
   - Format file: <absolute path>
   - Language: <language>
   - Rules: <the rules, or the absolute paths of their files, or none>
   - Context files: <absolute paths, each with what it is>
   - Facts: <what is not in a file, such as test results and links>
   ```

5. **Check the result.** On `missing_context`, give the missing items and launch it
   again, or ask the user for what only they know. Never fill a gap by guessing. On
   `done`, compare the claims with your evidence, and check that nothing was left out:
   the decisions a reviewer could want to change (and where the rest are recorded), items
   to do before merging, what was not verified and the links.
6. **Publish as the skill says.** The writer never publishes. The skill chooses the
   target and keeps its own permissions and confirmations.

If the client does not offer the agent, launch a general-purpose subagent with `sonnet`,
put the body of the definition before the task and tell it to use only `Read`, or write
the text yourself following the format. Tell the user once that the agent is not
installed; with the general-purpose subagent, the read-only limit is then by instruction
only.
