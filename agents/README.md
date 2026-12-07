# Agents

[Back to AI tools](../README.md)

Claude Code subagent definitions. Each file holds the stable rules, the tools and the report format of one agent. The skill that launches it sends only the data of the task.

| Agent | Purpose | Tools | Used by |
| --- | --- | --- | --- |
| [story-implementer](story-implementer.md) | Implements one substep in one worktree and ends with a commit. | Read, edit, search, shell, `Monitor` and `Skill`. | [implement-feature](../skills/implementation/implement-feature/SKILL.md) |
| [story-reviewer](story-reviewer.md) | Reviews a diff against its specification. | Read and search only. | [implement-feature](../skills/implementation/implement-feature/SKILL.md) |
| [story-writer](story-writer.md) | Writes the outward texts of a story from a [format](../formats/README.md). Uses `sonnet`. | `Read` only. | refine-feature, plan-feature, implement-feature, document-feature, draft-docs |

The names are specific because an agent of a repository (`.claude/agents/`) replaces a
user-level agent of the same name. The reviewer has no shell, so the orchestrator gives
it the diff as a file. On macOS, Linux and WSL, `Glob` and `Grep` may be absent, and the
reviewer then only reads files.

## Installation

Link each agent file (not this README) into `~/.claude/agents/` for all projects, or
`.claude/agents/` inside one repository. In PowerShell, from the root of this repository
(creating links may require Developer Mode):

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\agents"
foreach ($agent in 'story-implementer', 'story-reviewer', 'story-writer') { New-Item -ItemType SymbolicLink -Path "$HOME\.claude\agents\$agent.md" -Target (Resolve-Path "agents\$agent.md").Path }
```

Then start a new session and check that the three agents are offered. The documentation of
Claude Code does not say whether it reads linked agent files; if they are missing, copy
the files instead and copy them again after each change.
