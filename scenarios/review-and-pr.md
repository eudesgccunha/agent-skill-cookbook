# Review and PR

> Last verified: 2026-11-23 · Level: read · Basis: written from the skill texts and docs; the scenario was not run end to end

[All scenarios](README.md)

Goal: a reviewed change and a pull request that a person can read.

1. **Review.** `code-review` against the base branch. Superpowers `requesting-code-review` is the alternative. Pick one.
2. **Handle feedback** with `receiving-code-review`: verify each point before applying it.
3. **Verify.** `verification-before-completion`.
4. **PR body** with `pr`. Commit with `caveman-commit` if you use Caveman.

Write commits and PR text in normal prose. People read them.

Harness notes: `code-review` needs subagents. On Pi, install the [subagent extension](../harnesses/pi.md#pi-install-a-subagent-extension) or use `requesting-code-review` and say it ran in one thread. Done when each review point is applied or answered, checks pass and the pull request is open.

> Last verified: 2026-12-03 · Level: read · Basis: goal, harness notes and done-when added from the other pages of this guide and the skill texts; not run end to end
