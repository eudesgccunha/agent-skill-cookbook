# Harnesses

> Last verified: 2026-11-23 · Level: web · Basis: vendor docs and the skills CLI README; Codex, Cursor, OpenCode and Pi not run

How the same toolset applies to Claude Code, Codex, Cursor, OpenCode and Pi. Checked November 2026 against vendor docs and the `skills` CLI. Paths and flags change between versions, so verify before relying on them.

## What carries over

All five read the same skill format: a folder with a `SKILL.md`. So Pocock and Caveman skills are portable. What differs is how you install them, which hooks run, and where the instructions file lives.

| | Claude Code | Codex | Cursor | OpenCode | Pi |
|---|---|---|---|---|---|
| Instructions file | `CLAUDE.md` or `AGENTS.md` ([which one loads](../getting-started/setup.md#one-instructions-file-agentsmd)) | `AGENTS.md` (`~/.codex/AGENTS.md` for user level) | rules and `AGENTS.md` | `AGENTS.md` | `AGENTS.md`, falls back to `CLAUDE.md` |
| Skills dir (project) | `.claude/skills` | `.agents/skills` | `.agents/skills`, `.cursor/skills` | `.opencode/skills` | `.pi/skills` |
| Skills dir (user) | `~/.claude/skills` | `~/.agents/skills` (older docs: `~/.codex/skills`) | `~/.agents/skills`, `~/.cursor/skills` | `~/.config/opencode/skills` | `~/.pi/agent/skills` |
| Plugins | Yes, `/plugin` | Skills only (as far as found) | Skills, rules | Skills, plugins | Packages (`pi install`) |
| Subagents | Yes | Limited | Yes | Yes | Only with a [subagent extension](pi.md#pi-install-a-subagent-extension) |

The non-Claude rows come from web search of vendor docs and the `skills` CLI README, not from running those tools. Treat as unverified.

## Install per harness

Generic installer for skills (pick agent with `-a`, global with `-g`):

```bash
npx skills@latest add mattpocock/skills
npx skills add juliusbrussee/caveman --skill "caveman" -g -a <agent> -y
```

Run the Pocock one without `-a` and choose skills and agent in the menu. Select only the ones in [skills/essentials.md](../skills/essentials.md).

| | Claude Code | Codex | Cursor | OpenCode | Pi |
|---|---|---|---|---|---|
| RTK | `rtk init -g` | Not in `rtk init --agent` list. Check the RTK README | `rtk init -g --agent cursor` | `rtk init -g --opencode` | `rtk init -g --agent pi` |
| Pocock | plugin or `npx skills` | `npx skills`, pick Codex | `npx skills`, pick Cursor | `npx skills`, pick OpenCode | `npx skills`, pick Pi |
| Caveman | plugin or `npx skills` | `npx skills` | `npx skills` | `npx skills` | `npx skills` |
| Ponytail | `/plugin install ponytail@ponytail` | `npx skills` | `npx skills` | `opencode-ponytail` package | `pi install npm:@dietrichgebert/ponytail` |

Do not install the same skill by plugin and by `npx skills`. It duplicates.

## One install for several agents

> Last verified: 2026-12-22 · Level: tested · Basis: `npx skills@latest add <local folder> -g -a claude-code` on Linux copied two skills to `~/.claude/skills`; the project-level and multi-agent behavior is from the author's test of 2026-12-21, not rerun

```bash
npx skills@latest add mattpocock/skills -a pi -a claude-code
```

In a project this writes `.agents/skills/` (read by Pi, OpenCode, Codex and Cursor) and links `.claude/skills/` for Claude Code. Add `--skill <name>` to install only what you need. Commit `.agents/skills/` and `skills-lock.json`. Do not run it for a skill you already have as a plugin.

| Agent | How you call a skill |
|---|---|
| Pi | `/skill:name` |
| Claude Code | `/name` |
| OpenCode | `@name` |
| Codex | `$name` |
| Cursor | `/name` |

Do not rely on `disable-model-invocation` in Codex or Cursor: Codex does not document it, and a [Cursor forum report](https://forum.cursor.com/t/disable-model-invocation-true-ignored-in-agents-skills/166846) says it is ignored. Cursor and OpenCode also read `.claude/skills/`, so look for duplicates.

## What changes in practice

- **Caveman auto-activation.** Installed through `npx skills`, it does not get activation rules. Turn it on with `/caveman`.
- **`cavecrew` subagents.** Written for Claude Code agents. On Pi and OpenCode, behavior depends on the subagent support you have. Untested.
- **RTK.** The hook only rewrites shell commands. Built-in read and search tools bypass it on every harness. Hook support varies per harness.
- **Cursor.** Rules still exist beside skills. Cursor 2.4+ has `/migrate-to-skills` to convert old rules and commands.
- **Pi.** Minimal by design. Few built-ins, so skills carry more weight. Install a [subagent extension](pi.md#pi-install-a-subagent-extension). `pi config` enables or disables individual skills and extensions.
- **Codex.** Reads `AGENTS.md` before work starts. Put the workflow block there.

## Instructions block for `AGENTS.md`

Use the [suggested `AGENTS.md` block](../getting-started/setup.md#suggested-agentsmd-block).

## Sources

- https://github.com/vercel-labs/skills (`npx skills` CLI)
- https://developers.openai.com/codex/skills (Codex)
- https://cursor.com/docs/skills (Cursor)
- https://opencode.ai/docs/skills (OpenCode)
- https://pi.dev (Pi) and its package pages: [pi-cursor-sdk](https://pi.dev/packages/pi-cursor-sdk), [pi-provider-litellm](https://pi.dev/packages/pi-provider-litellm) and [pi-subagents](https://pi.dev/packages/pi-subagents)
- `rtk init --help` (local, RTK)

> Last verified: 2026-12-22 · Level: read · Basis: Superpowers removed from this page; other claims not rechecked
