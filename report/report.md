# Project Report — 〈Project Title〉

**Department of Computer Science**
**CPSC 491 Capstone Project — Project Report**

**Group 〈N〉 — 〈Group Name〉** · Sponsor: 〈sponsor project code, e.g. ABC-1 / independent〉
Authors: 〈Last, First (GitHub username)〉, 〈…〉
Repository: 〈https://github.com/OWNER/REPO〉
Date: 〈YYYY-MM-DD〉

> **This file is the project report, not a README.** Its sections and guidance
> are copied from the course Word template. Write continuous academic prose:
> no task lists, no emoji, no repository jargon.
>
> Each section below opens with the template's own guidance in a quote block.
> **Delete the quote blocks and every 〈bracket〉 before submitting.**
>
> **You write this text yourselves.** AI tools may help with code, tests,
> diagrams, the presentation and repository work. They may not write the
> report's text, even when disclosed (syllabus, "Use of AI tools").
>
> **Getting this into the Word template for Canvas: one command.** Install
> pandoc once (`winget install pandoc`; macOS `brew install pandoc`), then from
> the repository root:
>
>     pandoc report/report.md -o report/report.docx --reference-doc=report/reference.docx --lua-filter=report/to-word.lua --resource-path=report
>
> `report/reference.docx` is the course Word template and `report/to-word.lua`
> lays your text into it:
>
> - **Cover page:** the template's own cover, filled from the header block
>   above (title, group, authors, repository, date). Type the emails into
>   Word afterwards; keep them out of this file.
> - **Abstract** on its own page; **1. Introduction** starts the next page.
> - **Headings** numbered by Word's own list (the typed `1.` / `1.1` are
>   dropped); **body** Times New Roman 11 pt, 1.5 line spacing, 1.0-inch
>   margins; one blank line before each heading.
> - **Appendices** start on a new page and are not numbered.
> - **Issue references** such as `[epic:#N]` stay short in the text, each a
>   link to the last appendix, **Issue References**, which lists the full
>   issue URLs.
> - **Quote blocks** (this guidance) are left out, and pandoc warns about any
>   〈placeholder〉 still in the text.
>
> **In Word, adjust only images** (size, position). Every other change goes
> into this file, and the Word file is generated again.
>
> **Length: the Final Project Report (due Sun May 9) is more than 100
> pages** under this formatting. The Preview Project Report (due
> Sun Apr 4) is the same document part-way: it has no minimum, and it
> is graded on the same formatting.
>
> **Sections 2 to 8 below are a suggestion for a development project.** The
> template asks for a main body of several sections and leaves their titles to
> you: rename, split or add sections to fit your project. The sections that
> must stay, with these titles, are Abstract, Introduction, Problem
> Definition, Goals and Objectives, Major Outcomes, Summary and Conclusion,
> AI Usage and References (CI gate G1 checks them).

---

## 0. Abstract

> The purpose of the abstract is to help the reader understand the key idea
> of the current document (project report in this case) without reading the
> entire report. Therefore, an abstract should include at least one or two
> paragraphs of background information, including the project motivation, the
> problem to solve, project goals, solutions or outcomes, and the significance
> of your project and solutions, elaborating why the project is non-trivial
> but significant or beneficial.
>
> The last paragraph of this abstract should briefly describe the
> organization of this project report. The abstract should not exceed one
> page. Any abstract exceeded the one-page limit should be shortened.

〈Your abstract. Write it last.〉

## 1. Introduction

> The purpose of this section is to provide the reader with some background
> on the project topic and related field to help the reader understand.
> Assume the reader with a B.S. degree in computer science is not necessarily
> knowledgeable in the selected topic or related areas.
>
> The important elements include a brief background about your project topic,
> motivation, problem to solve, the significance of the project, goals and
> objectives, project outcomes, main contribution or achievement made in this
> project.
>
> If you need to further elaborate the project problem or related field for
> the reader to understand, you can expand this section into a separate
> section called "background" or "related work" as shown in section 1.1,
> particularly when you want to compare your solutions with existing
> solutions.

〈Your introduction.〉

### 1.1 Related Work

> (optional) If necessary, describe the related or existing work in detail in
> this section. This section is like a survey on the selected problem or
> topic. If more space is needed, move this section to the main section of
> this document.

〈Your survey, updated from your proposal. Cite with bracketed numbers that
match the References section: every reference is a source your team has
read.〉

### 1.2 Problem Definition

> (required) Briefly state the problem solved in this project.

〈The problem, in a few sentences. No background and no solution here.〉

### 1.3 Goals and Objectives

> (required) State your project's goals and objectives written in your
> proposal here.

〈State each goal and the objectives under it as your proposal wrote them.
Each goal is an `epic` issue and each objective a `user-story` issue: cite
every one of them here, at the end of its paragraph, as
`[[epic:#12]](https://github.com/OWNER/REPO/issues/12)` or
`[[story:#13]](https://github.com/OWNER/REPO/issues/13)`. If a goal or an
objective changed since the proposal, say what changed and why.〉

### 1.4 Major Outcomes

> (required) Briefly describe the major project outcomes.

〈What exists now that the project is done, in one or two paragraphs.〉

## 2. Software Development Process

> (main body) This section may consist of multiple sections, each of which
> provides detailed descriptions about your project, e.g., 2. Software
> Development Process, 3. Requirements, etc. For development projects,
> describe the software development process model used in this project,
> requirements, design and architecture, development environment, resources
> or tools used, implementation, testing, and project results or outcomes.
> For research projects, describe proposed approaches or solutions,
> methodologies, experimental results, comparison with existing works, etc.
>
> For every diagram, picture, or table, make sure you add a caption with
> title, e.g., Figure 1: Architecture diagram and explain it.

〈How your team worked: the four sprints, the board, the pull request flow,
and your CI gate with AI (which checks decide, what your instructions file
says, how Copilot reviews were used and answered). Use numbers from your
repository: story points planned and closed per sprint, pull requests
reviewed, checks that caught a real defect.〉

## 3. Requirements

〈The requirements the product meets, traced to the objectives in section 1.3
and to your specification documents in `docs/specs/`.〉

## 4. Design and Architecture

〈The architecture and the main design decisions, with diagrams. Keep the
authoritative diagrams in `docs/design/` and include the exported images
here, each with a caption.〉

## 5. Development Environment, Resources and Tools

〈Languages, frameworks, services, data, hardware, and the tools you used,
with versions.〉

## 6. Implementation

〈What was built and how, feature by feature. Point to the code in `app/`.〉

## 7. Testing

〈How the product was tested: the kinds of tests, what the CI gate runs on
every pull request, coverage or other measures, and the defects testing
found.〉

## 8. Project Results

〈What the product does, shown with screenshots and measurements, and
compared with the objectives in section 1.3: which were met, which were not,
and why.〉

## 9. Summary and Conclusion

> Briefly describe a summary of your project, including project problems,
> outcomes, or achievements, followed by a conclusion, stating whether or not
> you achieved your planned goals and objectives are met.
>
> In one or two separate paragraphs, you can also write a recommendation for
> enhancements or future work if there is any.

〈Your summary, conclusion and recommendations.〉

## 10. AI Usage

> (required) Per the course AI policy (see the syllabus, Use of AI tools),
> disclose the AI tools used in the project and in preparing this report:
> which tools, for what tasks (e.g., code generation, test writing,
> debugging, diagramming), and approximately what fraction of each artifact
> was AI-assisted.
>
> Reminder: the text of this report must be your own writing. You remain
> fully responsible for the correctness of all AI-assisted work.

〈Which tools, for which tasks, about what fraction of each artifact, and how
you verified the output. Describe your CI gate with AI here, with links to
pull requests that show it working: a check that blocked a merge, a Copilot
review comment your team acted on, a change to your instructions file after
Copilot missed something. If your team used an agent to make a change, link
the pull request and name the teammate who reviewed it.〉

## 11. References

> List only sources cited in the report. For a web source, give the URL and
> the date accessed.

〈[1] Author. Title. Publisher or venue, year.〉

## Appendices

> The main purpose of Appendices is to provide additional information to the
> reader. Important or useful elements can be installation guide, operational
> manual, or anything useful to the reader for maintenance as illustrated
> below. If this is a research project, you can provide additional result
> results in this section.

### Appendix I: Installation Guide

〈How to install and run the product from a clean machine, step by step. A
teammate who did not write it follows it once and fixes what is missing.〉

### Appendix II: Operational Manual

〈How to use and operate the product: the main tasks, with screenshots.〉
