# CPSC 491 — Group 〈N〉 〈Group Name〉

> **Copy this file to `README.md` in YOUR repository and fill it in.**
> (In the course repository the root `README.md` is the setup guide, so the
> team README model lives here.)

**Project title:** 〈Title〉
**Sponsor:** 〈sponsor project code, e.g. ABC-1 / independent〉
**Section:** 〈01 (Tue) | 05 (Wed)〉

## Team

| Name | GitHub | Role | Leader |
|---|---|---|---|
| 〈Last, First〉 | @〈username〉 | 〈e.g. backend, test lead〉 | ✅ |
| 〈…〉 | @〈…〉 | 〈…〉 | |
| 〈…〉 | @〈…〉 | 〈…〉 | |
| 〈…〉 | @〈…〉 | 〈…〉 | |

**Contact person:** 〈Name〉 — 〈email〉

## Links

- **Project report:** [`report/report.md`](report/report.md)
- **Project board:** 〈paste your Projects board URL〉
- **Product:** [`app/`](app/) — run instructions in its README
- **Specifications:** [`docs/specs/`](docs/specs/) · **Designs:** [`docs/design/`](docs/design/)
- **Sprint reviews:** [`docs/sprint-reviews/`](docs/sprint-reviews/)
- **CPSC 490 proposal (reference copy):** [`proposal/`](proposal/)
- **Our CPSC 490 repository:** 〈URL〉 (frozen; this repository continues it)

## Project summary

〈3–5 sentences a stranger can understand: the problem, your approach, what
exists at the end of the semester.〉

## How to run it

〈The shortest path from a fresh clone to the running product. The full
version is `app/README.md` and the report's Appendix I.〉

## How we work

- Four sprints (`Sprint 1`–`Sprint 4` milestones), each from one sprint
  meeting to the day before the next.
- One branch: `main`, protected. Every change lands by pull request; **the
  author never approves their own PR**.
- Every issue carries: assignee (owner), milestone (sprint), `priority:`,
  and a `sp:` story-point label.

## Our CI gate with AI

| Layer | What we run | Where |
|---|---|---|
| 1. Checks that decide | 〈build, tests, linter〉 + the repository harness + the PR check | [`.github/workflows/ci.yml`](.github/workflows/ci.yml) |
| 2. Our rules for Copilot | what a reviewer always checks | [`.github/copilot-instructions.md`](.github/copilot-instructions.md), [`AGENTS.md`](AGENTS.md) |
| 3. Copilot code review | 〈by hand when a PR is ready / automatic by ruleset〉, effort Lite | pull requests |
| 4–5. Agents (optional) | 〈none / what you use〉 | 〈links〉 |

AI tools are used and disclosed in every pull request and in the report's
*AI Usage* section. The report's text is ours.
