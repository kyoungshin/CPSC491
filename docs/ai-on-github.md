# AI on GitHub: what is available to your team

CPSC 491 asks every team to build a **CI gate with AI** in its team repository:
GitHub Actions decide whether a pull request may merge, GitHub Copilot reviews
it, and an agent may help repair it. This page says what GitHub offers, what
it costs, what the course requires, and how to turn each piece on.

Checked against GitHub's documentation on December 30, 2026. GitHub changes
these features often: when this page and GitHub's own page disagree, GitHub's
page is right. Tell me, so I can fix this one.

## The course rule in short

- **Required for every team:** required checks in GitHub Actions (build, tests,
  lint) and an instructions file that states your team's review rules.
- **Required as far as the free student plan covers it:** a Copilot code review
  on your pull requests. When your free allowance for the month is used up, you
  have met the requirement for that month: say so in the pull request.
- **Optional:** everything beyond that. The Copilot cloud agent, GitHub Agentic
  Workflows, other agents, other models.
- **Your own money is allowed, never required.** A team that wants to go
  further may pay for a larger plan or for extra usage. No grade depends on it.
- **No limit on how far you go with AI in the repository:** code, tests,
  diagrams, reviews, pipelines, agents. Two things stay with people:
  1. **A teammate approves every pull request.** An AI review is advice, not an
     approval.
  2. **You write the project report's text yourselves** (see the syllabus, "Use
     of AI tools"), and you describe your AI use in the report's AI Usage
     section and in each pull request.

## Step 0: get Copilot Student (free)

Every member does this once, in the first week.

1. Sign in to GitHub and open `github.com/settings/education/benefits`. If you
   are not verified as a student yet, click **Start an application** and use
   your CSUF email. Approval can take several days: start now.
2. Under "Free GitHub developer resources for students and teachers", click
   **Learn more** and follow the prompts to activate **Copilot Student**.
3. GitHub checks your eligibility again every month.

If you are approved and still see Copilot Free, open your Copilot settings and
activate the plan there.

## What is available

| Feature | What it does | Free student plan | Cost |
|---|---|---|---|
| Code completions and chat in the editor | Suggests code as you type, answers questions about your code | Yes, unlimited completions | Chat uses AI credits |
| Agent mode in the editor, Copilot CLI | Edits several files and runs commands on your machine while you watch | Yes | AI credits |
| **Copilot code review** | Reviews a pull request on github.com and leaves comments with suggested changes | Listed as included | About 25 credits per review at **Lite**, 150 at Balanced, 1,000 at Max |
| **Copilot cloud agent** | Takes an issue, works in the cloud, opens a pull request for you to review | Listed as included | AI credits, more for long sessions |
| **Fix with Copilot** | On a failed workflow run or a review comment, asks the cloud agent to fix it | With the cloud agent | AI credits |
| Repository instructions | Files that tell Copilot your team's rules | Yes | Free |
| **GitHub Agentic Workflows** (`gh aw`) | A workflow written in Markdown that runs an agent inside GitHub Actions | The tool is free | The agent's usage, charged to the member whose token it uses |
| Third-party agents on GitHub (other vendors' agents) | The same idea with another vendor's agent | **No**: paid plans only | Paid |

"Listed as included" means GitHub's plan table lists it for Copilot Student. We
confirm it together in the first sprint. If your account does not offer a
feature, tell me: the requirement follows what the free plan really gives you.

The student plan picks the AI model for you ("Auto"). Paid plans let you choose.

## AI credits: how usage is counted

- Copilot usage is measured in **AI credits**. One credit is one cent.
- The student plan includes a monthly allowance of credits. GitHub does not
  publish its size. It resets at 00:00 UTC on the 1st of each month, and unused
  credits do not carry over.
- Your usage dashboard in your GitHub billing settings shows what is left.
- When the allowance is used up you can wait for the reset, or pay.

**Spend credits where they count:**

- Request a review when the pull request is ready, not on every push.
- Keep the review effort at **Lite**.
- Keep pull requests small. A small pull request costs less to review and gets
  better comments.
- Do not hand the cloud agent a vague issue. Write the acceptance criteria
  first.

**If you decide to pay:** set a budget first, with a hard stop. Open
`github.com/settings/billing`, then **Budgets and alerts**, **New budget**,
budget type **AI credits budget**, an amount you accept, and turn on **Stop
usage when budget limit is reached**.

## The gate, layer by layer

### Layer 1 (required): checks that decide

A pull request to `main` may merge only when these pass. They are ordinary
GitHub Actions jobs, with no AI and no cost in a public repository.

- your project's build,
- your tests,
- your linter or formatter,
- the course checks already in the scaffold ("PR links an issue and discloses
  AI use", "Repository harness").

Mark them as required in the branch ruleset for `main`, together with one
approving review from a teammate.

### Layer 2 (required): tell Copilot your rules

Copilot reviews and writes better when it knows your project. Add:

- `.github/copilot-instructions.md`: rules for the whole repository. What the
  project is, how to build and test it, your naming and error-handling rules,
  what a reviewer must always check.
- `.github/instructions/NAME.instructions.md`: rules for some paths only. Start
  the file with the paths it covers:

  ```markdown
  ---
  applyTo: "src/api/**/*.py"
  ---
  Every endpoint validates its input and has a test for the failure case.
  ```

- `AGENTS.md`: the same kind of rules in the form other agents also read.

Copilot code review and the cloud agent both read these files. Write them as a
team, review them in a pull request, and improve them when Copilot gets
something wrong: that history is part of your sprint evidence.

### Layer 3 (required while your free allowance lasts): Copilot code review

**Ask for a review by hand** (works on every plan that has code review):

1. Open the pull request. In the right sidebar, under **Reviewers**, click
   **Request** next to **Copilot**. From a terminal:
   `gh pr edit PR-NUMBER --add-reviewer @copilot`
2. The review usually arrives in under a minute, as comments on the changed
   lines.
3. For each comment, decide: apply the suggested change, fix it your own way,
   or reply why it does not apply. Do not leave a comment unanswered.
4. After you push fixes, click the **Re-request review** icon next to Copilot
   only if the change was large. Each review uses credits.

**Set the effort to Lite:** repository **Settings**, **Copilot**, **Code
review**, **Review effort level**. The default is Balanced, which costs about
six times more.

**Automatic review (try it, keep it if your plan allows it):** repository
**Settings**, **Rulesets**, **New ruleset**, **New branch ruleset**. Set
**Enforcement status** to Active, add `main` under **Target branches**, and
under **Branch rules** select **Automatically request Copilot code review**.
Leave **Review new pushes** off to save credits.

**Leave "Allow Copilot to approve pull requests" off.** In this course a
person approves.

### Layer 4 (optional): an agent that repairs

- **Assign an issue to Copilot:** open the issue, and in the right sidebar
  under **Assignees** choose **Copilot**. It opens a pull request and asks for
  your review.
- **Ask in a pull request:** write a comment that starts with `@copilot` and
  says what to change.
- **Fix a failed check:** on the failed workflow run's job page, click **Fix
  with Copilot**.

When Copilot pushes, the workflows do **not** start by themselves: a person
clicks **Approve and run workflows** in the pull request. Read the diff before
you click. The pull request then goes through the same gate as anyone's, and a
teammate who did not ask for the change approves it.

### Layer 5 (optional, advanced): GitHub Agentic Workflows

You write a workflow in Markdown, in `.github/workflows/`, and the `gh aw`
tool compiles it into a normal Actions workflow that runs an agent: for
example, triage every new issue, or write a weekly status report.

```bash
gh extension install github/gh-aw
gh aw add-wizard githubnext/agentics/repo-status
gh aw compile
```

Commit both the `.md` file and the generated `.lock.yml`. The agent runs
read-only and writes only through the "safe outputs" you list in the file.

It needs a secret: for the Copilot engine, `COPILOT_GITHUB_TOKEN`, a
fine-grained personal access token with "Copilot Requests" set to Read, added
with `gh secret set COPILOT_GITHUB_TOKEN`. The usage is charged to the member
who made the token, so agree as a team whose token it is, and never put a
token in a file.

## Rules that keep the gate honest

- **Never commit a token or an API key.** Use repository secrets.
- **Disclose AI use in every pull request** (the template has the line), and
  name the tool.
- **The author of a change does not approve it,** whether the author is a
  person or an agent a person started.
- **A red check is fixed, not skipped.** Do not make a check optional to merge.
- **Keep the evidence:** the Copilot comments and your answers stay in the
  pull request. That thread is what I read at the sprint review.

## What I look for at each sprint

| Sprint | The gate should show |
|---|---|
| 1 | Required checks run on every pull request and block a failing one |
| 2 | The instructions file exists and was reviewed; Copilot reviews are requested and answered |
| 3 | The team has improved its instructions from what Copilot missed; optional: one agent-made fix, reviewed by a teammate |
| 4 | The gate ran for the whole sprint; the report's AI Usage section describes it with links |

## GitHub's own pages

- Plans: <https://docs.github.com/en/copilot/get-started/plans>
- Copilot Student: <https://docs.github.com/en/copilot/how-tos/manage-your-account/free-access-with-copilot-student>
- Billing and AI credits: <https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing>
- Budgets: <https://docs.github.com/en/billing/how-tos/set-up-budgets>
- Code review: <https://docs.github.com/en/copilot/concepts/code-review> and <https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review>
- Automatic review and effort level: <https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-code-review>
- Cloud agent: <https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github>
- Repository instructions: <https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions>
- GitHub Agentic Workflows: <https://github.github.com/gh-aw/>
