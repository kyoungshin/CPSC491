#!/usr/bin/env python3
"""CPSC 491 repository harness — the automated gates that check AI (and human)
output before a pull request can merge.

Each gate below exists because of a specific, observed LLM failure mode. Read
`docs/aidlc/hitl-gates.md` for the why; this file is the what. It is one of
the required checks of the CI gate (`docs/ai-on-github.md`, layer 1).

    python .github/scripts/check_repo.py            # run all gates
    python .github/scripts/check_repo.py --strict   # warnings fail too

Standard library only, so it runs anywhere with Python 3.9+ and needs no
install step. GITHUB_TOKEN (provided automatically in Actions) enables the
issue-existence check; without it that gate is skipped, not failed.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# The sections the CPSC 491 project report template requires, in the
# template's order. The main body between "Major Outcomes" and "Summary and
# Conclusion" is the team's own (2. Software Development Process, 3.
# Requirements, ...), so a section's number depends on the team: headings in
# report.md are matched by title, with or without a typed number.
REQUIRED_REPORT_SECTIONS = [
    "Abstract",
    "Introduction",
    "Problem Definition",
    "Goals and Objectives",
    "Major Outcomes",
    "Summary and Conclusion",
    "AI Usage",
    "References",
]

# Files that are meant to contain 〈placeholders〉 — templates and examples.
TEMPLATE_GLOBS = [
    "README_TEMPLATE.md",
    "CLAUDE.md",                     # copy-and-edit template
    "AGENTS.md",
    ".github/**/*.md",
    "docs/aidlc/*.md",               # course reference material
    "docs/**/example-*.md",
    "docs/sprint-reviews/sprint-*.md",
    "report/report.md",
]

SECRET_PATTERNS = [
    (r"AKIA[0-9A-Z]{16}", "AWS access key id"),
    (r"ghp_[A-Za-z0-9]{36}", "GitHub personal access token"),
    (r"github_pat_[A-Za-z0-9_]{50,}", "GitHub fine-grained token"),
    (r"sk-[A-Za-z0-9]{20,}", "OpenAI-style secret key"),
    (r"sk-ant-[A-Za-z0-9\-_]{20,}", "Anthropic API key"),
    (r"AIza[0-9A-Za-z\-_]{35}", "Google API key"),
    (r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----", "private key block"),
    (r"(?i)(password|passwd|secret|api[_-]?key)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]", "hardcoded credential"),
]

# Fenced code blocks: links inside them are documented examples, not links.
FENCE_RE = re.compile('^ {0,3}(?:`{3,}|~{3,}).*?^ {0,3}(?:`{3,}|~{3,})', re.S | re.M)

PLACEHOLDER_PATTERNS = [r"〈[^〉]{0,80}〉", r"\bTODO\b", r"\bFIXME\b", r"(?i)lorem ipsum"]

failures: list[str] = []
warnings: list[str] = []


def fail(gate: str, msg: str) -> None:
    failures.append(f"{gate}: {msg}")


def warn(gate: str, msg: str) -> None:
    warnings.append(f"{gate}: {msg}")


def inventory_issue(gate: str, msg: str) -> None:
    """Inventory gates (G8, G9, G10) are advisory on a pull request and
    blocking with --strict.

    Rationale: an issue filed mid-sprint that nobody has added to the report
    yet should not redden an unrelated pull request - that teaches people to
    resent the harness. With one branch (`main`) every pull request is a merge
    into main, so these gates warn there. Run with --strict before each sprint
    review and before the Preview and the Final report: then the document and
    the board must be in step.
    """
    enforcing = "--strict" in sys.argv
    (fail if enforcing else warn)(gate, msg + ("" if enforcing else
                                 "  [advisory; fails with --strict]"))


def md_files() -> list[Path]:
    out: list[Path] = []
    for p in ROOT.rglob("*.md"):
        rel = p.relative_to(ROOT).as_posix()
        # course/tools/claude-skills/ holds the instructor's evaluator prompts, which quote
        # example links such as [epic:#12](…/issues/N) on purpose; they are not documents.
        # proposal/ is the team's CPSC 490 proposal, kept as a frozen reference copy:
        # its links and issue numbers belong to last semester's repository.
        if rel.startswith((".git/", "node_modules/", "course/tools/claude-skills/", "proposal/")):
            continue
        if "/node_modules/" in rel or "/.venv/" in rel or "/venv/" in rel:
            continue                 # dependencies inside app/ are not the team's documents
        out.append(p)
    return sorted(out)


def is_deliverable(path: Path) -> bool:
    """True for files the TEAM authors as project work.

    Course scaffolding — docs/aidlc/, docs/git-workflow.md, README*,
    CLAUDE.md, .github/ — is reference material. It legitimately contains
    example issue numbers and placeholders, so the content gates below would
    otherwise flag the very documents that explain them.
    """
    rel = path.relative_to(ROOT).as_posix()
    if path.name.startswith("example-"):
        return False    # worked examples ship with the scaffold; their issue
                        # numbers belong to the example repo, not to yours
    if rel.startswith(("report/", "docs/specs/", "docs/sprint-reviews/")):
        return True
    if rel.startswith("docs/design/"):
        return not path.stem.isupper()   # DIAGRAMS.md is reference material
    return False


def is_template(path: Path) -> bool:
    rel = path.relative_to(ROOT)
    return any(rel.match(g) or rel.as_posix().startswith(g.split("**")[0].rstrip("/") + "/")
               and rel.match(g) for g in TEMPLATE_GLOBS) or any(rel.match(g) for g in TEMPLATE_GLOBS)


# ---------------------------------------------------------------- gate 1
def _strip_number(heading: str) -> str:
    """'1.3 Goals and Objectives' / '9. Summary and Conclusion' -> the title."""
    return re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", heading).strip()


def gate_report_structure() -> None:
    """G1 — the project report still follows the course template.

    Catches: the assistant helpfully 'improving' the structure — renaming,
    merging, or dropping template sections. The template is the requirement.
    """
    g = "G1 template-structure"
    p = ROOT / "report" / "report.md"
    if not p.exists():
        fail(g, "report/report.md is missing")
        return
    text = p.read_text(encoding="utf-8", errors="replace")
    headings = [re.sub(r"\s+", " ", m.group(1)).strip()
                for m in re.finditer(r"^#{2,3}\s+(.+?)\s*$", text, re.M)]
    titles = [_strip_number(h).lower() for h in headings]
    found, missing = [], []
    for title in REQUIRED_REPORT_SECTIONS:
        if title.lower() in titles:
            found.append(titles.index(title.lower()))
        else:
            missing.append(title)
    if missing:
        fail(g, "report/report.md is missing section(s) the Word template "
                "requires, with these titles: " + "; ".join(missing))
    if found != sorted(found):
        warn(g, "report sections are out of template order")
    if not missing:
        body = found[REQUIRED_REPORT_SECTIONS.index("Summary and Conclusion")] \
            - found[REQUIRED_REPORT_SECTIONS.index("Major Outcomes")] - 1
        if body < 1:
            fail(g, "report/report.md has no main-body section between 'Major "
                    "Outcomes' and 'Summary and Conclusion'")
        print(f"  {g}: all {len(REQUIRED_REPORT_SECTIONS)} required sections "
              f"present, {max(body, 0)} main-body heading(s)")


# ---------------------------------------------------------------- gate 2
def gate_traceability() -> None:
    """G2 — every spec/design document names the issue(s) it serves.

    Catches: orphan documents. An assistant asked to 'write the design doc'
    will happily produce work nobody planned, which then counts for nothing
    at the sprint review.
    """
    g = "G2 traceability"
    docs = [p for p in (ROOT / "docs").rglob("*.md")
            if p.parent.name in ("specs", "design") and is_deliverable(p)
            ] if (ROOT / "docs").exists() else []
    if not docs:
        warn(g, "no specification or design documents of your own yet - the "
                "example-* files that ship with the scaffold are reference, "
                "not deliverables")
        return
    for p in docs:
        head = "\n".join(p.read_text(encoding="utf-8", errors="replace").splitlines()[:8])
        if not re.search(r"#\d+", head):
            fail(g, f"{p.relative_to(ROOT).as_posix()} does not name an issue in its first 8 lines "
                    f"(expected a line like '> Epic: #1 · Stories: #2, #3')")
    print(f"  {g}: checked {len(docs)} document(s)")


# ---------------------------------------------------------------- gate 3
def gate_issue_refs_exist() -> None:
    """G3 — issue numbers cited in documents actually exist.

    Catches: invented issue numbers. Models produce plausible-looking
    references (#42) with no hesitation; a citation that resolves to nothing
    is worse than no citation.
    """
    g = "G3 issue-refs"
    repo = os.environ.get("GITHUB_REPOSITORY")
    token = os.environ.get("GITHUB_TOKEN")
    if not (repo and token):
        print(f"  {g}: skipped (no GITHUB_REPOSITORY/GITHUB_TOKEN — runs in CI)")
        return
    refs: dict[int, set[str]] = {}
    for p in md_files():
        if not is_deliverable(p):
            continue
        rel = p.relative_to(ROOT).as_posix()
        for m in re.finditer(r"(?<![\w/])#(\d{1,5})\b", p.read_text(encoding="utf-8", errors="replace")):
            refs.setdefault(int(m.group(1)), set()).add(rel)
    if not refs:
        print(f"  {g}: no issue references found")
        return
    bad: list[str] = []
    for num, where in sorted(refs.items()):
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}/issues/{num}",
            headers={"Authorization": f"Bearer {token}", "User-Agent": "cpsc491-harness",
                     "Accept": "application/vnd.github+json"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                bad.append(f"#{num} (cited in {', '.join(sorted(where))})")
            else:
                warn(g, f"could not verify #{num}: HTTP {e.code}")
        except Exception as e:  # network trouble must not fail the build
            warn(g, f"could not verify #{num}: {e}")
    for b in bad:
        fail(g, f"cited issue does not exist: {b}")
    print(f"  {g}: verified {len(refs)} distinct issue reference(s)")


# ---------------------------------------------------------------- gate 4
def gate_links() -> None:
    """G4 — relative links point at files that exist.

    Catches: confident references to files the assistant never created, and
    paths that drifted after a rename.
    """
    g = "G4 links"
    broken = 0
    for p in md_files():
        text = p.read_text(encoding="utf-8", errors="replace")
        # strip fenced code blocks: links inside them are examples, not links
        text = re.sub(FENCE_RE, "", text)
        for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = m.group(1).strip()
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            path = (p.parent / target.split("#")[0]).resolve()
            if not str(path).startswith(str(ROOT)):
                continue
            if not path.exists():
                fail(g, f"{p.relative_to(ROOT).as_posix()} links to missing '{target}'")
                broken += 1
    if not broken:
        print(f"  {g}: all relative links resolve")


# ---------------------------------------------------------------- gate 5
def gate_secrets() -> None:
    """G5 — no credentials committed.

    Catches: the assistant pasting a working key into an example, and the
    classic 'just hardcode it for now'.
    """
    g = "G5 secrets"
    hits = 0
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT).as_posix()
        if not p.is_file() or rel.startswith((".git/", "node_modules/")):
            continue
        if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".pdf", ".pptx", ".docx", ".xlsx", ".zip"):
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="strict")
        except (UnicodeDecodeError, OSError):
            continue
        for pattern, label in SECRET_PATTERNS:
            for m in re.finditer(pattern, text):
                if "check_repo.py" in rel:  # this file lists the patterns
                    continue
                # Explicit, greppable escape hatch for test fixtures and
                # documentation examples. Audit every use with:
                #   grep -rn "allowlist secret" .
                line_no = text.count(chr(10), 0, m.start())
                line = text.splitlines()[line_no]
                if "allowlist secret" in line:
                    continue
                fail(g, f"possible {label} in {rel} (line {text[:m.start()].count(chr(10)) + 1})")
                hits += 1
    if not hits:
        print(f"  {g}: no credential patterns found")


# ---------------------------------------------------------------- gate 6
def gate_placeholders() -> None:
    """G6 — unfilled placeholders (warning).

    Not a hard failure: templates and examples are supposed to have them.
    But a document you claim is finished should not still say 〈…〉 or TODO,
    and reviewers use this list at the review gate.
    """
    g = "G6 placeholders"
    total = 0
    for p in md_files():
        if not is_deliverable(p) or is_template(p):
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        n = sum(len(re.findall(pat, text)) for pat in PLACEHOLDER_PATTERNS)
        if n:
            warn(g, f"{p.relative_to(ROOT).as_posix()} has {n} unfilled placeholder(s)/TODO(s)")
            total += n
    if not total:
        print(f"  {g}: no stray placeholders outside templates")


# ---------------------------------------------------------------- gate 7
def gate_diagrams() -> None:
    """G7 - every design document contains a diagram.

    Catches: design-by-prose. A design nobody drew is a design nobody
    checked; structure is the thing readers cannot reconstruct from
    paragraphs. See docs/design/DIAGRAMS.md.
    """
    g = "G7 diagrams"
    d = ROOT / "docs" / "design"
    docs = [p for p in d.glob("*.md") if is_deliverable(p)] if d.exists() else []
    if not docs:
        warn(g, "no design documents of your own yet (copy yours from your CPSC 490 "
                "repository; the shipped example-design.md is reference)")
        return
    for p in docs:
        text = p.read_text(encoding="utf-8", errors="replace")
        has_mermaid = "```mermaid" in text
        has_image = re.search(r"!\[[^\]]*\]\([^)]+\)", text) is not None
        if not (has_mermaid or has_image):
            fail(g, f"{p.relative_to(ROOT).as_posix()} has no diagram - embed a "
                    f"```mermaid block or an exported image (docs/design/DIAGRAMS.md)")
    print(f"  {g}: checked {len(docs)} design document(s)")


# ---------------------------------------------------------------- gate 8
SECTION_FOR_LABEL = {
    # section title in report.md -> issue labels that must be linked there
    "Goals and Objectives": ("epic", "user-story"),
}


def _report_section(text: str, title: str) -> str | None:
    """Return the body under the heading with this title (level 2 or 3, with
    or without a typed number) up to the next heading of level 2 or 3."""
    pat = (r"^#{2,3}\s+(?:\d+(?:\.\d+)*\.?\s+)?" + re.escape(title)
           + r"\s*$(.*?)(?=^#{2,3}\s|\Z)")
    m = re.search(pat, text, re.M | re.S | re.I)
    return m.group(1) if m else None


def gate_activities_linked() -> None:
    """G8 - every goal and objective on the board is cited in the report.

    Section 1.3 (Goals and Objectives) carries the epics and user stories:
    the project is judged at the end against the goals and objectives of its
    proposal, so each one must be findable from the report.

    Catches: the board and the document drifting apart. A goal the report
    never mentions is work the reader cannot see; a report listing goals
    nobody filed is fiction.
    """
    g = "G8 goals-linked"
    repo = os.environ.get("GITHUB_REPOSITORY")
    token = os.environ.get("GITHUB_TOKEN")
    prop = ROOT / "report" / "report.md"
    if not (repo and token):
        print(f"  {g}: skipped (no GITHUB_REPOSITORY/GITHUB_TOKEN - runs in CI)")
        return
    if not prop.exists():
        return  # G1 already reported it
    text = prop.read_text(encoding="utf-8", errors="replace")
    total_links = 0
    unlinked = 0
    for num, labels in SECTION_FOR_LABEL.items():
        section = _report_section(text, num)
        if section is None:
            fail(g, f"could not find the section '{num}' in report/report.md")
            continue
        if "〈" in section:
            # Still the untouched skeleton (angle-bracket placeholders). Say so
            # once, gently, instead of listing every issue in the repository -
            # a team on day one has not written this section yet.
            warn(g, f"report section '{num}' is still the skeleton - write your "
                    f"goals and objectives there and cite their issues")
            continue
        linked = {int(n) for n in re.findall(r"#(\d{1,5})", section)}
        linked |= {int(n) for n in re.findall(r"/issues/(\d{1,5})", section)}
        total_links += len(linked)
        for label in labels:
            url = (f"https://api.github.com/repos/{repo}/issues"
                   f"?state=open&labels={label}&per_page=100")
            req = urllib.request.Request(url, headers={
                "Authorization": f"Bearer {token}", "User-Agent": "cpsc491-harness",
                "Accept": "application/vnd.github+json"})
            try:
                with urllib.request.urlopen(req, timeout=20) as r:
                    issues = json.load(r)
            except Exception as e:
                warn(g, f"could not list '{label}' issues: {e}")
                continue
            for issue in issues:
                if "pull_request" in issue:
                    continue
                if issue["number"] not in linked:
                    unlinked += 1
                    inventory_issue(g, f'#{issue["number"]} ({label}) '
                                       f'"{issue["title"][:45]}" is not cited in the '
                                       f"report's section '{num}'")
    if not unlinked:
        print(f"  {g}: {total_links} issue link(s) in Goals and Objectives, "
              f"nothing unlinked")


# ---------------------------------------------------------------- gate 9
def gate_documents_linked() -> None:
    """G9 - every specification and design document is named in the report.

    Catches: technical detail that exists but that no reader of the report
    can find. The report's main body (requirements, design and architecture)
    is the index of the project's specifications and designs; a document
    missing from it is invisible work.
    """
    g = "G9 documents-linked"
    prop = ROOT / "report" / "report.md"
    if not prop.exists():
        return  # G1 already reported it
    docs = [p for p in (ROOT / "docs").rglob("*.md")
            if p.parent.name in ("specs", "design") and is_deliverable(p)
            ] if (ROOT / "docs").exists() else []
    if not docs:
        warn(g, "nothing to index in the report yet - no specification or design "
                "documents of your own")
        return
    text = prop.read_text(encoding="utf-8", errors="replace")
    for d in docs:
        rel = d.relative_to(ROOT).as_posix()
        if rel not in text and d.name not in text:
            inventory_issue(g, f"{rel} is not named anywhere in report/report.md "
                               f"(name it where the report describes that requirement or design)")
    print(f"  {g}: checked {len(docs)} document(s) against report/report.md")


# ---------------------------------------------------------------- gate 10
NEEDS_PARENT = ("user-story", "feature", "enhancement", "bug", "task", "sub-task")
# `## Epic` / `## Parent` followed by a #n - the shape the issue templates ask for.
PARENT_HEADING_RE = re.compile(r"^#{2,}\s*(?:epic|parent)\b[^\n]*\n+[^\n]*?#(\d{1,5})",
                               re.I | re.M)


def _gh_json(repo: str, token: str, path: str):
    """One GET against the issues API, parsed. Raises on failure."""
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}{path}",
                                 headers={"Authorization": f"Bearer {token}",
                                          "User-Agent": "cpsc491-harness",
                                          "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def gate_hierarchy() -> None:
    """G10 - the work breakdown is one unbroken chain.

    epic (goal) -> user story (objective) -> feature / enhancement / bug ->
    task / sub-task. The whole point is that a reader can start at a goal in
    the report's Goals and Objectives and walk all the way down to the
    smallest piece of work. An item with no parent breaks that walk, and it
    is usually a sign of work nobody traced back to an objective.

    Parents are found by asking every issue for its CHILDREN
    (/issues/N/sub_issues) - GitHub does not put a parent pointer on the
    issue payload - and by the `#n` under a `## Epic` / `## Parent` heading,
    which is what the issue templates ask for.

    A writing task (`task` + `documentation`) is exempt: a report-writing
    task with no objective above it carries its own points, and
    `scripts/sprint_report.py` is the one that asks for them.

    Advisory on a pull request, blocking with --strict, like G8 and G9: an
    item filed mid-sprint that nobody has parented yet should not redden an
    unrelated pull request.
    """
    g = "G10 hierarchy"
    repo = os.environ.get("GITHUB_REPOSITORY")
    token = os.environ.get("GITHUB_TOKEN")
    if not (repo and token):
        print(f"  {g}: skipped (no GITHUB_REPOSITORY/GITHUB_TOKEN - runs in CI)")
        return
    try:
        issues = [i for i in _gh_json(repo, token, "/issues?state=open&per_page=100")
                  if "pull_request" not in i]
    except Exception as e:
        warn(g, f"could not list issues: {e}")
        return
    if not issues:
        print(f"  {g}: no open issues yet")
        return

    parented = set()
    for i in issues:
        try:
            kids = _gh_json(repo, token,
                            f"/issues/{i['number']}/sub_issues?per_page=100")
        except Exception:
            kids = []               # sub-issues unavailable; body refs still count
        if isinstance(kids, list):
            parented |= {k["number"] for k in kids
                         if isinstance(k, dict) and "number" in k}
        if PARENT_HEADING_RE.search(i.get("body") or ""):
            parented.add(i["number"])

    orphans = 0
    for i in issues:
        labels = [l["name"] for l in i.get("labels", [])]
        if "epic" in labels:
            continue                # an epic is the top of the chain by definition
        kind = next((l for l in NEEDS_PARENT if l in labels), None)
        if kind is None:
            continue                # untyped issue: G8's business, not this gate
        if kind == "task" and "documentation" in labels:
            continue                # a writing task may stand alone with its own sp: (README section 4)
        if i["number"] not in parented:
            orphans += 1
            inventory_issue(g, f'#{i["number"]} ({kind}) "{i["title"][:42]}" names no '
                               f"parent - put it under the item it belongs to "
                               f"(epic -> user story -> feature/enhancement/bug -> "
                               f"task/sub-task)")
    if not orphans:
        print(f"  {g}: all {len(issues)} open issue(s) sit on the chain")


# ---------------------------------------------------------------- gate 11
CI_WORKFLOW = ".github/workflows/ci.yml"
REQUIRED_JOB_NAMES = ("Repository harness", "Build, test and lint",
                      "PR links an issue and discloses AI use")
INSTRUCTION_FILES = (".github/copilot-instructions.md", "AGENTS.md")


def gate_ai_gate() -> None:
    """G11 - the CI gate with AI is still in place.

    The required checks are only as good as the workflow that defines them,
    and Copilot reviews only as good as the instructions it reads
    (docs/ai-on-github.md, layers 1 and 2).

    Catches: a check renamed or deleted so a red pull request can merge (a
    renamed job silently stops being a REQUIRED check), and an instructions
    file that was never written, so every AI review starts from nothing.
    """
    g = "G11 ai-gate"
    wf = ROOT / CI_WORKFLOW
    if not wf.exists():
        fail(g, f"{CI_WORKFLOW} is missing - the required checks are defined there")
    else:
        text = wf.read_text(encoding="utf-8", errors="replace")
        for name in REQUIRED_JOB_NAMES:
            if not re.search(r"^\s*name:\s*[\"']?" + re.escape(name) + r"[\"']?\s*$", text, re.M):
                fail(g, f"{CI_WORKFLOW} has no job named '{name}' - it is a required "
                        f"check; change what the job runs, never its name")
    for rel in INSTRUCTION_FILES:
        p = ROOT / rel
        if not p.exists():
            fail(g, f"{rel} is missing - it tells Copilot and other agents your "
                    f"team's rules (docs/ai-on-github.md, layer 2)")
        elif "〈" in p.read_text(encoding="utf-8", errors="replace"):
            warn(g, f"{rel} is still the skeleton - fill in its bracketed "
                    f"placeholders as a team, in a reviewed pull request "
                    f"(expected by Sprint 2)")
    print(f"  {g}: checked {CI_WORKFLOW} and {len(INSTRUCTION_FILES)} instruction file(s)")


def main() -> int:
    strict = "--strict" in sys.argv
    # A Windows console (cp1252) cannot print every character an issue title
    # or a file name may hold: replace such a character, never crash on it.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    print("CPSC 491 repository harness\n" + "=" * 34)
    for gate in (gate_report_structure, gate_traceability, gate_issue_refs_exist,
                 gate_links, gate_secrets, gate_diagrams, gate_activities_linked,
                 gate_documents_linked, gate_hierarchy, gate_ai_gate,
                 gate_placeholders):
        gate()
    print()
    for w in warnings:
        print(f"WARN  {w}")
    for f in failures:
        print(f"FAIL  {f}")
    print()
    if failures or (strict and warnings):
        print(f"HARNESS RED — {len(failures)} failure(s), {len(warnings)} warning(s).")
        print("Fix the cause, re-run, and say in your PR what you verified.")
        return 1
    print(f"HARNESS GREEN — 0 failures, {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
