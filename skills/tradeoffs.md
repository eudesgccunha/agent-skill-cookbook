# Conflicts and preferences

> Last verified: 2026-12-22 · Level: read · Basis: skill names and descriptions, and the author's own guide of 2026-12-21; the skills were not compared on any task

The author dropped Superpowers on 2026-12-22 and uses Matt Pocock's skills for the whole flow. This page says who wins when two skills fit. Picks come from reading, not from a benchmark.

## Which skill for each step

| Situation | Pick |
|---|---|
| Vague idea, no code | `grill-me` |
| Vague requirement in a repo | `grill-with-docs` |
| Conversation ready to become a spec | `to-spec` |
| Spec to split | `to-tickets` |
| Implement a spec or tickets | `implement`, or `implement-spec` with subagents |
| Test-first code | `tdd` |
| Any bug or performance regression | `diagnosing-bugs` |
| Review a diff before merge | `code-review` |
| Describe a pull request | `pr` |
| Pass the work to another agent | `handoff` |

Pocock has no skill that checks "done" claims. Put your test and lint commands in `AGENTS.md` and require them to run.

## Known conflicts

Names marked in [candidates](candidates.md) are untested.

| Conflict | Rule |
|---|---|
| `system-design` and `codebase-design` | Between services: `system-design`. Inside the code: `codebase-design` |
| `ai-engineering` and `evals-start` | Architecture in the first, measurement in the second |
| `ai-engineering` and `mcp-builder-portable` | The first decides if an MCP server fits, the second builds it |
| `skill-creator-portable` and `writing-for-agents` | A skill with tests: the first. `AGENTS.md`: the second |
| Postgres and ClickHouse skills | Use the one for the database where the SQL will run |
| `amazon-aurora-postgresql` and `supabase-postgres-best-practices` | Cluster and cost: AWS. SQL, schema and indexes: Supabase |
| `kubernetes-specialist`, `aws-containers`, `azure-kubernetes` | Inside the cluster: the first. The cluster and cloud: the provider skill |
| GitHub and GitLab pipeline skills | Follow the server in `git remote` |
| `aws-observability` and Grafana skills | Grafana by default, AWS only for CloudWatch and CloudTrail |
| Caveman and Humanizer | Caveman only in chat, Humanizer only in documents |
| Ponytail and `codebase-design` | The decided structure wins. Ponytail trims the excess |
| `security-audit`, `artex-skill`, `decepticon` | Code: the first. Running application: the second. Whole environment: the third |

## Setup before you use Pocock

1. **Install** (see [harnesses/README.md](../harnesses/README.md)).
2. **Run `setup-matt-pocock-skills` once per repo.** It is prompt-driven: it explores the repo, proposes answers, you confirm. It writes:
   - `docs/agents/issue-tracker.md`: where issues live. GitHub (needs the `gh` CLI), GitLab (needs `glab`), local markdown under `.scratch/`, or other.
   - `docs/agents/domain.md`: where `GLOSSARY.md` and ADRs live. Single context by default, multi-context for monorepos.
   - `docs/agents/triage-labels.md`: only if the `triage` skill is installed.
   - An `## Agent skills` block in your existing `CLAUDE.md` or `AGENTS.md`. It edits `CLAUDE.md` first when it exists. If you use an `@AGENTS.md` shim, move the block into `AGENTS.md` ([setup](../getting-started/setup.md#one-instructions-file-agentsmd)).
3. **For `code-review`:**
   - Have a spec source: an issue reference in the commit messages, a path you pass, or a file under `docs/`, `specs/` or `.scratch/`. With none, the Spec review is skipped.
   - Document your standards in `CODING_STANDARDS.md`, `CONTRIBUTING.md` or similar.
   - Subagent support. On Pi, install `pi-subagents` ([Pi extensions](../harnesses/pi.md#pi-install-a-subagent-extension)).
4. **For `tdd` and `diagnosing-bugs`:** create `GLOSSARY.md` and `docs/adr/` through `grill-with-docs` or `domain-modeling`. Both work without them.
5. **For `to-spec`, `to-tickets`, `triage`:** the issue tracker from step 2 must work.

Do not install the same skill through a plugin and through `npx skills`.

## UI design skills

> Last verified: 2026-12-04 · Level: read · Basis: skill texts of `dashboard-design` 2.2.1 (commit `57f9668`), Impeccable 4.13.1 (commit `837f3a6`: `SKILL.md`, parts of the `operate`, `audit` and `polish` references) and Hallmark commit `04977e1`; the skills were not compared on any task

The author's picks among the optional [UI design skills](README.md#ui-design-optional-third-party) and [`dashboard-design`](README.md#dashboard-design-optional-third-party). No measurement says which one is better. Use one design skill per task step.

| Task | Pick | Why, from the skill text |
|---|---|---|
| Build, redesign or critique a dashboard, stats page or data-heavy screen | `dashboard-design` | Playbooks, a form for each number, states, and checks that numbers agree. |
| Build a new landing, marketing or other page without data | `hallmark` | Made for new pages. |
| Refine, redesign or critique an existing UI without data (pages, forms, settings, app screens) | `impeccable` | Has commands for existing UI. `polish` keeps the current identity. |
| Technical check of any existing UI, dashboards included (accessibility, performance, responsive) | `impeccable audit` | A code-level audit that reports and does not fix. |
| Final polish of a finished dashboard, as a separate step | `impeccable polish` | Tell it to keep the data forms, layout, tokens and color meaning. |
| A single chart | `dataviz` | Claude Code bundles it. |

Impeccable also covers dashboards (its Operate mode). The author prefers `dashboard-design` there because its text goes further on the numbers.

Add these rules next to the table in your instructions file:
- Your design system wins over the taste of any of these skills.
- Use `hallmark` on an existing design only when you name it.
- Tell the agent not to print the `dashboard-design` sign-off block.
- A skill that you name in the prompt wins over the table.

The table is an instruction, not a block. Impeccable's hooks still run during dashboard work. `/impeccable:impeccable hooks off` turns its design detector off for a project (from its docs, not run).
