# For instructors adopting this scaffold

This repository is the working scaffold for **CPSC 491 Senior Capstone
Project** (the implementation semester) at CSU Fullerton, Spring 2027. Student
teams copy it into a new repository, bring in the proposal and prototype
they wrote in CPSC 490, and build the project like a real software team:
issues and a board, four sprints, one protected branch, GitHub Actions as an
automated harness, a **CI gate with AI** (required checks, a Copilot code
review, a teammate's approval), and an explicitly **human-in-the-loop** AI
policy. It continues the CPSC 490 scaffold
(<https://github.com/kyoungshin/CPSC490>).

**Author and copyright:** Kyoung Shin, Department of Computer Science,
California State University, Fullerton — <kshin@fullerton.edu>. This
curriculum, the AIDLC lecture series, and the harness are his original course
work.

**Terms: all rights reserved — please ask first.** The repository is public
so that enrolled students can copy it and so colleagues can evaluate the
approach, but publication grants no licence (see [`LICENSE`](LICENSE)).
If you would like to use or adapt any of it for your own course, write to
<kshin@fullerton.edu>. Requests from fellow instructors are welcome and
normally granted — the point is simply that the author knows who is using
the material and that authorship stays clear. Once granted, please cite:

> Shin, K. (2027). *CPSC 491 AIDLC course scaffold: a CI gate with AI
> and human-in-the-loop development for undergraduate capstone projects.*
> Department of Computer Science, California State University, Fullerton.
> Used with permission. https://github.com/kyoungshin/CPSC491

---

## What is here

| Piece | What it does |
|---|---|
| `course/` (in the instructor's private template repository, not in this public copy) | **the instructor package**: sprint cadence and agendas, the five sprint rubrics, every assignment, the presentation and final report, the handouts, and the grading tools (excluded from the student copy) |
| [`QUICKSTART.md`](QUICKSTART.md) | the student entry point: the new repository, the scaffold copy, the CPSC 490 files copied in without history, and the setup, as numbered steps |
| [`README.md`](README.md) | the full reference guide (repo layout, report rules, board conventions, sprint cadence, the gate, grading lenses) |
| [`docs/ai-on-github.md`](docs/ai-on-github.md) | what GitHub's AI features offer, what the free student plan covers, the course rule, and the gate layer by layer with the clicks |
| [`docs/lectures/`](https://github.com/kyoungshin/CPSC491/tree/main/docs/lectures) | the two lecture decks on the CI gate with AI and their [browser page](https://kyoungshin.github.io/CPSC491/lectures/CI-Gate-with-AI.html), each a two-hour night: the gate first, then engineering judgment (whether work that passed the gate is right) with an in-class lab (`labs/`: six deliberately flawed AI outputs to diagnose and prove, then a mutation-by-hand, delegation, cost-prediction and clean-clone exercise on the team's own repository; neither is graded); and an index of every lecture of both courses |
| [`scripts/bootstrap.sh`](scripts/bootstrap.sh) | one command creates the labels, the four sprint milestones, branch protection on `main`, and a project board with its Status columns |
| [`.github/scripts/check_repo.py`](.github/scripts/check_repo.py) | the harness: standard library only, same command locally and in CI |
| [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | runs the harness, the team's build, tests and lint, and a PR-discipline check |
| [`docs/aidlc/`](docs/aidlc/) | the AI-use curriculum of CPSC 490: the seven gates, a prompt library, harness/loop engineering, a harness log, four lecture decks, and a sourced evidence appendix |
| [AIDLC Field Guide](https://kyoungshin.github.io/CPSC491/aidlc/AIDLC-Field-Guide.html) | the four-week course companion, served via GitHub Pages (`docs/.nojekyll` keeps Jekyll from mangling the `{{…}}` prompt placeholders) |
| [`docs/design/DIAGRAMS.md`](docs/design/DIAGRAMS.md) | which diagram answers which question, tools, and file conventions |
| [`report/report.md`](report/report.md) | the project report skeleton matching our Word template, with the converter (`to-word.lua`, `reference.docx`) |
| `docs/specs/`, `docs/design/`, `app/` | worked examples, not stubs — a real specification, a design doc with Mermaid diagrams, and a runnable example with tests |

## The three required checks

`main` is the only long-lived branch. A pull request into it may merge when
these have passed and one teammate who is not the author has approved:

| Check | What it is |
|---|---|
| `Repository harness` | `check_repo.py`: the report keeps the template's sections, documents name their issues, cited issues exist, links resolve, no committed credentials, design documents contain a diagram, and the board and the documents stay in step |
| `Build, test and lint` | the team's own build, tests and linter: each team fills this job in for its stack in Sprint 1 |
| `PR links an issue and discloses AI use` | the pull request body links its story, keeps the AI use section, and says what was verified |

The harness exists because LLM output fails in recognizable ways; each of
its gates targets one, and `docs/aidlc/hitl-gates.md` explains them to
students. The gates that compare the board with the documents are advisory
on a pull request and blocking with `--strict`, so a mid-sprint issue nobody
has linked yet cannot redden an unrelated pull request. The exact list of
gates is in the docstrings of `check_repo.py`.

On top of the checks sits the AI layer, which advises and never decides: a
Copilot code review steered by the team's instructions file, and optionally
an agent that repairs. A person approves. See
[`docs/ai-on-github.md`](docs/ai-on-github.md).

## What to change for your course

Search-and-replace, roughly in order of importance:

1. **Instructor username** — `kyoungshin` appears in `QUICKSTART.md` (add as
   collaborator) and in the board URL. Replace with yours.
2. **Course number and title** — `CPSC 491` throughout; `CPSC 490` is
   referenced as "last semester, the proposal course".
3. **Sprint dates** — four sprints (2 weeks each; Sprint 3 is 3 weeks,
   across the spring recess), rendered each term from the private
   template's `term/term.json`. They appear in `scripts/bootstrap.sh`
   (milestone due dates), `README.md`, `QUICKSTART.md` and
   `docs/sprint-schedule.md`.
4. **Report sections** — the required headings in
   `.github/scripts/check_repo.py` encode our report template. Swap in your
   own and the structure gate enforces it. `report/report.md` quotes our
   template's guidance text under each heading — replace with yours.
5. **The AI rule** — ours: required checks and an instructions file for
   every team; a Copilot code review as far as the free student plan covers
   it; everything beyond optional; a team may spend its own money and no
   grade depends on it; a teammate approves every pull request; the students
   write the report's text themselves. GitHub's plans change often: re-read
   its pages before each term.
6. **Grading lenses** — `README.md` uses five per-sprint lenses
   (accountability, traceability, transparency, separation of duties,
   relevance). Adjust the wording to your rubric; the harness and the pull
   request threads already produce the evidence each one reads.
7. **Repo naming convention** — `CPSC491-G<number>-<groupname>`.

Nothing in the harness is course-specific beyond those constants; it is
plain Python with no dependencies, so it runs on any runner.

## Notes from building it

- **A gate that silently passes is worse than no gate.** Our CI reported
  "tests passed" for a while without running them, because the step gated on
  a shell glob. It now reads pytest's exit code. Check your gates actually
  fire before you trust them.
- **Re-running setup must be safe.** An early version of `bootstrap.sh`
  replaced the board's Status options on every run, which rotates their IDs
  and silently clears every card's status. It now compares first.
- **The harness log is the best learning artifact.** Every rule cites the
  failure that produced it (`docs/aidlc/harness-log.md`). Students bring it
  to the sprint review; it shows *learning*, not just output. The team's
  Copilot instructions file plays the same role for the AI review: each
  change to it names what the review missed.
- **Scope the content gates to student deliverables.** Ours initially
  flagged the course documents that *explain* issue numbers.
- **An AI review is advice, not an approval.** Keep "Allow Copilot to
  approve pull requests" off, and keep the required checks free of AI so the
  gate costs nothing and gives the same answer twice.

## Evaluation and program assessment

**Curriculum evaluation (December 31, 2026).** A written evaluation of the
two-course sequence, CPSC 490 and CPSC 491:
<https://kyoungshin.github.io/CPSC491/evaluation/CPSC490-491-evaluation.html>
(the same report is in the CPSC 490 repository:
<https://kyoungshin.github.io/CPSC490/evaluation/CPSC490-491-evaluation.html>).
It reviews the public course materials and the university's public pages. Its
last section says what it did not inspect (confidential assessment results,
private grading records, team repositories, live CI runs) and that its
ratings are qualitative judgments of the design.

**Program assessment (ABET).** Student learning in the capstone sequence is
measured each term under the department's program assessment, which the
program reports for ABET accreditation. Each course is assigned Performance
Indicators. For each indicator the instructor rates every student's work as
*Unsatisfactory*, *Developing* or *Satisfactory* against the department's
rubric for that indicator, separately from the course grade. The results go
to the department and are not published here; this section says only what is
measured.

The Bachelor of Science program in Computer Science is accredited by the
Computing Accreditation Commission of [ABET](https://www.abet.org/). The
program's six Student Outcomes are on the department's page,
[ABET Accreditation and Student Outcomes](https://www.fullerton.edu/ecs/cs/about/index.html);
the Performance Indicators and their rubrics are on the department's
assessment site, <https://assessment.ecs.fullerton.edu/>. Those pages are the
source: where this table and they differ, they are right.

| Course | Indicator | What is measured | Measured on |
|---|---|---|---|
| CPSC 490 | PROC | Demonstrate knowledge of a formalized software engineering process (e.g. Agile, spiral, waterfall) | the four sprints on the team repository, for each student |
| CPSC 490 | RESPEC | Translate an informal description of a problem into a precise requirements statement and develop specifications for a software system based on requirements | the Final Project Proposal: problem statements, goals and objectives, requirements and specifications |
| CPSC 490 | SURV | Survey an area of interest, identify the key issues and problems of the selected area through review of academic literature, and provide potential solutions to the issues and problems | the Final Project Proposal: introduction, related work, problem statements, references |
| CPSC 490 | WRITE | Write a clear document which meets the needs of the intended reader(s) | the Final Project Proposal |
| CPSC 491 | COOP | Working as a member of a team | set with the term's assessment schedule |
| CPSC 491 | SPEAK | Speaking: presenting the work to an audience | set with the term's assessment schedule |
| CPSC 491 | WRITE | Write a clear document which meets the needs of the intended reader(s) | set with the term's assessment schedule |

The CPSC 490 rows are the Fall 2026 indicators. The CPSC 491 rows are the
indicators collected in Spring 2026; the Spring 2027 indicators are confirmed
when the department posts the term's schedule. COOP and SPEAK are described
here in plain words; their statements are on the assessment site.

This is a measure of student learning on these indicators. It does not
measure productivity or software quality, and it does not compare this
curriculum with another way of teaching the course.

**Outside judging of the projects (CPSC 491).** Two competitions judge the
finished projects outside the course:

- the college's
  [ECS Student Project Innovation Expo](https://www.fullerton.edu/ECS/innovation-expo.html),
  an undergraduate student competition within the College of Engineering and
  Computer Science, held each spring (the 2026 Expo was on May 1);
- the Department of Computer Science's
  [CS Competition](https://sites.google.com/fullerton.edu/cs-showcase-and-alumni/home)
  (the department's CS Showcase site; it is internal and needs a CSUF
  sign-in).

A team that wins an ECS Competition award (an award, not participation) or a
top-3 award in the CS Competition earns the syllabus's 5% extra credit. An
award is a judgment of the product by people who did not teach the course.

## Known gaps, honestly

- The example in `app/` is Python; a Node example would serve teams that pick
  JavaScript (CI already auto-detects and runs either).
- The sample issues are all assigned to one account, so the example does not
  model work distribution across a team.
- This repository's own history does not model the pull-request flow, because
  a single maintainer cannot approve their own PR.
- What the free student plan covers (the size of its allowance, whether a
  teammate can assign an issue to Copilot in another student's repository)
  was read from GitHub's pages, not yet measured in a student account.
- The instructor's grading tools were written for CPSC 490 and are being
  adapted.
