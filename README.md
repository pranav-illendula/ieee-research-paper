# IEEE Conference Research Paper Generator

A coding-agent skill for transforming an existing software, AI, ML, deep-learning, computer-vision, NLP, GenAI, data-science, or engineering repository into an evidence-backed IEEE conference research paper.

> Status: Repository setup in progress. Detailed workflows and automation will be added incrementally.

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

```bash
npx skills add pranav-illendula/ieee-research-paper
```

If the CLI requires a skill-specific path, use the verified path documented in `docs/installation.md` when that guide is available.

## Development

The implementation will proceed in reviewable phases. After each phase, changes will be inspected and tested before they are committed and pushed.
