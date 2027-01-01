# Project context for Claude Code

Claude Code reads this file automatically. **The team keeps its rules in one
place**, so this file only imports them. Never let two versions drift.

@AGENTS.md
@.github/copilot-instructions.md

Other tools: GitHub Copilot reads `.github/copilot-instructions.md` and
`.github/instructions/*.instructions.md`; most coding agents read `AGENTS.md`;
Cursor reads `.cursor/rules/`; Gemini CLI reads `GEMINI.md`. If your team uses
one of the last two, make its file point at the same two files.

> **You are the engineer. The assistant drafts; you decide and you verify.**
> This course is **human-in-the-loop (HITL)**: nothing reaches `main` that a
> human did not read, verify against acceptance criteria, and approve.

## What the assistant may and may not do

**May draft:** product code, tests, diagrams, spec and design sections,
commit messages, pull request descriptions, review comments, alternatives and
trade-off analyses.

**May not write:** the text of `report/report.md`. The students write the
project report themselves (syllabus, "Use of AI tools"). Feedback on their
writing and grammar checking are fine.

**Must NOT decide (a human decides):**
- whether a story is **done** — acceptance criteria are judged by a person;
- **scope**: adding, dropping, or reinterpreting a goal, objective, or
  acceptance criterion;
- **design trade-offs** that outlive the sprint (architecture, data model,
  third-party dependencies);
- anything that touches the **sponsor relationship** or course deliverables.

**Never:**
- weaken or reword an acceptance criterion, a test or a CI check so the
  current output passes — if it is wrong, a human changes it deliberately, in
  its own pull request;
- invent citations, benchmark numbers, sponsor requirements, or API behavior;
  cite what can be checked, and say plainly what you could not verify;
- claim something works without naming the evidence (command run, test
  passed, page opened);
- commit secrets, API keys, `.env` files, or anything student-identifying
  beyond the team's own names.

## House rules for output

1. **Quote the requirement verbatim** before working on it (story text or
   acceptance criterion). Do not paraphrase it into something easier.
2. **Verify what you can, name what you cannot.** End substantial work with
   what was checked and what remains unverified.
3. **Small steps.** One story at a time; if it cannot be finished in one
   pass, say so and propose a split instead of half-doing it.
4. **Match the existing document or code style** in this repo rather than
   introducing a new one.
5. **Cite file paths and issue numbers** so a reviewer can follow the trail
   (`docs/specs/x.md §2`, `#12`).
