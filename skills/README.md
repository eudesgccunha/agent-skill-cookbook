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

## UI design (optional, third party)

> Last verified: 2026-12-04 · Level: tested · Basis: one run each on a throwaway landing page, Claude Code 2.1.336, `claude-sonnet-5-5`, Linux, Hallmark commit `04977e1`, Impeccable 4.13.1 commit `837f3a6` with `DO_NOT_TRACK=1`; Superpowers, Caveman and RTK also installed; no no-skill control; install and risk notes from reading

Not part of the author's base setup. The author decided to keep both after this test. One run each shows that a skill works, not that it beats a plain prompt.

| Skill | Use when |
|---|---|
| `hallmark` | You build a new page and want it to look less generic. It also has `redesign` and `audit` verbs for existing pages, which were not run. |
| `impeccable` | A UI exists and you want to refine or review it. It has many sub-commands; only `polish` was run. |

### Hallmark

Source: https://github.com/Nutlope/hallmark (MIT).

- **What it does:** gives the agent fixed design rules, deals a theme and a page shape, and checks the result with its own linter, `sloplint`.
- **Evidence:** task "build a landing page from this repo's `README.md`", with material, audience, use and tone in the prompt. The skill loaded when named. It built `index.html`, `tokens.css` and `base.css` in about 4 minutes. The agent reported 0 fails, 0 reflex findings and 0 warnings from `sloplint --render`. Visual quality against a plain prompt was not measured.
- **When it hurts:**
  - Process was cut short. In this run the agent skipped the separate hero check, reviewed its own work instead of using a fresh reviewer, and did not show its design choices before building.
  - Content was dropped. The page left out the Pi extension advice and the verification line convention.
  - The page still had layout defects that the next Impeccable run found, although the lint was clean. One word in the hero overflowed its column by 17px at 961px wide and by 4px at 1024px.
- **Risk:** it writes `.hallmark/` (screenshots, log) in your project. Its scripts can download photos from Wikimedia Commons, and call Together AI if `TOGETHER_API_KEY` is set. `install-hook.mjs` edits Claude Code settings; it was not run.
- **Install (session only, as tested):** clone, check out a commit you read, then start Claude Code with the folder as a plugin.
  ```
  git clone https://github.com/Nutlope/hallmark
  git -C hallmark checkout 04977e15f3dfd6ee4b74c887dac3eb52665d6c92
  claude --plugin-dir ./hallmark
  ```
  Invoke it as `/hallmark:hallmark`. The screenshot checks need Chrome and `puppeteer-core` (tested with 26.0.0, path given in `HALLMARK_PUPPETEER`).

### Impeccable

Source: https://github.com/pbakaus/impeccable (Apache 2.0).

- **What it does:** one skill with design sub-commands such as `polish`, `critique` and `audit`, plus a design detector that runs from hooks.
- **Evidence:** `polish` on the page that Hallmark built, so the two results are not independent. About 3 minutes, one file changed. Checked again with headless Chrome on the before and after files: the overflow above is gone, the two hero buttons now share a row at 390, 961 and 1024px wide, and the headline at 1024px went from 4 lines to 3. At 320x640 the buttons are still below the fold, as the agent said. It listed open questions instead of rewording copy.
- **When it hurts:**
  - It reported four detector warnings and changed nothing for them. It judged two as false positives.
  - The agent edited files through shell commands, so the per-edit hook (matcher `Edit|Write`) had nothing to match. Only the end-of-turn pass was seen in the session record.
- **Risk:** hooks on session start, after edits and at the end of a turn. On first use it downloads a binary (about 26 MB) from GitHub releases and checks it against a checksum shipped with the skill. The binary was not audited. With telemetry on, it records which design directions were shown and picked. See [security](../getting-started/security.md#skills-that-send-data-out).
- **Install (session only, as tested):**
  ```
  git clone https://github.com/pbakaus/impeccable
  git -C impeccable checkout 837f3a633eb52df8d0443b8b2cc67e06e8792a4d
  DO_NOT_TRACK=1 claude --plugin-dir ./impeccable/plugin
  ```
  Invoke it as `/impeccable:impeccable polish <file>`. `DO_NOT_TRACK=1` turns off telemetry, the online catalog of design directions and the update check, so the catalog was not tested.

## Security audit (optional, third party)

> Last verified: 2026-12-04 · Level: tested · Basis: one `quick` profile run on this repo at commit `5167001`, Claude Code 2.1.336, `claude-sonnet-5-5`, Linux, skill commit `c1c8a8c`; both validators run again on the results; other profiles not run; risk notes from reading

Source: https://github.com/cloudflare/security-audit-skill (MIT). Not part of the author's base setup. The author decided to keep it after this test.

| Skill | Use when |
|---|---|
| `security-audit` | You want to audit a whole repository and get a report with verified findings. For one PR or diff, see [Trail of Bits](essentials.md#security-trail-of-bits-keep-3). |

- **What it does:** runs reconnaissance, hunting, validation and reporting with separate agents. Each candidate goes to a fresh verifier that tries to disprove it. A short security question does not start the full run.
- **Evidence:** budget of 12 agent invocations, 11 used, about 9 minutes. Tokens for parent and agents: about 132k output, 0.9M cache write, 6.3M cache read. Result: no finding of low severity or higher, 1 confirmed informational (at that commit, the re-audit commands in [security](../getting-started/security.md#re-run-the-audit) skip some file types), 1 lead that needs a manual check, 1 candidate rejected. The target repo stayed unchanged.
- **When it helps:** it says what it did not cover, and it keeps unproven leads apart from confirmed findings.
- **When it hurts:**
  - Cost. It is large for a small repo of mostly Markdown.
  - A `quick` run is partial by definition. This repo has little code, so the run says little about what it finds in a real service.
- **Risk:** it starts many agents that read the whole repo and run shell commands. It runs code from the target only inside a sandbox; in this run the agent wrote its own runner. The agents themselves were not sandboxed. Reports go to `~/security-audit-skill/<repo-name>/`.
- **Install (session only, as tested):** the repo has no plugin manifest, so wrap the skill folder.
  ```
  git clone https://github.com/cloudflare/security-audit-skill cf
  git -C cf checkout c1c8a8c1471069fb0e188eeaff69b8e8db6564a8
  mkdir -p cf-plugin/.claude-plugin cf-plugin/skills
  cp -r cf/skills/security-audit cf-plugin/skills/
  echo '{"name":"cf-audit","version":"0.0.0"}' > cf-plugin/.claude-plugin/plugin.json
  claude --plugin-dir ./cf-plugin
  ```
  Then ask for a full audit and name the profile and the agent budget.
