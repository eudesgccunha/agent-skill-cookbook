# New feature

> Last verified: 2026-11-23 · Level: read · Basis: written from the skill texts and docs; the scenario was not run end to end

> Last verified: 2026-12-03 · Level: read · Basis: step 1 glossary file name only, from the CHANGELOG and skill text of the installed Pocock plugin 1.3.1 (rename in mattpocock/skills PR #1120); later versions not checked

[All scenarios](README.md)

Goal: agree on the design first, then build it test-first.

1. **Align.** `grill-with-docs` with a repo (`grill-me` without). Output: decisions in `docs/adr/` and `GLOSSARY.md`.
2. **Name things.** `domain-modeling` if terms are unclear.
3. **Plan.** `to-spec`, then `to-tickets`.
4. **Isolate** (optional, bigger work): `git worktree add`.
5. **Build.** `implement`, with `tdd` one small step at a time.
6. **Verify.** Run the project's test and lint commands and paste the output.
7. **Ship:** [Review and PR](review-and-pr.md).

Turn Caveman on from step 3. Keep it off for steps 1 and 2.

Prompt:
> Use grill-with-docs. Feature: <what>. Constraints: <list>. Ask me one question at a time.

Harness notes: CC and OC can build a whole spec with `implement-spec`, which uses subagents. Pi can too once the [subagent extension](../harnesses/pi.md#pi-install-a-subagent-extension) is installed. Without it, use `implement` ticket by ticket in one thread. Done when tickets are closed, tests pass and ADRs are written.

> Last verified: 2026-12-22 · Level: read · Basis: Superpowers steps replaced by Pocock skills or plain steps, from skill names and descriptions; not run end to end
