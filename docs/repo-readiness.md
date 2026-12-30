# Group repository status: Sprint <N> readiness (a working product, the CI gate, the project report)

> **Starter page.** This file is generated each week during the term by the
> instructor's repository sweep — the `eval-repo` tool in
> `course/tools/claude-skills/eval-repo` (`sweep.mjs` gathers each group's
> repository state, `build.cjs` writes this page). Until the first sweep of
> Spring 2027 runs, it holds only the headings and the standing rules below.
> Earlier editions are in this file's git history.

## Word export check (<date>): fix these in `report.md`

I convert every group's `report/report.md` on `main` with pandoc and the course converter, using the command in the [setup guide](https://github.com/kyoungshin/CPSC491#readme). The table below lists what still comes out wrong in Word.

**〈placeholders〉:** the converter warns about any 〈…〉 left outside the guidance quotes, and Word prints it as typed. Template text in sections you have not written yet is expected early in the term, but none may remain in the Final Project Report (due Sun May 9).

| Group | What comes out wrong in Word |
|---|---|
| G01 | *(filled by the sweep)* |

**Jump to your group:**

| [**G01**](#g01) | [**G02**](#g02) | [**G03**](#g03) | [**G04**](#g04) | [**G05**](#g05) | [**G06**](#g06) | [**G07**](#g07) | [**G08**](#g08) | [**G09**](#g09) | [**G10**](#g10) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| [**G11**](#g11) | [**G12**](#g12) | [**G13**](#g13) | [**G14**](#g14) | [**G15**](#g15) | [**G16**](#g16) | [**G17**](#g17) | [**G18**](#g18) | [**G19**](#g19) | [**G20**](#g20) |

## The four rules of thumb

1. **Every PR references its issue, and every goal is cited in `report/report.md`.** Each PR says `Closes #N`. Epics and user stories are cited in the report's §1.3 *Goals and Objectives* as typed references such as `[epic:#1]` and `[story:#3]`. Every user story is broken down on the board into sub-issues: story → feature (or enhancement or bug) → task → sub-task. **Story points go on the user story only, once**; don't point its features or tasks. Every child issue has one assignee and the Sprint milestone, and moves across the board as you work. Steps: [git-workflow.md](https://github.com/kyoungshin/CPSC491/blob/main/docs/git-workflow.md); worked example: [#1 → #3 → #6 → #5 → #7](https://github.com/kyoungshin/CPSC491/issues/1).
2. **The code under `app/` always works on `main`.** Whatever is in it installs, runs and passes the *Build, test and lint* check. Each sprint, every story in scope works end to end, with a test for each of its acceptance criteria, and you demo it at your review. The folders mirror your architecture diagram, and `app/README.md` has run commands that work from a clean clone ([CI gate](https://github.com/kyoungshin/CPSC491/blob/main/.github/workflows/ci.yml)).
3. **The CI gate with AI grows every sprint.** Sprint 1: the required checks run on every pull request and block a failing one. Sprint 2: the instructions file exists and was reviewed; Copilot reviews are requested and answered. Sprint 3: the instructions have improved from what Copilot missed. Sprint 4: the gate ran for the whole sprint, and the report's AI Usage section describes it with links. A teammate approves every pull request ([AI on GitHub](https://github.com/kyoungshin/CPSC491/blob/main/docs/ai-on-github.md)).
4. **The report stands on its own as a technical paper, and converts to Word.** The Final Project Report (due Sun May 9) runs more than 100 pages in the template's format; the Preview Project Report is due Sun Apr 4. You write its text yourselves. Write it in `report/report.md` as the product grows, not at the end: every specification, design document and diagram is in the report, in full or summarized and named. The converter (`report/to-word.lua`) pulls every GitHub issue link out of the text into an appendix of issue references; to fill in its Title column, first export your issue titles with `gh issue list --state all --limit 1000 --json number,title > report/issues.json`. A reference only moves to the appendix if it's written as a link: `[task:#23](https://github.com/OWNER/REPO/issues/23)`.

It only counts once it's **merged into `main`**. Work left in a branch or an open pull request doesn't count yet.

| Groups | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 |
|---|---|---|---|---|
| G01–G05 | Feb 16 – Mar 1 | Mar 2 – 15 | Mar 16 – Apr 5 | Apr 6 – 19 |
| G11–G15 | Feb 17 – Mar 2 | Mar 3 – 16 | Mar 17 – Apr 6 | Apr 7 – 20 |
| G06–G10 | Feb 23 – Mar 8 | Mar 9 – 22 | Mar 23 – Apr 12 | Apr 13 – 26 |
| G16–G20 | Feb 24 – Mar 9 | Mar 10 – 23 | Mar 24 – Apr 13 | Apr 14 – 27 |

## Class at a glance

✅ done · ⚠️ partial · ❌ not there yet. **Pages so far** is a rough estimate (words outside the appendices ÷ 500) to set against the 100-page final; tables and figures add a little more.

| Group | Now | 1. PRs ↔ issues ↔ report | 2. Product works | 3. CI gate with AI | 4. Report and Word export | Demo-ready | Pages so far (target 100+) |
|---|---|---|---|---|---|---|---|
| [G01](#g01) <team name> | *(filled by the sweep)* | | | | | | |

**What changed since the last edition:** *(written by the sweep from the previous edition.)*

<a name="groups" id="groups"></a>

## Your group

Each card covers the four rules as they stand on `main`, and ends with a numbered to-do list in the order to do it.

<a name="g01" id="g01"></a>

### G01 · <team name>: <project title>

*<one-line project summary>* · Sprint <N> review <date> · repository: <group repository URL>

| Rule | Status | What I found |
|---|---|---|
| 1. PRs ↔ issues ↔ report | | |
| 2. Product works | | |
| 3. CI gate with AI | | |
| 4. Report and Word export | | |
| Demo-ready | | |

**To do in Sprint <N>:** *(numbered list, filled by the sweep)*

[↑ Back to all groups](#groups)

## About this page

The earlier editions, including earlier sprints' cards, are in this file's git history. The harness in your Actions tab still checks the repository rules on every pull request.
