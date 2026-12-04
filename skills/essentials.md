# Essential skills

> Last verified: 2026-11-23 · Level: read · Basis: skill texts of the installed plugins; picks are the author opinion

You do not need every skill. This is the short list worth installing, and what to skip.

## Pocock: keep 7

| Skill | Why keep it |
|---|---|
| `grill-with-docs` | Best design starter: interview plus ADRs and glossary. |
| `grilling` | Primitive used by `grill-with-docs` and `grill-me`. Install it with them. |
| `domain-modeling` | Keeps the glossary and ADRs current. |
| `setup-matt-pocock-skills` | Run once per repo. The other engineering skills expect its config. |
| `diagnosing-bugs` | Strong loop for hard or flaky bugs. |
| `code-review` | Standards plus spec review before a PR. |
| `pr` | PR body in one step. |

Add later if the need shows up: `tdd`, `to-spec`, `implement`, `prototype`, `research`, `codebase-design`, `wizard`, `writing-for-agents`.

Some scenarios use skills outside this list: [Large work](../scenarios/large-work.md) uses `wayfinder` and `handoff`, [Incident](../scenarios/incident.md) uses `retro`, [Architecture exploration](../scenarios/architecture-exploration.md) uses `improve-codebase-architecture` and `codebase-design`, and [Refactor](../scenarios/refactor.md) uses `codebase-design`.

`tdd` is optional here only because Superpowers already ships `test-driven-development`. Keep one.

## Superpowers: keep 6

> Last verified: 2026-12-03 · Level: read · Basis: skill text of `receiving-code-review` in the installed Superpowers 7.0.2 plugin; the pick is the author opinion

| Skill | Why keep it |
|---|---|
| `writing-plans` | Turns a spec into steps before code. |
| `test-driven-development` | Test-first discipline for features and fixes. |
| `systematic-debugging` | Cause before fix. |
| `verification-before-completion` | Blocks "done" claims without proof. |
| `requesting-code-review` | Review gate before merge. |
| `receiving-code-review` | Verify review feedback before applying it. |

Skip `brainstorming` (grill covers design). The rest (`subagent-driven-development`, `dispatching-parallel-agents`, `using-git-worktrees`, `finishing-a-development-branch`) help on larger plans. Add them when you run multi-task plans.

Superpowers installs as a whole plugin on Claude Code, so every skill loads. Selective install is not confirmed. Disable what you skip through the "Superpowers" line in your `AGENTS.md`.

## When Pocock and Superpowers overlap

Both families ship TDD, debugging and review skills. Use one per stage. The pick for each stage is in one table: [Author preferences](tradeoffs.md#author-preferences). Full comparison and setup: [skills/tradeoffs.md](tradeoffs.md).

## Caveman: keep 3

| Skill | Why keep it |
|---|---|
| `caveman` | Shorter replies in execution phases. |
| `caveman-commit` | Compact Conventional Commits. |
| `caveman-compress` | Shrinks large memory files such as `CLAUDE.md`. Sends the file to the model vendor, see [getting-started/security.md](../getting-started/security.md). |

Optional: `caveman-explore` (used in [Architecture exploration](../scenarios/architecture-exploration.md)), `caveman-review` (one-line findings), `caveman-stats` (usage), `cavecrew` (needs subagents: native on Claude Code, a [subagent extension](../harnesses/pi.md#pi-install-a-subagent-extension) on Pi).

Skip: `caveman-setup`, `caveman-discover`, `caveman-evidence-review`, `caveman-learn`, `caveman-manage`, `caveman-optimize`. They belong to Caveman Cloud (spend observability), not day-to-day coding. They send data to a third party, see [getting-started/security.md](../getting-started/security.md).

## Security: Trail of Bits, keep 3

Source: [trailofbits/skills](https://github.com/trailofbits/skills) (about 8.4k stars on 2026-11-23, CC-BY-SA-4.0). Read the `SKILL.md` of each plugin. Not run on real work yet. Install only from the `trailofbits` org: forks and mirrors exist.

| Skill | Why keep it |
|---|---|
| `differential-review` | Security review of a PR or diff. Uses git blame, counts callers (blast radius), flags changed code with no test, writes a markdown report. Goes beyond `code-review`, which checks standards and spec. |
| `fp-check` | Verdict TRUE or FALSE POSITIVE for a suspected bug, with evidence. Verifies findings, does not hunt for new ones. Run it after any scanner or AI review. |
| `agentic-actions-auditor` | Static audit of GitHub Actions that run AI agents (Claude Code Action, Gemini CLI, Codex). Finds attacker input reaching the prompt, unsafe sandbox settings, wildcard allowlists. Reports only, does not edit. |

Install, inside Claude Code: `/plugin marketplace add trailofbits/skills`, then `/plugin install differential-review@trailofbits` (same for the other two).

Also built in: `/security-review` in Claude Code. The [Action version](https://github.com/anthropics/claude-code-security-review) is not hardened against prompt injection: use it on trusted PRs only.

Skip unless the scenario fits: `building-secure-contracts` (smart contracts), `c-review` (C/C++), `testing-handbook-skills` (fuzzers, sanitizers).

Security skills read your code and run `Bash`. Review a plugin before you install it, see [getting-started/security.md](../getting-started/security.md).

## Pi: required extension

On Pi, add a [subagent extension](../harnesses/pi.md#pi-install-a-subagent-extension) to this list.

## RTK

No skill to pick. Install the hook for your harness (see [harnesses/README.md](../harnesses/README.md)).

## Ponytail

Optional. Install only if the agent over-builds.
