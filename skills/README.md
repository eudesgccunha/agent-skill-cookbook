# When to use each skill

> Last verified: 2026-11-23 · Level: read · Basis: skill texts of the installed plugins; Ponytail from a third-party guide

Descriptions come from the installed plugins (November 2026). Verify against your install with `/skills`.

## RTK

No skill. A Bash hook rewrites commands (`git status` becomes `rtk git status`) and compresses output. Always on. It does not cover Read, Grep or Glob.

## Pocock (you invoke)

| Skill | Use when |
|---|---|
| `grill-me` / `grilling` | The plan is vague and there is no repo yet, or you want a stress test of a decision. |
| `grill-with-docs` | A repo exists. Same interview, but it writes ADRs and a glossary as it goes. Default for design. |
| `setup-matt-pocock-skills` | Once per repo, before the other engineering skills. Sets the issue tracker, label vocabulary and doc layout. |
| `domain-modeling` | Terms are ambiguous, or a decision needs an ADR or glossary entry. |
| `to-spec` | A conversation already settled the design. Turns it into a spec in the issue tracker, no new interview. |
| `implement` | A spec or set of tickets exists and you want it built. |
| `tdd` | You want test-first work. |
| `diagnosing-bugs` | Something is broken, flaky or slow. |
| `codebase-design` | You shape a module interface or seam. |
| `code-review` | Before a PR. Checks repo standards and the originating spec. |
| `pr` | You need a PR body. |
| `prototype` | You need a throwaway answer to a design question. |
| `research` | You need facts from primary sources saved in the repo. |
| `wizard` | Steps only a human can do: credentials, dashboards, cutovers. |
| `writing-for-agents` | You edit `AGENTS.md`, `CLAUDE.md` or a skill. |
| `wayfinder` | The work is more than one session can hold. Maps decision tickets on your issue tracker and resolves them one at a time. You invoke it. |
| `handoff` | A fresh agent must continue the work. Writes a handoff document in the temporary directory. You invoke it. |
| `retro` | A session ended and you want to improve the agent's environment for later runs. You invoke it. |
| `improve-codebase-architecture` | You look for refactors that deepen modules. Builds an HTML report, then grills you on the one you pick. You invoke it. |

> Last verified: 2026-12-03 · Level: read · Basis: skill texts of `wayfinder`, `handoff`, `retro` and `improve-codebase-architecture` in the installed Pocock 1.3.1 plugin; none was run for this row

## Superpowers (the session-start hook picks skills for you)

| Skill | Use when |
|---|---|
| `using-superpowers` | Loaded automatically at session start. Makes the agent check for a skill before answering. |
| `brainstorming` | Creative or design work. Skip it in this setup: `grill-with-docs` does that job. |
| `writing-plans` | A spec exists for a multi-step task, before touching code. |
| `using-git-worktrees` | Feature work needs isolation from the current workspace. |
| `executing-plans` | You run the plan yourself in the current session. |
| `subagent-driven-development` | The plan has independent tasks that subagents can take. |
| `dispatching-parallel-agents` | Two or more tasks share no state and do not depend on each other. |
| `test-driven-development` | Implementing any feature or bugfix, before writing implementation code. |
| `systematic-debugging` | Any bug, test failure or odd behavior, before proposing a fix. |
| `verification-before-completion` | About to say "done", commit or open a PR. Forces you to run checks first. |
| `requesting-code-review` | A major task or feature is done, before merge. |
| `receiving-code-review` | Review feedback arrived. Verify it before applying it. |
| `finishing-a-development-branch` | Work is complete and tests pass. Decide how to integrate. |
| `writing-skills` | You create or edit a skill. |

Overlap with Pocock: TDD, debugging, review. Pick one family per stage.

## Ponytail (optional)

Not installed in the author's setup. The notes below come from its README as summarized in a third-party install guide, so test in a throwaway repo first.

- **What:** makes the agent write less code (YAGNI).
- **Use when:** the agent over-builds, adds abstractions nobody asked for, or inflates diffs.
- **Skip when:** the agent already stays in scope. Superpowers plus a tight `AGENTS.md` is often enough.
- **Toggle:** `/ponytail` to enable, "stop ponytail" to disable.
- **Install (Claude Code):**
  ```
  /plugin marketplace add DietrichGebert/ponytail
  /plugin install ponytail@ponytail
  ```
- **Gotcha:** its hooks run in Node. With nvm, `node` must be on the PATH of non-interactive shells, or the hooks stay silent.

Source: https://github.com/DietrichGebert/ponytail

## Caveman (optional)

| Skill | Use when |
|---|---|
| `caveman` | Execution phases. Turn it off for design and teaching. |
| `caveman-commit` | You want a compact Conventional Commits message. |
| `caveman-review` | You want one-line review findings. |
| `caveman-compress` | A memory file such as `CLAUDE.md` is large. |
| `caveman-stats` | You want real token usage for the session. |
| `cavecrew` | Delegate code search, small edits or diff review to cheap subagents. |
| `caveman-explore` | You are new to a repository, or a direct search failed. A read-only explorer that returns `path:line` only. |
| `caveman-help` | You forget the modes and commands. |

> Last verified: 2026-12-03 · Level: read · Basis: skill text of `caveman-explore` in the installed Caveman plugin

## Dashboard design (optional, third party)

> Last verified: 2026-12-01 · Level: read · Basis: skill texts of `dashboard-design` 2.2.1 (commit `57f9668`) and a static audit; only the sign-off behavior was run (see Evidence); no quality benchmark

Not part of the author's base setup. Added for people who build dashboards. Source: https://github.com/abdiraimov-otabek/dashboard-design-skill (MIT, one author, created October 2026).

| Skill | Use when |
|---|---|
| `dashboard-design` | You build, redesign or critique an analytics, revenue, ops or admin dashboard, or any data-heavy screen. |

- **What it does:** a seven-step method for data screens (one question per screen, a form for each number, a layout, tokens, components, states, a QA pass on screenshots), plus ten playbooks and eight named layouts. Web (React and Tailwind snippets) and SwiftUI.
- **When it helps:** a blank-page dashboard task, where it gives a draft to start from, a checklist of honesty rules (the same number everywhere, no red `-100%` on a tiny base) and a critique format.
- **When it hurts:**
  - Size. `SKILL.md` is about 125 lines. The 13 reference files add up to roughly 30k tokens if the agent loads all of them. Steps load them one at a time, so a normal run costs less. Not measured.
  - Taste. The "house style" (wordless cards, one blue accent) is the author's. Your design system wins over it, but you must say so.
  - Overlap. Claude Code bundles a `dataviz` skill for single charts. Both can match a dashboard task. Split the work, `dashboard-design` for the screen and `dataviz` for each chart and its palette, or use one. See [Dashboard](../scenarios/dashboard.md#with-dataviz-claude-code-bundled-skill).
- **Evidence:** the skill claims it is distilled from 127 dashboards and checked on screenshots. No benchmark and no eval in its repo. Quality is unproven. What was checked:
  - `skillctl audit` (agent-skills-platform `e6c0c8f`) on 2026-12-01: verdict `suspicious`, two medium findings. `AU007` (unpinned install in `references/qa.md:60`) is real. `AU006` ("sends data to an analytics service", `references/sources.md:65`) is a false positive: the line cites Plausible as a design reference. The scanner has no rule for the advert sign-off.
  - `tested`, one claim only. Claude Code 2.1.333, `claude-sonnet-5-5`, task "add a metrics page to a Go web panel", plugin loaded from commit `57f9668`. The sign-off block appeared in 3 of 3 runs when the prompt did not mention it, and in 0 of 3 runs when the prompt said not to print it. The skill loaded in 6 of 6 runs when the prompt named it.
  - An A/B on output quality (no skill, skill, skill plus `dataviz`, 3 runs each) was run and is **invalid**. The command allowlist of the runner denied most `go build` and `go test` calls, so agents could not verify their work. No quality result is claimed.
- **Risk** (details in [security](../getting-started/security.md#skills-that-send-data-out)):
  - It tells the agent to end finished work with a block that advertises the author's three products, with `?ref=` links. It stops when you ask. Tell the agent up front to skip it.
  - The QA step runs `npm i -D playwright && npx playwright install chromium`, unpinned, and may create a throwaway account in your app through its sign-up API. Run it against a local dev server with seed data.
  - No hooks, no scripts, no MCP server. The only URLs in the skill files are the three advertised sites.
- **Install:** the plugin tracks the default branch, so it is not pinned. To pin, clone the repo at a commit you read and copy `skills/dashboard-design/` into your skills folder.
  ```
  /plugin marketplace add abdiraimov-otabek/dashboard-design-skill
  /plugin install dashboard-design@dashboard-design-skill
  ```
- **Scenario:** [Dashboard](../scenarios/dashboard.md).
