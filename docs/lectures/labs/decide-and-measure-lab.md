# Lab 2 — Decide and measure

**Lecture:** The CI Gate with AI, Part 2 (second half of the night) ·
**Time:** 50 minutes in two sittings, in your team, **on your own
repository** · **Graded:** no. Bring the results to your first sprint
meeting; they are the start of your Sprint 1 evidence.

Lab 1 was about someone else's output. This lab is about your project.

| Sitting | Steps | Time |
|---|---|---|
| First | 1. Test one of your own tests · 2. Choose how much to delegate · 3. Predict the cost of one story | 30 minutes |
| Second, later in the lecture | 4. The stranger drill · 5. Book the real drill | 20 minutes |

## Step 1 — Test one of your own tests (10 minutes)

A test that cannot fail checks nothing. Find out whether one of yours can.

1. **Start from a clean working tree.** Run `git status`. If it lists any
   change, commit it first. The undo in step 5 discards every uncommitted
   change in the file, and that must not include work you meant to keep. To
   keep the experiment off a branch you share, work on a throwaway branch:
   `git switch -c lab2-mutation`.
2. Pick **one** test in your repository that you trust, and the function it
   checks.
3. Break the function on purpose, in one small way. Good choices:

   | Change | Example |
   |---|---|
   | a boundary | `>=` → `>`, `<` → `<=` |
   | a constant | `5` → `6`, `"admin"` → `"user"` |
   | a condition | `and` → `or`, remove a `not` |
   | a return value | `return total` → `return 0` |

4. Run the tests.
5. **Undo the change** (`git restore <file>`), and check `git status` is
   clean again. Because you started clean, the only thing the undo removes is
   the break you made. If you made a throwaway branch, switch back and delete
   it (`git switch -`, then `git branch -D lab2-mutation`).

| | |
|---|---|
| Function and test | |
| The change you made | |
| Result: did a test turn red? | yes = the test is doing its job · no = the defect **survived** |
| If it survived: the test you would add | |

If the defect survived, write the missing test now, watch it fail against the
broken code, then pass against the real code. That is a pull request for
Sprint 1.

## Step 2 — Choose how much to delegate (12 minutes)

Take the **five** items at the top of your Sprint 1 backlog. For each one,
decide how much of it you hand to an AI assistant, and what will tell you the
result is right. Use the five rungs from AIDLC Lecture 1.

| Rung | Who does what |
|---|---|
| L1 | you write; the assistant completes lines |
| L2 | you drive; the assistant drafts functions or files |
| L3 | the assistant carries out a multi-step task; you approve each result |
| L4, L5 | the assistant runs the loop; not for course work that is graded on your own understanding |

| Backlog item (issue number) | Rung | Why not one rung higher | The evidence that will tell you it is right | Who checks, and it is not the author |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |

The third column is the point of the exercise. "We have no test for this
yet", "it decides who can see private data", "the sponsor has not confirmed
the rule" are all good reasons to stay lower. If you cannot name the evidence
in the fourth column, the rung is too high.

## Step 3 — Predict the cost of one story (8 minutes)

Pick one story you will build with an assistant in Sprint 1. Before you
start, write down what you expect. You will fill the last column when the
pull request merges.

| Minutes of your team's time | Predicted | Actual |
|---|---|---|
| Writing the acceptance criteria and the prompt | | |
| Generating (the assistant works, you wait or steer) | | |
| Verifying (reading, running, checking claims, review) | | |
| Correcting and reworking | | |
| **Total** | | |
| The same story by hand, your honest estimate | | — |
| Correction rounds before CI was green | | |
| AI credits or dollars spent | | |

Commit this table to your repository today (a file under `docs/`, or a
comment on the story's issue), **before** the work starts. A prediction
written after the result is not a prediction. At the Sprint 1 review, say in
one sentence what surprised you.

**An estimate is not a measurement.** The "by hand" row is a guess: nobody
builds the story a second time without the assistant to find out. Use the
table to see where your time went and how far your prediction was off. Do
not report the gap between the "by hand" row and the actual total as a
measured productivity gain, at a sprint review, in the project report or to a
sponsor. If you mention it, call it an estimate.

## Step 4 — The stranger drill (15 minutes)

Your product runs on the laptop of the person who set it up. Find out
tonight whether it runs from your README.

**Roles.**

| Role | Who | What they do |
|---|---|---|
| Driver | the teammate who knows the set-up **least** | follows the README, and nothing else |
| Observer | a visitor from a neighbouring team | writes the log below; does not help |
| Everyone else on the team | | stays silent, which is the hard part |

If your team works under a confidentiality agreement with a sponsor, the
observer is a teammate instead. The observer watches the steps, not the
code.

**The drill.**

1. The driver clones the repository into a **new, empty folder** (not the
   folder they work in), and opens the README.
2. The driver follows the README from its first line. Every command comes
   from the README. No saved environment file is copied from the old folder,
   and nobody answers a question.
3. Each time the driver is stuck, the observer writes one line in the log,
   and only then may the team give the missing piece.
4. Stop at 12 minutes, or when the tests run and the product starts. Not
   finishing is a result: the log says why.

| # | Where the README stopped being enough | What was missing (a command, a version, a key, a file, a step in the wrong order) | Who had to say it |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

| | |
|---|---|
| Minutes from `git clone` to the tests running | |
| Minutes from `git clone` to the product starting | |
| Lines in the log | |
| Anything a teammate had to send privately (a key, a password, a file) | |

**Afterwards (3 minutes).** Open one issue for each line of the log, in your
own repository. Each is a small Sprint 1 pull request against the README.
Anything in the last row is a finding for checklist item G5: decide where
that secret will live so that the next person does not need to ask for it.

A log with no lines is rare. If yours has none, ask the observer to try the
step you are least sure of.

## Step 5 — Book the real drill (5 minutes)

Tonight's driver was a teammate on a machine that already had your tools.
Before the presentations, someone who has never run your product will follow
your README on a machine that has never seen the project (checklist **G** in
[`checklists.md`](../../checklists.md)). Decide now:

| | |
|---|---|
| Who runs it (a teammate's clean machine, or a member of another team) | |
| Which sprint (3 is better than 4) | |
| The issue number that tracks it | |

Open that issue before you leave tonight.
