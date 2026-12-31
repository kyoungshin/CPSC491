# Git workflow — one branch, pull requests, and the CI gate with AI

CPSC 491 uses a **one-branch flow**: `main` is the only long-lived branch.
Every change is made on a short branch, arrives by pull request, passes the
CI gate, and is approved by a teammate. Read this once as a team before
Sprint 1 and follow it for the rest of the semester.

---

## 1. The branches

| Branch | Lives | Holds | Who merges into it |
|---|---|---|---|
| `main` | forever | the product and the report as they stand today: always working, always green | everyone, by pull request only |
| `<issue>-<slug>` | hours to a few days | one story, task or bug | you, cut from `main` |

```
main   ──●────●────────●─────●────────●──▶   tags (optional): v0.1, v0.2, …
          \  /  \      /     \        /
work       ●     ●───●        ●──●──●        12-login-api, 27-report-section-2
```

There is no `develop` branch and there are no release or hotfix branches.
Something that is broken on `main` is fixed the same way as anything else:
an issue, a short branch, a pull request.

**Naming.** Lead with the issue number so the branch, the issue and the pull
request are one trail: `12-login-api`, `27-report-section-2`,
`41-fix-dead-links`.

**Releases are tags on `main`.** Tag what you showed at a sprint review or
submitted, if your team wants a name for it (`v0.1` = end of Sprint 1, …,
`v1.0` = the final submission). Tags are optional; a green `main` is not.

## 2. The everyday loop (branch → pull request → main)

```bash
git switch main && git pull                    # always start current
git switch -c 12-login-api                     # one branch per issue
# ... work in small commits ...
python .github/scripts/check_repo.py           # the harness, locally
git push -u origin 12-login-api
gh pr create --base main --fill                # or the GitHub web UI
```

Then: **the checks must be green** and **a teammate who is not the author
must approve**. Merge with *squash* so `main` keeps one clean commit per
issue, then delete the branch. `Closes #12` in the pull request body closes
the issue automatically.

Rules that keep this sane:
- One issue per branch. If you find unrelated work, file an issue and branch
  again — do not smuggle it in.
- Keep branches short. A branch that lives a week collects conflicts; split
  the issue instead.
- Rebase on `main` (or merge `main` in) before asking for review, so the
  reviewer sees your change and not someone else's conflict.
- Never commit straight to `main`. Branch protection refuses it anyway.
- **`main` always works.** Whatever is in `app/` installs, runs and passes
  its tests at every commit. Unfinished work stays on its branch or behind a
  flag.

## 3. The CI gate with AI

Your team builds this gate during the semester; the full guide, with the
clicks and the costs, is [`ai-on-github.md`](ai-on-github.md). In short:

| Layer | What | Required? |
|---|---|---|
| 1 | Checks in GitHub Actions that decide whether a pull request may merge | yes |
| 2 | Instruction files that tell Copilot your team's rules | yes |
| 3 | Copilot code review on your pull requests | as far as the free student plan covers it |
| 4 | An agent that repairs (Copilot cloud agent, *Fix with Copilot*) | optional |
| 5 | GitHub Agentic Workflows | optional, advanced |

`.github/workflows/ci.yml` runs on every pull request into `main` and on
every push to `main`. Three checks are required:

| Check | What it does | What it catches |
|---|---|---|
| **Repository harness** | runs `.github/scripts/check_repo.py` — every gate | report structure drift, orphan documents, invented issue numbers, dead links, committed secrets |
| **Build, test and lint** | builds `app/`, runs its tests and its linter | code that looks right but does not run; missing tests; style drift |
| **PR links an issue and discloses AI use** | reads the pull request body and the list of changed files | pull requests with no linked issue, no AI disclosure, no statement of what was verified; a change to the gate itself (workflows, harness scripts, agent instructions, a removed test) with no `## Gate change` section |

The scaffold ships a starter for *Build, test and lint*. Making it build,
test and lint **your** stack is Sprint 1 work. Until the readiness date in
`ci.yml` (`ENFORCE_FROM`, the day after the last group's Sprint 1 ends) a
missing test or lint step is a warning; from that date it fails the check.

Run the same harness locally *before* you push — that is the whole point of
a harness:

```bash
python .github/scripts/check_repo.py          # seconds, no install
python .github/scripts/check_repo.py --strict # warnings fail too
```

The inventory gates (G8–G10: issues cited in the report, documents listed,
every issue on the chain) are **advisory** in CI, so an issue filed
mid-sprint does not redden an unrelated pull request. They block with
`--strict`, which is what I run before a sprint review and on the Preview
and Final reports.

**An AI review is advice, not an approval.** Copilot may comment on every
pull request; a teammate still approves it. Leave *Allow Copilot to approve
pull requests* off.

**Deploying.** If your product deploys somewhere (Pages, a container, a
cloud function), add a second workflow triggered on `push: tags: ['v*']` so
only tagged, reviewed, green code ships. Keep every credential in repository
secrets.

## 4. Branch protection (leader sets this once)

`bash scripts/bootstrap.sh` does this for you. By hand: *Settings → Rules →
Rulesets → New branch ruleset* (or classic branch protection) for `main`:

- ✅ **Target branches → Add target → Include by pattern** → `main`.
  ❌ Never *Include all branches* (`~ALL`): the rules below would then apply
  to your work branches too, so no one could push a branch to open a pull
  request from
- ✅ Require a pull request before merging
- ✅ Require approvals: **1** — GitHub will not let you approve your own
  pull request, so this is what guarantees a second pair of human eyes
- ✅ Dismiss stale approvals when new commits are pushed
- ✅ Require status checks to pass: `Repository harness`,
  `Build, test and lint`, `PR links an issue and discloses AI use`
- ✅ Require branches to be up to date before merging
- ✅ Require conversation resolution before merging
- ❌ Do **not** allow force pushes or deletions
- ❌ **No bypass.** In a ruleset, leave the *Bypass list* empty; in classic
  branch protection, tick *Do not allow bypassing the above settings*
  (`bootstrap.sh` sets `enforce_admins: true`). The leader owns the
  repository and is its admin: without this, the gate would hold for
  everyone except the one person who can turn it off

Everything above is deliberate: it is what makes "human in the loop"
structural instead of a promise. An AI can write the whole change and review
it — but it cannot approve it, and it cannot merge past a red check.

> **Plan caveat, verified the hard way.** GitHub does **not** allow branch
> protection on a **private** repository on the free plan — `bootstrap.sh`
> will tell you so rather than pretending it worked. Either make the
> repository **public**, or activate the free student benefits through
> [GitHub Education](https://education.github.com) and re-run the script.
> Without one of those, the merge rule is honour-based: you still open pull
> requests and still get a non-author approval, but nothing stops a merge.

## 5. Commit provenance for AI-assisted work

Add a trailer to any commit an assistant helped write:

```
fix: correct token refresh on session timeout

The refresh call used the expired token, so the retry failed too.

Assisted-by: GitHub Copilot
```

`Assisted-by:` is the convention most open-source projects have converged on
(the Linux kernel, Fedora and LLVM among them). There is no industry-wide
standard yet, so **this course uses `Assisted-by:`**. Never add
`Signed-off-by` on a model's behalf — sign-off is a statement of human
accountability, and accountability does not transfer to a tool.

## 6. Quick reference

```bash
git switch main && git pull                        # start clean
git switch -c <issue>-<slug>                       # new work
python .github/scripts/check_repo.py               # local gate
git push -u origin HEAD && gh pr create --base main
# green checks + 1 approval → squash merge → branch deleted
```
