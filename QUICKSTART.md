# Quick start — from your CPSC 490 repository to a running CPSC 491 repository

**Read this page first.** It is the whole setup, in order, as commands and
clicks. Everything else in this repository is reference material you read
when you need it (map at the bottom).

Your team creates a **new** repository for CPSC 491. Your CPSC 490 repository
is not reused: it stays as it is, and its files are **copied in without their
history** (step 4). Do steps 1–6 together as a team in one sitting. One person
drives; everyone watches, because everyone has to work in this repo.

**Due with Assignment #2 (Sun Feb 14):** steps 0–8 done, and one Canvas
submission per team (step 9).

---

## 0. Everyone, today: activate Copilot Student (5 min, then a wait)

The free student plan is what the course's AI requirement is measured
against, and GitHub's approval can take several days. Each member opens
`github.com/settings/education/benefits` and follows
[`docs/ai-on-github.md`](docs/ai-on-github.md), "Step 0". Do it now and go on
with the rest while you wait.

## 1. Leader: create the repository (5 min)

1. GitHub → **New repository**
2. Name: `CPSC491-G<number>-<groupname>` — e.g. `CPSC491-G03-Example`. Keep
   your CPSC 490 group number.
3. **Visibility — read this before you pick:**
   - **Public** — branch protection works on the free plan, so "green CI + one
     approval before merge" is actually *enforced*, and GitHub Actions minutes
     are free. Recommended unless your sponsor has told you the work is
     confidential.
   - **Private** — GitHub does **not** allow branch protection on private
     repositories on the free plan, so the merge rule becomes honour-based
     unless someone on the team has **GitHub Pro free through
     [GitHub Education](https://education.github.com)**. If your sponsor
     requires private, do that.
4. Check **Add a README file**, and create it. Clone it to your machine.

## 2. Leader: add your team and the instructor (2 min)

**Settings → Collaborators → Add people** — add every teammate's GitHub
username, then add **`kyoungshin`** (required, so your work can be graded).

## 3. Leader: copy the scaffolding from the course repository (5 min)

**Copy it with the command below, not by dragging files.** `.github/` is a
*hidden* folder: unzip-and-drag silently leaves it behind, and without it you
get no CI, no harness, and no issue templates — with nothing to tell you they
are missing.

From inside your new, empty repository:

```bash
git clone --depth 1 https://github.com/kyoungshin/CPSC491.git ../cpsc491-scaffold
(cd ../cpsc491-scaffold && git archive HEAD) | tar -x -C .
rm -rf ../cpsc491-scaffold

# VERIFY before you go on — all five must print
ls -d .github .gitignore docs scripts report
```

If `ls` cannot find `.github`, your copy is incomplete — re-run the three
lines above.

What you just copied:

| File or folder | What it is |
|---|---|
| `README_TEMPLATE.md` | your team's front page — copy it over `README.md` and fill in the 〈brackets〉 |
| `report/` | the project report skeleton (`report.md`, matches the Word template) and its Word converter |
| `app/` | where your product's code goes; it holds a tiny example until step 4 |
| `proposal/` | where your CPSC 490 proposal goes (step 4) |
| `.github/` | issue + PR templates, the CI workflow, the harness script, and the instructions file for Copilot — **hidden** |
| `AGENTS.md`, `CLAUDE.md` | the rules agents read; both point at `.github/copilot-instructions.md` |
| `docs/` | reference docs, [the guide to AI on GitHub](docs/ai-on-github.md), the sprint-review template |
| `scripts/` | the setup script and the sprint story-point report |

```bash
cp README_TEMPLATE.md README.md
git add . && git commit -m "chore: course scaffolding" && git push
```

## 4. Leader: copy your CPSC 490 work in — the files, no history (10 min)

From inside your new repository (replace the URL with your CPSC 490
repository's):

```bash
git clone --depth 1 https://github.com/OWNER/CPSC490-Gnn-name.git ../cpsc490-old

# the product: your prototype becomes app/
rm -rf app && mkdir app && cp -r ../cpsc490-old/prototype/. app/

# the proposal, as a frozen reference copy
cp -r ../cpsc490-old/proposal/. proposal/

# your own specifications and designs (-n: the course's example-* files and
# DIAGRAMS.md in this repository are kept, yours are added)
cp -rn ../cpsc490-old/docs/specs/. docs/specs/
cp -rn ../cpsc490-old/docs/design/. docs/design/

# your team charter and risk register
cp ../cpsc490-old/docs/development-plan.md docs/development-plan.md

git -C ../cpsc490-old rev-parse HEAD   # the commit you copied: note it for docs/handover-from-490.md
rm -rf ../cpsc490-old
git add app proposal docs && git commit -m "chore: bring in our CPSC 490 work (files only)" && git push
```

Also copy the **final proposal PDF or Word file you submitted** into
`proposal/` if it is not there: you submit it again with Assignment #2.

What stays behind, on purpose: the commit history, the issues, the board and
the sprint reviews of CPSC 490. They remain readable in your CPSC 490
repository: link it from your `README.md`, and do not delete or rename it.
**Write down where the copy came from** in
[`docs/handover-from-490.md`](docs/handover-from-490.md) (the old
repository's address and the commit you copied; after step 6, which new issue
continues each old one): it is the one link between this repository and the
semester before.

**Then fix what moved.** Run the harness and work through what it lists:

```bash
python .github/scripts/check_repo.py
```

- Links that still say `prototype/` now point to `app/`.
- Your specification and design documents name issues from the old
  repository (`> Epic: #1 · Stories: #2, #3`). After step 6 gives you the new
  issue numbers, update those lines.
- If your code is not Node or Python, or does not live at the top of `app/`,
  step 7 is where you tell CI how to build and test it.

## 5. Leader: labels, milestones, branch protection, board (1 command)

```bash
gh auth login                       # once, if you have not
gh auth refresh -s project,repo     # lets it create the board
bash scripts/bootstrap.sh
```

That creates the 15 labels, the four sprint milestones with your group's
dates, branch protection on `main` (one approval and the three required
checks), and the project board with its Status columns. It is safe to re-run
— it skips whatever already exists — and it prints what is left for you.

**One thing you must add by hand** (GitHub's API cannot create board views):
three view tabs on the board — a **Sprint Board**, a **Current Sprint** board
filtered to `milestone:"Sprint 1"`, and a **Sprint Plan** table grouped by
`Milestone`. The recipe is in the
[setup guide](https://github.com/kyoungshin/CPSC491#readme) §4.

<details>
<summary>Or do it by hand (click-by-click, ~20 minutes)</summary>

**Branch protection** — **Settings → Rules → Rulesets → New branch ruleset**:
- **Enforcement status:** Active
- **Target branches → Add target → Include by pattern** → type `main`. **Do
  not pick *All branches*:** it blocks every push to every branch, your work
  branches included, and nobody can work
- Require a pull request before merging, required approvals: **1**
- Dismiss stale pull request approvals when new commits are pushed
- Require status checks to pass: `Repository harness`, `Build, test and lint`,
  `PR links an issue and discloses AI use`
- Require branches to be up to date before merging
- Block force pushes
- **Bypass list:** leave it empty, so the leader's pull requests pass the
  same gate as everyone else's

**Labels** — Issues → Labels → New label. Add these 15:

```
epic  user-story  feature  enhancement  bug  task  sub-task
priority: high   priority: medium   priority: low
sp: 1   sp: 2   sp: 3   sp: 5   sp: 8
```

**Milestones** — Issues → Milestones → New milestone: `Sprint 1` … `Sprint 4`
with your group's dates from the setup guide §6.

**Board** — Projects → New project → **Board**:
- Status column values: `Backlog`, `Sprint To-Do`, `In Progress`, `In Review`, `Done`
- no custom fields — the sprint is the issue's milestone and the size is its
  `sp:` label, so the board never holds a second copy of either
- paste the board URL into your README

</details>

## 6. Everyone: file your goals and objectives, plan Sprint 1 (30 min)

From your proposal's *Goals and Objectives*, as approved at the end of
CPSC 490:

- one **epic** issue per goal (label `epic`)
- one **user-story** issue per objective (label `user-story`), titled in the
  proposal's own words, each with **assignee, milestone, `priority:`, a `sp:`
  story-point label, and acceptance criteria** when it enters a sprint
- list the story numbers in the epic body as `- [ ] #12` so progress shows
- write the goals and objectives into `report/report.md` section 1.3 and cite
  every epic and story there

An objective your prototype already met in CPSC 490 is still filed: close it
with a comment that points at the code in `app/`. Then pull the first stories
into `Sprint 1`, and update the issue numbers at the top of your
specification and design documents (step 4).

Revisit [`docs/development-plan.md`](docs/development-plan.md) together: the
charter's numbers, the QA owner per sprint, and a new line for **who owns the
CI gate** each sprint.

## 7. Everyone: build your CI gate with AI (start now, grows every sprint)

Read [`docs/ai-on-github.md`](docs/ai-on-github.md) once, as a team. Then:

1. **Layer 1, the checks that decide (Sprint 1).** Open
   `.github/workflows/ci.yml`, job **Build, test and lint**. It already runs a
   Node or Python project in `app/`. Make it real for your stack: your build,
   your tests, your linter or formatter, with no warning left: from
   Mar 10 a missing test or lint step fails the check. Keep the job's
   name: it is a required check.
2. **Layer 2, your rules (by Sprint 2).** Fill in
   [`.github/copilot-instructions.md`](.github/copilot-instructions.md) as a
   team, in a pull request a teammate reviews.
3. **Layer 3, Copilot code review (from your first real pull request).** Set
   the review effort to **Lite**, request a review when a pull request is
   ready, and answer every comment.
4. **Layers 4 and 5 are optional:** the cloud agent, "Fix with Copilot",
   agentic workflows. Go as far as your team wants.

## 8. Everyone: make your first real pull request (15 min)

```bash
git switch main && git pull
git switch -c <issue-number>-<short-slug>
# ...do the work...
python .github/scripts/check_repo.py        # the harness — must be green
git push -u origin HEAD
```

Open the PR against `main`, fill in the template (link the story, say what
you verified, disclose AI use), request a Copilot review, and have **a
teammate who is not the author** approve it. Green CI + one approval → squash
merge.

That is the loop you will repeat all semester.

## 9. Leader: submit Assignment #2 on Canvas (one submission per team)

- the Assignment #2 form with your repository URL and **every member of your
  group**, and
- your team's **final CPSC 490 project proposal** (PDF), in the same
  submission.

---

## What to read, and when

**Required reading, whole team, before Sprint 1:** this page,
[`docs/ai-on-github.md`](docs/ai-on-github.md), and
[`docs/git-workflow.md`](docs/git-workflow.md). **Everything else below is
reference** — look it up when the right-hand column applies to what you are
doing today.

| When | Read |
|---|---|
| Before Sprint 1, everyone | [`docs/ai-on-github.md`](docs/ai-on-github.md) — what GitHub offers, what is free, the course rule, each layer with its clicks |
| Before your first PR | [`docs/git-workflow.md`](docs/git-workflow.md) — one branch, pull requests, the required checks |
| Before you first use an LLM on this project | [`docs/aidlc/hitl-gates.md`](docs/aidlc/hitl-gates.md) and [`docs/aidlc/prompt-library.md`](docs/aidlc/prompt-library.md) |
| When writing the report | the [setup guide](https://github.com/kyoungshin/CPSC491#readme) §3 and the skeleton in `report/report.md` |
| When you change the design | [`docs/design/DIAGRAMS.md`](docs/design/DIAGRAMS.md) — which diagram, which tool, where it lives |
| When something keeps going wrong | [`docs/aidlc/loop-engineering.md`](docs/aidlc/loop-engineering.md) — harness building and the stopping rules |
| At every sprint boundary | [`docs/sprint-reviews/sprint-1.md`](docs/sprint-reviews/sprint-1.md) — copy it for the new sprint |
| Before your first review of someone's PR | [`docs/checklists.md`](docs/checklists.md) — what you review against, and name |
| Every sprint | [`docs/development-plan.md`](docs/development-plan.md) — team charter with real triggers, QA owner, risk register |
| The full reference | the [setup guide](https://github.com/kyoungshin/CPSC491#readme) — the course repository's README (in your repository, your own README replaces it in step 3) |
| When you want the research behind a rule | [`docs/aidlc/evidence.md`](docs/aidlc/evidence.md) — sources and measured failure rates |
| At planning, to decide how much to commit | `python scripts/sprint_report.py` — points committed vs closed per sprint, and your real capacity |

Stuck on tooling for more than 20 minutes? Ask in the course channel or at
the project meeting. Do not lose sprint days to setup.
