# IEEE Conference Research Paper Generator

A coding-agent skill for transforming an existing software, AI, ML, deep-learning, computer-vision, NLP, GenAI, data-science, or engineering repository into an evidence-backed IEEE conference research paper.

## Features

- Complete nine-stage and targeted research workflows
- Evidence classification and claim traceability
- Generic and target-conference IEEE conference formatting
- Author and conference metadata collection
- Literature review and IEEE numbered BibTeX citations
- Resumable project state
- Optional local inventory and validation scripts
- Original-repository preservation

## Scope

- IEEE conference papers only
- Generic IEEE conference formatting when no conference is specified
- Target-conference formatting instructions when provided
- Complete and targeted workflows
- Local and GitHub repositories
- Resumable project state and intermediate evidence

## Repository Layout

- `SKILL.md` - main workflow entry point
- `references/` - detailed writing, methodology, and integrity guidance
- `workflows/` - nine-stage implementation instructions
- `templates/` - paper, evidence, author, and LaTeX templates
- `scripts/` - optional inventory and validation helpers
- `schemas/` - machine-readable project and evidence structures
- `docs/` - installation and usage documentation
- `assets/` - reusable diagrams and figures
- `.github/` - repository community and automation files

Generated research output is never stored in this skill directory.


## Installation

Verify the current official Skills CLI documentation before relying on a single command. The expected command for this repository is:

**Install in the current project:**

```bash
npx skills add pranav-illendula/ieee-research-paper --skill ieee-research-paper -y
```

**Install globally (user-wide):**

```bash
npx skills add pranav-illendula/ieee-research-paper --skill ieee-research-paper -g -y
```

If the CLI requires a skill-specific path, use the verified path documented in `docs/installation.md` when that guide is available.

## Development

The implementation will proceed in reviewable phases. After each phase, changes will be inspected and tested before they are committed and pushed.

## Usage

Use the skill in complete mode:

```text
Analyze /path/to/project and create an IEEE conference research paper.
```

Use targeted mode:

```text
Map the methodology claims in /path/to/project to source evidence.
```

All generated files go inside `<source-repository>/ieee-research-paper/` (for example, `SATLAS-SR/ieee-research-paper/`). Source files outside that folder are preserved. Existing generated files are not overwritten without approval.
