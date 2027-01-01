# AGENTS.md

Instructions for any coding agent that works in this repository (the Copilot
cloud agent, Copilot CLI, Claude Code, Codex, Cursor, Gemini CLI and others
read this file).

**The team's rules live in one place:
[`.github/copilot-instructions.md`](.github/copilot-instructions.md).** Read
it before you change anything: it says what the project is, how to build,
test and lint it, and what a reviewer checks. This file only adds what an
agent that acts on its own needs to know.

## Before you start

- Work on one issue. Quote its acceptance criteria in your plan, as written.
- If the issue has no acceptance criteria, stop and ask for them.

## While you work

- Branch from `main`: `<issue-number>-short-slug`. Never push to `main`.
- Run the build, the tests, the linter and
  `python .github/scripts/check_repo.py` before you open the pull request.
- Keep the change small: about 10 files or 500 lines at most. Split larger
  work and say how.
- Do not edit `.github/workflows/`, `.github/scripts/check_repo.py`, branch
  protection or these instruction files to make your change pass. If a check
  is wrong, say so in the pull request and leave it for a person.
- Do not write the text of `report/report.md`.
- Never commit a secret. Use repository secrets and environment variables.

## When you finish

- Open a pull request into `main` with `Closes #<issue>`, what changed, what
  you verified and how (commands and their results), and what you could not
  verify.
- Fill in the "AI use" section: name yourself as the tool.
- A person approves workflow runs on your pull request, and a teammate who
  did not start you reviews and approves it. Do not merge.
