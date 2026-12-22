# Refactor

> Last verified: 2026-11-23 · Level: read · Basis: written from the skill texts and docs; the scenario was not run end to end

[All scenarios](README.md)

Goal: change structure, not behavior.

1. **Pin behavior** with tests. Missing coverage: add tests first (`tdd`).
2. **Choose the shape** with `codebase-design`. Big redesign: `grill-with-docs` first.
3. **Move in small steps.** Run tests after each.
4. **Review** with `code-review`.

Done when tests pass unchanged and the diff shows no behavior edits.

Harness notes: `code-review` needs subagents. On Pi, install the [subagent extension](../harnesses/pi.md#pi-install-a-subagent-extension) first.

> Last verified: 2026-12-03 · Level: read · Basis: goal, harness notes and done-when added from the other pages of this guide and the skill texts; not run end to end

> Last verified: 2026-12-22 · Level: read · Basis: Superpowers steps replaced by Pocock skills or plain steps, from skill names and descriptions; not run end to end
