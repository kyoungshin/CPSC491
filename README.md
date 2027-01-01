# CPSC 491 — Group Repository Setup Guide

**Spring 2027 · Prof. Kyoung Shin · Department of Computer Science, CSUF**

Author: **Kyoung Shin** · <kshin@fullerton.edu> · © 2026 — original course
work, **all rights reserved** ([`LICENSE`](LICENSE)). Enrolled CPSC 490/491
students may copy and build on this for their coursework; any other use,
including adoption for another course, needs written permission — just ask.
Instructors: see [`FOR_INSTRUCTORS.md`](https://github.com/kyoungshin/CPSC491/blob/main/FOR_INSTRUCTORS.md).

| What | Where |
|---|---|
| **Start here** | [`QUICKSTART.md`](QUICKSTART.md) |
| AI on GitHub, what is available to your team | [`docs/ai-on-github.md`](docs/ai-on-github.md) |
| Sprint schedule | [`docs/sprint-schedule.md`](https://github.com/kyoungshin/CPSC491/blob/main/docs/sprint-schedule.md) |
| AIDLC Field Guide | [read in your browser](https://kyoungshin.github.io/CPSC491/aidlc/AIDLC-Field-Guide.html) |
| CI Gate lecture | [read in your browser](https://kyoungshin.github.io/CPSC491/lectures/CI-Gate-with-AI.html) |
| All lectures | [`docs/lectures/`](https://github.com/kyoungshin/CPSC491/tree/main/docs/lectures) |
| Curriculum evaluation of CPSC 490 and 491 (Jan 2027) | [evaluation report](https://kyoungshin.github.io/CPSC491/evaluation/CPSC490-491-evaluation.html) |

> **This repository is itself the example.** It is laid out the way your
> group repository should be — the folders, the issue templates, the CI
> workflow, the instructions file for Copilot, a runnable example in `app/`,
> the report skeleton with its Word converter, and the worked
> [specification](docs/specs/example-spec.md) and
> [design document](docs/design/example-design.md) — so build yours the same
> way.
>
> **CPSC 491 is the implementation semester.** Your team builds the project
> its CPSC 490 proposal described, in a **new** repository, over four sprints,
> behind a **CI gate with AI** that your team builds itself: GitHub Actions
> decide whether a pull request may merge, GitHub Copilot reviews it, and an
> agent may help repair it.
>
> **The syllabus governs grades and deadlines.** Repository work is assessed
> under the syllabus's **20% Individual Activities — 25 points per sprint,
> per member**, and what earns it is **progress on the project**, evidenced
> in the repo. This guide adds no requirements of its own.

---

## 1. Create the repository

All of this is [`QUICKSTART.md`](QUICKSTART.md) steps 1–6. In short: the
leader creates one **new** repo named `CPSC491-G<number>-<groupname>`, adds
every teammate **and `kyoungshin`** as collaborators, copies this
repository's scaffolding in, copies the team's CPSC 490 work in **as files,
without history**, then runs `scripts/bootstrap.sh` for labels, milestones,
branch protection and the board. The repository URL goes into Assignment #2.

**Your CPSC 490 repository is not reused.** It stays as the record of last
semester: do not delete it, rename it or keep working in it. Link it from
your new `README.md`.

**Every member commits in every sprint.** The contributor graph is part of how
individual participation is seen.

---

## 2. Repository layout

```
CPSC491-G03-Example/
├── README.md               ← team + project one-pager (below)
├── report/
│   ├── report.md           ← THE project report, template §3 (single source of truth)
│   ├── reference.docx      ← the course Word template the converter fills
│   └── to-word.lua         ← the converter
├── app/                    ← the product's code (it was prototype/ in CPSC 490)
│   └── README.md           ← how to build, run, test and lint it
├── proposal/               ← your CPSC 490 proposal, a frozen reference copy
├── AGENTS.md               ← rules for coding agents (§7)
├── CLAUDE.md               ← the same rules, for Claude Code
├── docs/
│   ├── ai-on-github.md     ← what GitHub's AI offers, what is free, the course rule (§7)
│   ├── specs/              ← specification documents (one .md per epic)
│   ├── design/             ← design documents + diagrams (DIAGRAMS.md)
│   ├── sprint-reviews/     ← one file per sprint boundary (§6 ritual)
│   ├── git-workflow.md     ← one branch, pull requests, the required checks (§7)
│   ├── development-plan.md ← team charter (quantified triggers) + risk register
│   ├── checklists.md       ← what reviewers review against (§8)
│   └── aidlc/              ← the seven gates, prompt library, harness log
└── .github/
    ├── workflows/ci.yml            ← the required checks (§7, layer 1)
    ├── copilot-instructions.md     ← your team's rules for Copilot (§7, layer 2)
    ├── instructions/               ← rules for some paths only
    ├── scripts/check_repo.py       ← the repository harness
    ├── ISSUE_TEMPLATE/             ← epic, user story, task, bug (§5)
    └── PULL_REQUEST_TEMPLATE.md
```

**README.md** must contain: project title · sponsor code (e.g. ABC-1) if
sponsored · member table (name, GitHub username, role) · leader/contact ·
link to `report/report.md` · **link to your Project board** · how to run the
product · your CI gate in one table. **Start from
[`README_TEMPLATE.md`](README_TEMPLATE.md)** — copy it to your repo as
`README.md` and fill in the 〈brackets〉.

### Getting the latest course files

This repository keeps improving: the guide to AI on GitHub (GitHub changes
those features often), the Word export, the harness. To bring the latest into
your repository, run this from inside it, on an up-to-date `main`:

```bash
git switch main && git pull
bash scripts/update-course-files.sh
```

(The script came with the scaffold copy. If your repository does not have it,
download it from
<https://raw.githubusercontent.com/kyoungshin/CPSC491/main/scripts/update-course-files.sh>
to a folder outside your repository, **read it**, then run it from inside
your repository. Never pipe a download straight into `bash`: you would be
running code that nobody on your team has read.)

It updates every course file you have **not** edited and adds new ones. It
never touches a file you edited (it lists those so you can compare), and it
never touches your `README.md`: this guide arrives as `COURSE_README.md`.
The result is committed on a new branch, `course-update-YYYY-MM-DD`. Push it
and open a pull request into `main` that closes an issue, like any other
change.

---

## 3. The project report (`report/report.md`)

`report/report.md` **is the project report, not a README.** Write continuous
academic prose — no task lists, no emoji, no repo jargon — with the sections
of the course Word template. **Each section in the skeleton opens with the
template's own guidance text** in a quote block; delete those blocks as you
write.

| § | Section | |
|---|---|---|
| 0 | Abstract | required, one page at most |
| 1 | Introduction | required |
| 1.1 | Related Work | optional |
| 1.2 | Problem Definition | required |
| 1.3 | **Goals and Objectives** | required ← your epics and stories are cited here (§4) |
| 1.4 | Major Outcomes | required |
| 2 … | the main body: several sections, titled by you | the skeleton suggests Software Development Process, Requirements, Design and Architecture, Development Environment, Implementation, Testing, Project Results |
| … | Summary and Conclusion | required |
| … | **AI Usage** | required ← your CI gate with AI is described here |
| … | References | required |
| | Appendices | Appendix I: Installation Guide · Appendix II: Operational Manual |

CI gate G1 checks that the required sections are there, by title.

**You write the report yourselves.** AI tools may help with code, tests,
diagrams, the presentation and repository work, and may give feedback on your
writing. They may **not write the report's text**, even when you disclose it
(syllabus, "Use of AI tools"; §9).

**Getting it into Word for Canvas: one command.** Install pandoc once
(`winget install pandoc`; macOS `brew install pandoc`), then from the
repository root:

```
pandoc report/report.md -o report/report.docx --reference-doc=report/reference.docx --lua-filter=report/to-word.lua --resource-path=report
```

`report/reference.docx` is the course Word template and `report/to-word.lua`
lays your text into it: the template's **cover page** filled from the header
block of `report.md` (type the emails into Word afterwards), the **Abstract**
on its own page, headings numbered by Word's own list (the typed `1.`/`1.1`
are dropped), Times New Roman 11 pt with 1.5 line spacing and 1.0-inch
margins, every picture scaled down to fit the page (at most 6.5 in wide and
8.5 in tall), the **Appendices** on a new page, and every GitHub issue link
turned into a small in-text citation (`[story:#23]`, 7 pt) that jumps to its
row in the last appendix, **Issue References**. For that appendix's Title
column, export your issue titles first:
`gh issue list --state all --limit 1000 --json number,title > report/issues.json`.
Quote blocks — the template's guidance — are left out.

**The Word file is generated, never edited by hand, with one exception:
images** (size and position) may be adjusted in Word. Every other change goes
into `report.md`, and the Word file is generated again. Submit the `.docx` on
Canvas.

**Formatting of the submitted Word document** (graded explicitly): **Times
New Roman, 11-point · 1.5 line spacing · 1.0-inch margins** on all sides, the
template's **cover page used unchanged** (fill its fields, keep its layout),
and the template's section format, numbering and indentation. The converter
produces all of this. **The Final Project Report (due Sun May 9) is
more than 100 pages** under this formatting; the fixed font, spacing and
margins are what make that page count mean the same thing for every team.
The **Preview Project Report (due Sun Apr 4)** is the same document
part-way: it has no minimum, and it is graded on the same formatting.

**Issue references in `report.md`.** Cite an issue with a typed reference
linked to it — `[[epic:#12]](https://github.com/OWNER/REPO/issues/12)`
(double brackets, so GitHub shows `[epic:#12]`), and likewise `[story:#N]`,
`[feature:#N]`, `[enhancement:#N]`, `[bug:#N]`, `[task:#N]`, `[sub-task:#N]`
— at the end of the paragraph it belongs to. **Every epic and user story is
cited in §1.3** (gate G8). Other issues are cited where the main body
describes that work: a requirement, a design decision, a defect testing
found. A full issue URL in a sentence breaks the Word layout, which is why
the export keeps the short tag and moves the URL to the appendix.

Sections that need particular care:

- **1.3 Goals and Objectives** — state the goals and objectives **as your
  proposal wrote them**. Each *goal* is an **Epic** issue, each *objective*
  under it a **User Story** issue (§4). This is the list your project is
  judged against: at the end, *Project Results* and *Summary and Conclusion*
  say, objective by objective, whether it was met. If a goal or an objective
  changed since the proposal, say what changed and why, here.
- **The main body** — the detail of what you built and how: process,
  requirements, design and architecture with **diagrams**, environment and
  tools, implementation, testing, results. Every figure and table has a
  caption and is explained in the text. Keep the authoritative diagrams in
  `docs/design/` (editable source *and* exported image) and include the
  images here — tools and conventions in
  [`docs/design/DIAGRAMS.md`](docs/design/DIAGRAMS.md). **Every specification
  and design document** in `docs/` is named where the report describes it
  (gate G9).
- **AI Usage** — which tools, for which tasks, about what fraction of each
  artifact, and how you verified the output. Describe your **CI gate with
  AI** with links to pull requests that show it working (§7).
- **Appendix I and II** — the installation guide and the operational manual.
  A teammate who did not write the installation guide follows it on a clean
  machine and fixes what is missing.

Write the report **all semester, not at the end**: a section is a story or a
task on the board like any other work, and it lands by pull request.

---

## 4. Epics and user stories on the issue board

CPSC 491 uses **GitHub Issues + one GitHub Projects board** — everything
lives in the repository, so there is no second tool to keep in step.

**Epic = a Goal.** One issue per goal from your proposal's *Goals and
Objectives*. Label `epic`. An epic's body lists its user stories as a task
list (`- [ ] #12`) so progress is visible automatically.

**User story = an Objective.** One issue per objective, and **title it with
the objective itself, in the words your proposal uses** — an action word plus
what gets completed. Someone reading the report's §1.3 beside your board has
to see the same sentence in both places; that one-to-one match *is* the
traceability the rubric looks for, and it disappears the moment a title is a
paraphrase.

**You file them again in the new repository.** Issues do not come along when
files are copied, and that is intended: the new board starts from the
proposal as it was approved, not from last semester's leftovers. An objective
your prototype already met is still filed, and closed with a pointer to the
code.

The classic user-story sentence — *"As a 〈who〉, I want 〈what〉, so that
〈why〉."* — earns its keep on objectives that deliver a user-facing
capability, because naming the *who* and the *why* is what makes acceptance
criteria writeable. Put it in the issue **body** when it helps, and leave it
out when there is no user in the objective.

Every story must have, from the moment it enters a sprint:

| Field | How | Values |
|---|---|---|
| **Owner** | GitHub **Assignee** (exactly one) | a team member |
| **Sprint** | **Milestone** on the issue | `Sprint 1` … `Sprint 4` |
| **Priority** | label | `priority: high / medium / low` |
| **Story points** | `sp: N` label | 1, 2, 3, 5, 8 — and `sp: 8` means *too big, split it* |
| **Acceptance criteria** | issue body checklist | what "done" means, checkable — each one becomes a test |

**The full agile work-item taxonomy.** Epics and user stories are the two
types this course *requires*; the rest are the daily vocabulary of an
implementation semester (the labels are created by `bootstrap.sh`):

| Type label | What it is | Typical CPSC 491 use |
|---|---|---|
| `epic` | A **goal** — container of user stories | one per Goal in the proposal |
| `user-story` | An **objective** from the proposal | one per Objective |
| `feature` | A new capability that delivers (part of) a story | most of your board |
| `enhancement` | Improvement to something that already works | polish after sprint-review feedback |
| `bug` | Defect — built behavior ≠ spec | what testing and the CI gate find |
| `task` | Concrete unit of work under a story/feature | "set up the linter", "write report §4" |
| `sub-task` | Breakdown of a task — smallest tracked unit | child checklist items |

### The chain, and nothing off it

Every item hangs off the one above it:

```
epic  (a goal, from the proposal)
 └─ user story  (an objective, from the proposal)
     └─ feature / enhancement / bug
         └─ task
             └─ sub-task
```

That chain is the whole point: a reader opens the report's §1.3, picks a
goal, and walks down to the smallest piece of work done about it.

Link a child to its parent with GitHub's **sub-issues**: open the parent
issue, *Create sub-issue* → *Add existing issue*. The board then gives you a
**Parent issue** column and a **Sub-issues progress** bar for nothing. The
issue templates also ask for the parent's number under a `## Epic` or
`## Parent` heading, and either one satisfies the gate.

**Gate G10 lists every non-epic issue that has no parent**, because an
unparented item is work nobody traced back to an objective. On a pull request
it is a warning, so filing something mid-sprint and parenting it an hour
later costs nothing; with `--strict` (run it before each sprint review) it
fails.

### Where the story points go: on the objective, once

| Item | `sp:` label? | Why |
|---|---|---|
| `epic` (a goal) | no | spans sprints; its size is the sum of its objectives |
| `user-story` (an objective) | **yes** | this is the thing committed to a sprint |
| everything below an objective | no | already inside that objective's estimate |
| any issue with **no user story above it** — e.g. *Task: Write report §2*, *Task: Add the linter to CI* | **yes**, plus a `Sprint N` milestone | nothing else carries its estimate; report writing and gate building are real sprint work |

Point an objective *and* its tasks and you have counted the same work twice.
`scripts/sprint_report.py` catches that, reading both the `- [ ] #12`
checklists and GitHub's native sub-issues, counting the work once at the
objective and naming the labels to fix. In one line: **an issue under a user
story has no `sp:`; every issue not under one carries its own `sp:` and a
Sprint milestone.**

**Board:** one Project (*Projects → New project → Board*) with columns
**Backlog → Sprint To-Do → In Progress → In Review → Done**. Add every epic
and story to it. It needs **no custom fields**: the `Status` column field
GitHub gives you is the whole board configuration.
`bash scripts/bootstrap.sh` creates the board and its Status columns for you.

**Every fact about an issue lives in exactly one place:**

| Fact | Lives in | Not in |
|---|---|---|
| which sprint | the issue's **milestone** | ~~a board Sprint field~~ |
| how big | the issue's **`sp: N` label** | ~~a board Story Points field~~ |
| where in its life | the board's **Status** column | — |

### Running a sprint on the board

**The Status columns are not sprints.** Columns are *where a card is in its
life*; the **milestone** is *which sprint it belongs to*. A card moves across
the columns within one sprint.

**Set up three views once** (view tabs at the top of the board — the API
cannot create these, so do it by hand):

| View | Layout | How | What it is for |
|---|---|---|---|
| **Sprint Board** | Board | column field = `Status`; turn on `Milestone` and `Labels` so the sprint and the `sp:` points show on the cards | daily work |
| **Current Sprint** | Board | same, plus filter `milestone:"Sprint 1"` — move it on at each sprint boundary | the only view you need most days |
| **Sprint Plan** | Table | show `Milestone`, `Status`, `Labels`, `Assignees`; **group by `Milestone`** | planning and the sprint review |

**At sprint planning** — pull work from `Backlog` into `Sprint To-Do`, and
for each card set **assignee, milestone, priority and story points
*now***, not later. Sum the points you pulled: that is your plan.

**During the sprint** — one card per person in `In Progress` is the ideal;
move a card yourself when you branch, and to `In Review` when you open the
pull request. **Nothing reaches `Done` except by a merged PR** — dragging a
card to Done is not how work finishes.

**Seeing the story-point totals per sprint:**

```bash
python scripts/sprint_report.py            # or --markdown for the review
```

It prints, per sprint, the points the sprint **started** with, the points
that **closed** inside it, what carried over, what scope was **added after
the sprint began**, and the completion percentage — then reads your own
history back to you: *"completed 8, 11, 9 → commit about 9 next sprint."*
`.github/workflows/sprint-report.yml` runs it weekly on GitHub's own token.

**What "done" means in CPSC 491:** a story is Done when its change is
**merged through a reviewed pull request**, the required checks are green,
its acceptance criteria are checked off, **and it works in the running
product**. A story whose code is merged but that cannot be shown at the
sprint review is not done.

---

## 5. Traceability: issues ↔ code ↔ documents ↔ pull requests

The single habit that most affects your sprint grade:

1. **Every change lands by pull request**, and the PR body says
   `Closes #12` so the story closes automatically on merge.
2. **Every spec/design document names its issues.** Top of each file in
   `docs/`: `> Epic: #1 · Stories: #2, #3, #5`
3. **Every acceptance criterion has a test** that fails when the criterion is
   broken. The test is the proof; "I tried it" is not.
4. **Author ≠ reviewer.** A different team member approves each PR before
   merge. Rotate reviewers; don't let one person approve everything. A
   Copilot review does not count as the approval.

Issue templates live in `.github/ISSUE_TEMPLATE/` — `epic.md`,
`user-story.md`, `task.md`, `bug.md` — and `PULL_REQUEST_TEMPLATE.md` is
already wired for the fields above.

---

## 6. The four sprints

**Sprints are per group and staggered.** A sprint starts at your group's
sprint meeting and ends the day before your next one
([meeting schedule](https://github.com/kyoungshin/CPSC491/blob/main/docs/sprint-schedule.md)).
Sprints 1 and 2 are **14 days**, Sprint 3 is **21 days** (it runs through the
spring recess), and Sprint 4 is **14 days** and ends the day before your
presentation. Your repository's `Sprint 1`–`Sprint 4` milestones carry your
group's dates.

| Groups | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 | Presentation and demo |
|---|---|---|---|---|---|
| 01–05 (Tue) | Feb 16 – Mar 1 | Mar 2 – Mar 15 | Mar 16 – Apr 5 | Apr 6 – Apr 19 | Apr 20 |
| 06–10 (Tue) | Feb 23 – Mar 8 | Mar 9 – Mar 22 | Mar 23 – Apr 12 | Apr 13 – Apr 26 | Apr 27 |
| 11–15 (Wed) | Feb 17 – Mar 2 | Mar 3 – Mar 16 | Mar 17 – Apr 6 | Apr 7 – Apr 20 | Apr 21 |
| 16–20 (Wed) | Feb 24 – Mar 9 | Mar 10 – Mar 23 | Mar 24 – Apr 13 | Apr 14 – Apr 27 | Apr 28 |

**Assignment and report due dates are the class schedule, not the sprint
schedule** — they are the same for every group (Canvas, 11:59 PM Pacific):

| Due | Deliverable |
|---|---|
| Sun Feb 7 | Assignment #1 — Career Plan and Resume |
| Sun Feb 14 | Assignment #2 — New Team Repository and Project Plan |
| Sun Apr 4 | Preview Project Report (the end of the spring recess week) |
| Sun May 2 | Presentation Rating Form |
| Sun May 9 | Final Project Report and all required deliverables |

Each sprint carries **25 points** per member (the syllabus's 20% *Individual
Activities*, split evenly across the four), assessed on the repository at
that sprint's boundary. The sprint's score appears in Canvas after every
group's sprint has ended.

| Sprint | The product | The CI gate with AI | The report |
|---|---|---|---|
| **Sprint 1** | new repository running; goals and objectives filed; the first working increment on top of your prototype | **layer 1:** build, tests and linter run on every pull request and block a failing one | §1 written from the proposal; §2 Software Development Process started |
| **Sprint 2** | the core features | **layer 2:** the instructions file exists and was reviewed; **layer 3:** Copilot reviews are requested and answered | requirements and design sections |
| **Sprint 3** | the main features complete | the instructions improved from what Copilot missed; optional: one agent-made fix, reviewed by a teammate | **Preview Project Report due Sun Apr 4** (inside the sprint) |
| **Sprint 4** | stable, tested, installable from the guide; **presentation and demo** at the end | the gate ran for the whole sprint | AI Usage describes the gate with links; appendices written; Final due Sun May 9 |

**Every sprint ends with a demo** of the running product at your group's next
sprint meeting. Come with the repository open: the review is a look at your
board, your pull requests and the product, not a presentation.

**Four kinds of success.** By the end, your project is judged four ways, and
a project can pass one and miss another: **technical** (does it work: the
demo and the tests), **business** (does it solve the sponsor's problem: the
sponsor accepts it), **educational** (can each of you explain and defend
your part without an assistant: the presentation and the report) and
**engineering** (can another engineer run, maintain and extend it: the
clean-clone check **G** in [`docs/checklists.md`](docs/checklists.md), run
in Sprint 3). When you plan Sprint 4, ask which of the four you have
evidence for. This adds no graded item; it is a way to read the ones you
have.

Sprint ritual (30 minutes at each boundary, leader drives) — **write it down
in `docs/sprint-reviews/sprint-N.md`** (template in this repository), and
**revisit [`docs/development-plan.md`](docs/development-plan.md)**: the team
charter, the QA and CI-gate owner rotation, and the risk register all change
as the project does.

- **Close out:** move finished stories to Done (via merged PRs — not by
  dragging cards); carry over or re-scope what didn't finish, with a
  one-line note on why.
- **Plan:** pull next stories from Backlog into the new sprint's milestone;
  every pulled story gets owner, priority, and story points *at
  planning time*, not retroactively.
- Points planned vs. completed per sprint = your velocity; I look at the
  trend, not the absolute number.

### Sprint Review Q&A

Each sprint meeting includes an instructor-led Q&A session to assess
students’ understanding of their individual contributions, engineering
decisions, and verification of AI-assisted work. Students are expected to
independently explain and defend their work without relying on AI assistance
during the discussion.

The Q&A is part of the existing sprint review process and introduces no
additional grading points.

---

## 7. The CI gate with AI

Every team builds one. The full guide — what GitHub offers, what the free
student plan covers, what it costs beyond that, and the clicks for each layer
— is **[`docs/ai-on-github.md`](docs/ai-on-github.md)**. The two-week lecture
reads in your browser,
<https://kyoungshin.github.io/CPSC491/lectures/CI-Gate-with-AI.html>, and its
two decks are in [`docs/lectures/`](https://github.com/kyoungshin/CPSC491/tree/main/docs/lectures).
The second half of each night is about engineering judgment, with an
in-class lab ([`docs/lectures/labs/`](https://github.com/kyoungshin/CPSC491/tree/main/docs/lectures/labs)):
the gate is a process, and that half is about deciding whether the result is
right when the process says yes.
In short:

| Layer | What | Required? |
|---|---|---|
| 1 | **Checks that decide:** GitHub Actions run your build, tests and linter, the repository harness and the pull request check; branch protection makes them required, with one approval from a teammate | **yes**, every team |
| 2 | **Your rules for Copilot:** `.github/copilot-instructions.md` (and `AGENTS.md`), written and reviewed as a team | **yes**, every team |
| 3 | **Copilot code review** on your pull requests, answered comment by comment | **as far as the free student plan covers it** |
| 4 | An agent that repairs: the Copilot cloud agent, "Fix with Copilot" | optional |
| 5 | GitHub Agentic Workflows and anything further | optional |

**The course rule.** There is no limit on how far you go with AI in the
repository — code, tests, diagrams, reviews, pipelines, agents — and a team
that wants to pay for a larger plan or more usage may (your own money is
allowed, never required, and no grade depends on it). Two things stay with
people: **a teammate approves every pull request**, and **you write the
project report's text yourselves**.

**What ships in the scaffold.** `.github/workflows/ci.yml` has the three
required checks: `Repository harness`, `Build, test and lint`, and
`PR links an issue and discloses AI use`. The middle one is the starting
point for **your part**: it runs a Node or Python project in `app/` and warns
where a test or lint step is missing. Making it real for your stack is
Sprint 1 work. Change what a job runs, never its name (gate G11).

**The harness** is the course's own check — run it in one second before you
push:

```bash
python .github/scripts/check_repo.py            # as CI runs it
python .github/scripts/check_repo.py --strict   # before a sprint review, the Preview and the Final
```

It checks the report's structure (G1), that documents name their issues (G2)
and that those issues exist (G3), that links resolve (G4), that no secrets
are committed (G5), that designs have diagrams (G7), that goals, documents
and work items are traceable (G8–G10), and that the CI gate and the
instructions files are in place (G11).

**Working with an LLM: human-in-the-loop.** The assistant drafts, *you*
verify, and a *second human* approves. Nothing reaches `main` otherwise. The
AIDLC material from CPSC 490 still applies, and it is in this repository:

- [`docs/aidlc/hitl-gates.md`](docs/aidlc/hitl-gates.md) — the seven gates
  and the LLM failure each one catches.
- [`docs/aidlc/prompt-library.md`](docs/aidlc/prompt-library.md) — standard
  prompts for the jobs you actually do.
- [`docs/aidlc/loop-engineering.md`](docs/aidlc/loop-engineering.md) — the
  harness and the loop: test-first with a committed failing test, the
  two-correction stopping rule, how to stop a check from being gamed. Teams
  keep a [harness log](docs/aidlc/harness-log.md) where every rule names the
  failure that caused it — the same habit as improving your instructions
  file when Copilot misses something.
- The CPSC 490 AIDLC lectures are in
  [the CPSC 490 course repository](https://github.com/kyoungshin/CPSC490/tree/main/docs/aidlc/lectures),
  and the **AIDLC Field Guide** reads in your browser:
  <https://kyoungshin.github.io/CPSC491/aidlc/AIDLC-Field-Guide.html>.
  Every lecture of both courses is listed on one page:
  [`docs/lectures/`](https://github.com/kyoungshin/CPSC491/tree/main/docs/lectures).

**Git workflow:** one long-lived branch, `main`, protected. Work on a short
branch named `<issue-number>-short-slug`, open a pull request into `main`,
get green checks and one non-author approval, squash merge — all in
[`docs/git-workflow.md`](docs/git-workflow.md).

---

## 8. What I look at in your repository

> **Where this lands in your grade.** The syllabus allocates **20% to
> Individual Activities**, assessed **25 points per sprint across the four
> sprints, per member**. That is the only grade item this page feeds —
> nothing here adds an item, changes a weight, or creates a requirement the
> syllabus does not have. It tells you *what I read in the repository* at
> each checkpoint, so the evidence is visible to you before it is visible to
> me. The syllabus governs.
>
> Practically: each sprint is assessed at that sprint's **boundary** — not
> retroactively at the end of term. A sprint you let slide cannot be earned
> back by working twice as hard in the next one. **Sprint 1 has a fix
> window; from Sprint 2 on there is no regrade and no fix window.**

**What is actually measured each sprint: progress.** Did the **product**
move — something it can do now that it could not at the start of the sprint,
shown running — and did the **report** move with it? That is the substance.

The five lenses below are **how the repository evidences that progress** —
they are not a substitute for it. A spotless board with a product that did
not advance does not earn the sprint. Equally, real progress that leaves no
trail — no issues, one person's commits, nothing merged — cannot be assessed
as a team's work, or as yours, even when the product is good.

| Lens (5 points each) | What I look for in YOUR repo, for each member |
|---|---|
| **Accountability** | Every story has exactly one assignee; you own stories and have commits and merged PRs this sprint |
| **Traceability** | Story ↔ code ↔ document ↔ PR links resolve (§5); epics' task lists reflect reality |
| **Transparency** | Board matches the truth — statuses current, carry-overs annotated, no "Done" without a merged PR; AI use disclosed in each PR |
| **Separation of duties** | PRs reviewed by a non-author; review rotation; Copilot's comments answered by a person; no one approves their own or their own agent's work |
| **Relevance** | Sprint work maps to the project's Goals & Objectives — no orphan busywork, no goals with zero movement |

**The CI gate, sprint by sprint** (the same table as in
[`docs/ai-on-github.md`](docs/ai-on-github.md)):

| Sprint | The gate should show |
|---|---|
| 1 | Required checks run on every pull request and block a failing one |
| 2 | The instructions file exists and was reviewed; Copilot reviews are requested and answered |
| 3 | The team has improved its instructions from what Copilot missed; optional: one agent-made fix, reviewed by a teammate |
| 4 | The gate ran for the whole sprint; the report's AI Usage section describes it with links |

When your free Copilot allowance for the month is used up, say so in the
pull request: you have met the review requirement for that month, and the
teammate's review carries on as always.

What makes the work hard to see — and therefore hard to credit:
unassigned or field-less issues, one member with all the commits, a board
updated only the night before review, "Done" columns full of unmerged work,
Copilot comments left unanswered, and a check made optional so a red pull
request could merge.

**Working agreements your team sets for itself.** These are *not* course
rules and carry no separate grade; they are the defaults recommended in
[`docs/development-plan.md`](docs/development-plan.md) and
[`CONTRIBUTING.md`](CONTRIBUTING.md). Adopt, adjust, or replace them in your
charter:

- at least **2 merged contributions per member per sprint**;
- pull requests under about **10 files / 500 lines**, because a PR nobody can
  review is a PR nobody reviews (and a small one costs fewer AI credits);
- treat **unmerged work as unfinished** — if it is not merged by the sprint
  boundary it carries over, with a reason, in the sprint review.

**What I read at each sprint review**, beyond the board, the diffs and the
running product: your `docs/sprint-reviews/sprint-N.md` — velocity,
carry-overs *with reasons*, the **feedback-response table** (every item of
feedback and what you changed; "we decided not to, because…" is a legitimate
row), the **contribution snapshot**, and what changed in the CI gate.

**Reviewing counts as real work in this course** — it is part of the
*separation of duties* lens above. Review against
[`docs/checklists.md`](docs/checklists.md) and name the items you checked in
the PR. "LGTM" is a ceremony, not a review.

---

## 9. AI usage

AI tools (Copilot, Claude, ChatGPT, …) are **encouraged, without a limit**,
for code, tests, diagrams, reviews, pipelines, agents, the presentation and
Git workflow work (issues, pull request descriptions), and for feedback and
grammar checking on your writing.

They may **not write the text of your project report**, even when you
disclose it: every paragraph of the report must be your own words. Text
drafted by AI loses points on the Preview and the Final report, and
undisclosed AI use is academic dishonesty (see the syllabus).

Every use is disclosed twice: in each **pull request** (the template's "AI
use" section — name the tool), and in the report's **AI Usage** section:
which tools, for what tasks, about what fraction of each artifact, and how
you verified the output. AI-assisted work is your work; unverified AI output
submitted as fact is not.

**Never commit a token or an API key.** Use repository secrets (gate G5 scans
for key patterns, and GitHub's own secret scanning may block the push).

---

## 10. Sponsored projects and your industry mentor

A sponsored project continues with the **same sponsor and the same industry
mentor** as in CPSC 490.

**→ [Sponsored projects: titles, summaries, and mentors](https://github.com/kyoungshin/CPSC491/blob/main/docs/sponsored-projects.md)**

Send your mentor your **new repository's address** and the sprint schedule in
the first week (one voice per team, the instructor copied, questions
batched), invite them to your presentation and demo, and keep **no sponsor
data in the repository**.

---

*Questions or a blocker with GitHub setup? Post in the course channel or
bring it to the project meeting — do not lose sprint days to tooling.*
