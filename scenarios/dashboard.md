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

Harness notes: the skill is plain text, so it loads the same way on CC, OC and Pi (plugin on CC, skills folder elsewhere). The screenshot step needs a browser tool or Playwright on the machine. Without one, open the page yourself at the three widths and send the images to the agent.

Done when the numbers match the expected totals, the problem is the first thing the eye lands on, and every state was seen on a screenshot you looked at.
