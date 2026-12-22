# Cutting token cost

> Last verified: 2026-11-23 · Level: read · Basis: skill descriptions; savings not measured

| Lever | Saves | Use when |
|---|---|---|
| RTK | Input tokens from command output | Always on |
| Caveman | Output tokens | Execution phases. Off for design and teaching |
| `caveman-compress` | Input tokens from memory files | `CLAUDE.md` or notes grow large |
| `cavecrew` subagents | Main-context tokens | Locating code, small edits, diff review |
| `caveman-stats` | Nothing, it measures | Check real usage in a session |

Check RTK with `rtk gain`.

> Last verified: 2026-12-22 · Level: web · Basis: a third-party summary of a JetBrains test, not reproduced

A [summary of a JetBrains test](https://www.mindstudio.ai/blog/claude-token-saving-plugins-tested/) reports no relevant saving from RTK. The author keeps RTK for now. Measure on your own work before you adopt it.

Ponytail is a different lever: it cuts code the agent writes, not tokens. See [Ponytail](../skills/README.md#ponytail-optional).
