# Scenarios

> Last verified: 2026-11-23 · Level: read · Basis: written from the skill texts and docs; the scenario was not run end to end

Pick your task, follow the steps. Each scenario names the skills, what changes on Claude Code (CC), OpenCode (OC) and Pi, and how to know you are done.

Every skill named here is in the [skill catalog](../skills/README.md). The ones to install first are in [skills/essentials.md](../skills/essentials.md). Install, paths, instructions files and RTK per harness are in [harnesses/README.md](../harnesses/README.md).

## Quick pick

| I want to... | Go to |
|---|---|
| Fix a bug | [Bug fix](bug-fix.md) |
| Build a new feature | [New feature](new-feature.md) |
| Write or change a Kubernetes manifest | [Kubernetes manifest](kubernetes-manifest.md) |
| Understand an unfamiliar codebase | [Architecture exploration](architecture-exploration.md) |
| Draw a diagram | [Diagram](diagram.md) |
| Build or critique a dashboard | [Dashboard](dashboard.md) |
| Restructure code without changing behavior | [Refactor](refactor.md) |
| Review a branch or open a PR | [Review and PR](review-and-pr.md) |
| Upgrade a dependency or migrate | [Migration](migration.md) |
| Plan work too big for one session | [Large work](large-work.md) |
| Look up docs or API facts | [Research](research.md) |
| Investigate a live failure | [Incident](incident.md) |

## How the harnesses differ

| | CC | OC | Pi |
|---|---|---|---|
| Skills load | Picked from the description, or `/name` | Invoke by name, or list them in `AGENTS.md` | Invoke by name, or list them in `AGENTS.md` |
| Subagents (`cavecrew`, `implement-spec`) | Yes | Yes | Only after you install a subagent extension ([Pi extensions](../harnesses/pi.md#pi-install-a-subagent-extension)). Without it, one thread |

If a skill does not load by itself, name it in the prompt: "use diagnosing-bugs".

## Tips that apply everywhere

- Start a new session per task. Context from the last task misleads the next.
- Ask for evidence: file and line, command output, test result.
- RTK runs in the background. Check it with `rtk gain`.
- Caveman: on for execution, off for design and teaching.
- If a skill seems missing, run `/skills` (CC) or list the skills folder (OC, Pi), then name the skill in your prompt.

> Last verified: 2026-12-22 · Level: read · Basis: Superpowers steps replaced by Pocock skills or plain steps, from skill names and descriptions; not run end to end
