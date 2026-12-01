# Security policy

## Reporting a vulnerability

Do not open a public issue for a security problem.

Report it privately through GitHub: open the **Security** tab of this repository and choose **Report a vulnerability**. Expect an acknowledgement within a week.

## Scope

This repository holds documentation and a check script, not a runtime. Reports in scope:

- A page that tells readers to run a command that is unsafe, for example a `curl | sh` without a pinned version, or a skill that reads or sends secrets.
- A link that now points to a different or hostile destination.
- A secret, an internal URL or private data that was committed.
- A flaw in `scripts/check.py`.

## Not in scope

The behavior of the tools the pages describe (Claude Code, OpenCode, Pi, Codex, Cursor and the skills themselves).
