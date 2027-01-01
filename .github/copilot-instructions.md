# Instructions for GitHub Copilot in this repository

<!-- Copilot code review and the Copilot cloud agent read this file on every
     request. Fill in the 〈brackets〉 as a team, in a pull request a teammate
     reviews, and keep it under about two pages: for every line ask "would
     removing this cause a mistake?". When Copilot misses something a teammate
     catches, add the rule here: that history is sprint evidence
     (docs/ai-on-github.md, layer 2). -->

## The project

- CPSC 491 Senior Capstone Project, Spring 2027. Group 〈N〉 〈name〉.
- 〈One or two sentences a stranger understands: what the product does and for whom.〉
- Stack: 〈languages, frameworks, services, database〉.
- The product's code is in `app/`. Specifications are in `docs/specs/`,
  designs in `docs/design/`, the project report in `report/report.md`.

## Build, test, lint

Run these from the repository root. A change is not ready until all pass.

- Install: 〈command〉
- Build: 〈command〉
- Tests: 〈command〉
- Lint or format check: 〈command〉
- Repository harness: `python .github/scripts/check_repo.py`

## When you review a pull request

Check these first, and say which you checked:

1. The change does what the linked issue's acceptance criteria say, as written.
2. Every new behavior has a test, and the failure case has one too.
3. No existing test was weakened, skipped or deleted to make the change pass.
4. No secret, token, password or personal data is added to any file.
5. 〈Your team's rule: e.g. every API endpoint validates its input.〉
6. 〈Your team's rule: e.g. database access only through the repository layer.〉

Do not comment on formatting the linter already enforces. Say plainly when
you could not verify something.

## When you write code here

- One issue per pull request. Branch name `<issue-number>-short-slug`. The
  pull request body says `Closes #<issue>` and keeps the template's
  "What I verified" and "AI use" sections.
- Follow the existing style of the file you change. Do not add a dependency
  without saying why in the pull request.
- Never change a test, an acceptance criterion or a CI check so that failing
  work passes. Never rename the three required CI jobs.
- Never write or rewrite the text of `report/report.md`: the students write
  the report themselves. Diagrams, tables of measured results and code
  listings for it are fine.
- 〈Naming, error handling, logging and other conventions of your stack.〉

## People decide

A teammate who is not the author approves every pull request. Scope, design
trade-offs that outlive the sprint, and whether a story is done are decided
by the team, not by an assistant.
