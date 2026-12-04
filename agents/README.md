# Agents

[Back to AI tools](../README.md)

Claude Code subagent definitions. Each file holds the stable rules, the tools and the report format of one agent. The skill that launches it sends only the data of the task.

| Agent | Purpose | Tools | Used by |
| --- | --- | --- | --- |
| [implementer](implementer.md) | Implements one substep in one worktree and ends with a commit. | Read, edit, search and shell. | [implement-feature](../skills/implementation/implement-feature/SKILL.md) |
| [reviewer](reviewer.md) | Reviews a commit range against its specification. | Read, search and shell. No editing tools. | [implement-feature](../skills/implementation/implement-feature/SKILL.md) |

The reviewer keeps the shell to read git history, so its read-only rule is not fully enforced by its tools.

## Installation

Link or copy each agent file (not this README) into `~/.claude/agents/` for all projects, or `.claude/agents/` inside one repository. Start a new session afterwards. In PowerShell, from the root of this repository:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\agents"
foreach ($agent in 'implementer', 'reviewer') { New-Item -ItemType SymbolicLink -Path "$HOME\.claude\agents\$agent.md" -Target (Resolve-Path "agents\$agent.md").Path }
```
