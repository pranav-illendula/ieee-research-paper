---
name: ieee-research-paper
description: Analyze a local or GitHub software project and produce an evidence-backed IEEE conference research paper. Use for repository analysis, conference paper scaffolding, claim traceability, literature review, LaTeX writing, validation, and resumable paper workflows.
---

# IEEE Conference Research Paper Generator

## Purpose

Analyze the actual project repository and create a technically accurate IEEE conference paper. Support complete research workflows and targeted assistance. Support IEEE conference papers only, never journal-specific workflows.

## Core Rules

- Never fabricate implementation details, authors, affiliations, datasets, experiments, metrics, results, citations, DOI values, or novel contributions.
- Use evidence classifications: `VERIFIED`, `USER-PROVIDED`, `INFERRED`, `MISSING`, and `CONTRADICTORY`.
- Source code is primary evidence. A README, filename, or repository name is not proof of behavior or performance.
- Preserve source files. Store all generated research artifacts inside the analyzed repository at `<repository-root>/ieee-research-paper/`. Do not write generated artifacts elsewhere unless the user explicitly requests another location.
- Ask before overwriting existing generated output.
- Never execute arbitrary project scripts or install project dependencies without permission.
- Never upload source code or private files to external services without explicit approval.
- Treat target-conference instructions as authoritative. When none is provided, identify the output as a generic IEEE conference format.
- A successful LaTeX build does not guarantee technical or research quality.

## External Research and Browser Capabilities

- Use available web or browser capabilities when official IEEE conference templates, target-conference instructions, scholarly sources, publication metadata, or DOI information must be verified.
- Prefer official IEEE or conference sources for formatting requirements and publication metadata. Prefer peer-reviewed bibliographic databases for literature verification.
- Ask for approval before using an external browser or literature service if the interaction may transmit project names, repository details, source code, or other private project information.
- Do not upload source-code files or private repository content to external services.
- If browser or external-web access is unavailable, state which sources could not be verified, continue only with locally available evidence, and mark unresolved bibliography or formatting items explicitly.
- Never claim that an official template or citation was verified unless the verification source was actually available and checked.

## Operating Modes

### Complete Research Workflow

Execute stages 1 through 9 in order. Stop at each approval checkpoint and preserve intermediate results in the generated project-state file.

### Targeted Research Assistance

Handle only the requested task, but apply the same evidence, traceability, privacy, citation, and anti-fabrication rules.

## Workflow

1. **Repository Analysis** - Inspect structure, documentation, code, architecture, data, experiments, configuration, tests, and deployment evidence.
2. **Paper Scaffold** - Create a project-adapted IEEE conference outline and, when appropriate, an initial LaTeX scaffold.
3. **Author and Conference Information** - Collect author, affiliation, conference, formatting, page-limit, blind-review, and output-format information immediately after the scaffold.
4. **Evidence Mapping** - Map each technical claim to a source file and location.
5. **Gap Analysis** - Classify critical, important, and optional gaps and offer the user ways to resolve or proceed around them.
6. **Literature Review** - Research and verify genuine scholarly sources, then generate an IEEE-style BibTeX bibliography.
7. **Research Writing** - Write each evidence-supported section with formal, concise academic language.
8. **Paper Validation** - Validate technical claims, citations, writing, formatting, LaTeX build, and research integrity.
9. **Final Presentation** - Present final PDF/source/figures/report and request approval before replacing any existing output.

Detailed instructions live in `workflows/` and `references/`. Use the matching workflow before each stage.

## Required Project State

Store state in the generated output directory using `schemas/project-state.schema.json` as the validation model.

Track:
- Project name and source location
- Current and completed stages
- Required approvals
- Author and conference confirmation
- Evidence and literature completion
- Outstanding gaps
- Workflow version
- Timestamp

Revalidate earlier evidence if source files change. Resume from the last incomplete stage without repeating completed work unnecessarily.

## Claim Traceability

In the `04-evidence/` stage, maintain:

- `evidence-matrix.md`
- `source-catalog.md`
- `claim-traceability.md`
- `experiment-evidence.md`
- `dataset-evidence.md`
- `evidence-summary.md`

Every significant technical claim must connect to an original source file and exact location. A claim with no direct evidence must be classified or excluded rather than silently promoted to verified.

## Output Directory

For a repository namesd as `source-repo`, create and use this fixed output directory:

```text
source-repo/
└── ieee-research-paper/
```

All generated reports, evidence files, scripts, state, LaTeX, figures, and final deliverables belong under that folder. Do not modify original project files outside it. If the folder already exists, inspect and preserve its contents; ask before replacing or overwriting any existing generated files.

Create the following structure inside `<repository-root>/ieee-research-paper/`:

```text
ieee-research-paper/
├── 01-analysis/
├── 02-scaffold/
├── 03-author-details/
├── 04-evidence/
├── 05-gap-analysis/
├── 06-literature/
├── 07-draft/
├── 08-validation/
└── 09-final/
```

The skill's own installed files and templates must remain separate from this project output folder.

## Stage Completion

Before advancing a stage:
- Inspect the generated files.
- Verify links and report claims against available evidence.
- Record unresolved issues.
- Ask for approval at the stage's required checkpoint.
- Preserve intermediate files for resume and audit.

## Security

- Exclude secrets and environment files from evidence reports.
- Warn before external literature or publication services may receive queries or project information.
- Do not present a project as free of plagiarism or publication-ready based solely on local checks.
