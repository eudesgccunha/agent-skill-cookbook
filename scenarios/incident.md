# Incident or live failure

> Last verified: 2026-11-23 · Level: read · Basis: written from the skill texts and docs; the scenario was not run end to end

[All scenarios](README.md)

Goal: a cause supported by evidence and a fix that goes through review.

1. **Read-only first.** Logs, `kubectl get`, `kubectl describe`. No writes.
2. **Rank causes with evidence** (`diagnosing-bugs`).
3. **Propose the fix as a PR.** Do not patch the cluster by hand (see the [Kubernetes rules](kubernetes-manifest.md)).
4. **Write it down.** `retro` after the session, ADR if a decision came out of it.

Harness notes: keep the harness read-only on the cluster. On Pi without a [subagent extension](../harnesses/pi.md#pi-install-a-subagent-extension), read logs in the main thread and let RTK trim output. Done when the cause has evidence, the fix is a pull request and the session is written down.

> Last verified: 2026-12-03 · Level: read · Basis: goal, harness notes and done-when added from the other pages of this guide and the skill texts; not run end to end
