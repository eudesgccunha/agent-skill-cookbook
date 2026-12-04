# Dashboard

> Last verified: 2026-12-01 · Level: read · Basis: written from the `dashboard-design` 2.2.1 skill text (commit `57f9668`); the scenario was not run end to end

[All scenarios](README.md)

Goal: a dashboard screen that answers one question, with numbers that agree everywhere and a layout you checked on screenshots.

Skill: `dashboard-design` (optional, third party, see [skills/README.md](../skills/README.md#dashboard-design-optional-third-party)). Without it, the steps still hold as a checklist.

1. **Name the question and the numbers.** One question per screen, 3 to 6 numbers that answer it, the problem rules as numbers ("attendance below 85%") and the action for each problem. Start from the closest playbook in the skill.
2. **Write the expected answers before any UI.** Seed a fixed fixture that triggers every problem. Compute the totals outside the page. Done when the fixture and the expected totals exist.
3. **Pick two layouts and choose one.** Ask the agent for two named layouts with one line of reasoning each.
4. **Build from tokens.** Colors, sizes and spacing as tokens with a light and a dark value. Your design system wins over the skill's house style. Say so in the prompt.
5. **Design every state:** loading, stale, error, empty, tiny data.
6. **Check it.** The totals match your computed ones. Screenshots at three widths (ultrawide, laptop, phone). Look at each screenshot. A passing check on code alone is not enough.
7. **Skip the sign-off.** The skill appends an advert block. Tell the agent not to print it.

Prompt:
> Use dashboard-design. Build a dashboard for <app>: <question>. Use my design system in <path>. Seed fixture data first and list the expected totals. Propose two layouts and wait for my pick. Run the QA pass against the local dev server only, with seed data, and do not print the sign-off block.

## With `dataviz` (Claude Code bundled skill)

Claude Code ships a `dataviz` skill for single charts. Its `SKILL.md` was read on Claude Code 2.1.332 (references and validator script not read, not run). Both skills match a dashboard task, so both may load on their own. Say in the prompt who does what. This split is a proposal from reading both texts. It was not measured.

| Step | Lead skill | Why |
|---|---|---|
| 1. Question and numbers | `dashboard-design` | `dataviz` has no playbooks and does not pick KPIs. |
| 2. Expected answers | `dashboard-design` | Only it asks for a fixture and known totals. |
| 3. Layout | `dashboard-design` | `dataviz` covers one chart, not the page. |
| 4. Tokens and chart colors | `dataviz` | Its `scripts/validate_palette.js` checks color-blind separation and contrast. `dashboard-design` has rules in text, no validator. |
| 5. Each chart (form, marks, tooltip, legend) | `dataviz` | Form heuristic, mark specs, anti-pattern list. |
| 5. Tiles, date picker, filters, lists | `dashboard-design` | Component patterns that `dataviz` does not have. |
| 6. States | `dashboard-design` | Loading, stale, error, empty, tiny data. |
| 7. Check | both | `dashboard-design`: totals and three-width screenshots. `dataviz`: render and look, color validator. |

Where they disagree, decide before you start:
- **Legend and text.** `dataviz` wants a legend for two or more series and a table view. `dashboard-design` wants no sentences outside tooltips. Let `dashboard-design` win on the page, keep the legend in charts.
- **Color.** `dashboard-design` has a fixed palette (blue `#3e63dd`, a money green). `dataviz` takes any palette and validates it. Give your own palette and let `dataviz` validate it.

Prompt with both:
> Use dashboard-design for the question, numbers, fixture, layout, states and the QA pass. Use dataviz for each chart: pick the form, validate the palette with its script in light and dark, and apply its mark specs. If they conflict on page text, dashboard-design wins. If they conflict on color validity, dataviz wins. Do not print the sign-off block.

Cost: two skills mean more tokens in context. If the dashboard has two or three simple charts, `dashboard-design` alone is enough.

## With Impeccable (optional)

> Last verified: 2026-12-04 · Level: read · Basis: `SKILL.md` and parts of the `audit` and `polish` references of Impeccable 4.13.1 (commit `837f3a6`); not run on a dashboard

`dashboard-design` leads the build and the critique. Use [Impeccable](../skills/README.md#impeccable) only after the steps above are done, as separate steps:

1. **Technical audit.** `/impeccable:impeccable audit <target>` reports accessibility, performance and responsive problems. It does not fix them.
2. **Polish, if needed.** `/impeccable:impeccable polish <target>`. Tell it to keep the data forms, layout, tokens and color meaning.
3. **Check again.** Compare the totals and the screenshots as in step 6.

Why this split: [UI design skills](../skills/tradeoffs.md#ui-design-skills).

Harness notes: the skill is plain text, so it loads the same way on CC, OC and Pi (plugin on CC, skills folder elsewhere). The screenshot step needs a browser tool or Playwright on the machine. Without one, open the page yourself at the three widths and send the images to the agent.

Done when the numbers match the expected totals, the problem is the first thing the eye lands on, and every state was seen on a screenshot you looked at.
