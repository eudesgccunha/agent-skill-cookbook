# agent-skill-cookbook

The skills and practices one developer uses, with the evidence level of each. Covers Matt Pocock's skills, RTK, Caveman and Ponytail, across Claude Code, OpenCode and Pi (plus Codex and Cursor notes).

## Scope and evidence

"Best" here means best **for the author's scenarios**: bug fixes, new features, Kubernetes manifests, architecture exploration and diagrams, on Pi, OpenCode and Claude Code. It does not mean best in the community. Your scenarios may differ, so read the trade-offs and test the picks on your own work.

Every page says how it was checked (`tested`, `read` or `web`). Today almost all pages are `read` or `web`: the picks come from reading skill texts and docs, not from measurements. The plan is to measure them with [harness-bench](https://github.com/eudesgccunha/harness-bench), which ranks harness and model pairs by cost per solved task. A [skills axis](https://github.com/eudesgccunha/harness-bench/blob/main/docs/skills-axis.md) for it is designed but not built. Until a measurement covers a pick, treat it as the author's opinion.

## Tools at a glance

| Tool | What it does | How it runs |
|---|---|---|
| RTK | CLI proxy that compresses command output | Automatic (Bash hook) |
| Pocock skills | The whole flow: grilling, spec, tickets, implement, TDD, review, PR | You invoke them, or the agent picks them |
| Caveman | Short replies, fewer output tokens | Mode you toggle |
| Ponytail (optional) | Makes the agent write less code | Mode you toggle |

Recommended base: RTK + Matt Pocock's skills, which drive the work from requirement to pull request. Other skills come in only where Pocock has nothing: design of UIs and systems, databases, cloud, CI, observability, security, evals and prose. On Pi, also install a subagent extension, and optionally the Cursor and LiteLLM provider extensions ([Pi extensions](harnesses/pi.md#pi-install-a-subagent-extension)). Caveman and Ponytail are optional.

## Rule of thumb

One skill per step. Drive with Pocock. Compress with RTK, and Caveman in chat only.

Superpowers was part of this setup until 2026-12-22 and is not anymore. Who wins when two skills fit: [skills/tradeoffs.md](skills/tradeoffs.md). Skills the author has not used yet: [skills/candidates.md](skills/candidates.md).

**Before you install anything, read [security](getting-started/security.md).** Then follow [setup](getting-started/setup.md) and pick a [scenario](scenarios/README.md).

## Contents

| Folder | What is inside |
|---|---|
| [getting-started/](getting-started/) | [Setup](getting-started/setup.md) and [security](getting-started/security.md). Read both first |
| [scenarios/](scenarios/README.md) | Step-by-step recipes: bug fix, new feature, Kubernetes manifest, architecture exploration, diagram, refactor, review and PR, migration, large work, research, incident |
| [skills/](skills/README.md) | [Catalog](skills/README.md) of when to use each skill, the [essentials](skills/essentials.md) worth installing, [conflicts and preferences](skills/tradeoffs.md), and untested [candidates](skills/candidates.md) |
| [harnesses/](harnesses/README.md) | Claude Code, OpenCode, Pi, Codex and Cursor: install, paths, differences. [Pi extensions](harnesses/pi.md) |
| [practices/](practices/README.md) | Cross-cutting good practice, starting with [cutting token cost](practices/token-cost.md) |
| [examples/](examples/diagrams/harness-bench-run-flow.html) | Reference artifacts, such as an HTML diagram |

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Every page has a `Last verified` line with a date and an evidence level (`tested`, `read` or `web`). Run `python3 scripts/check.py` before a pull request.

## License

MIT. See [LICENSE](LICENSE).
