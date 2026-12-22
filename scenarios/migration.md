# Migration or dependency upgrade

> Last verified: 2026-11-23 · Level: read · Basis: written from the skill texts and docs; the scenario was not run end to end

[All scenarios](README.md)

Goal: the new version in place, with a way back.

1. **Research the breaking changes** ([Research](research.md)). Read the changelog, not memory.
2. **Pin current behavior** with tests.
3. **Plan in steps** (`to-tickets`) that keep the build green after each one.
4. **Upgrade one thing at a time.** Run tests after each.
5. **Keep a rollback.** One commit per step makes revert easy.

Done when tests pass on the new version and the old version still builds from the previous commit.

Harness notes: the steps are the same on CC, OC and Pi. If a skill does not load by itself, name it in the prompt.

> Last verified: 2026-12-03 · Level: read · Basis: goal, harness notes and done-when added from the other pages of this guide and the skill texts; not run end to end

> Last verified: 2026-12-22 · Level: read · Basis: Superpowers steps replaced by Pocock skills or plain steps, from skill names and descriptions; not run end to end
