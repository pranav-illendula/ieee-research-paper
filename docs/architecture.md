# Architecture

`SKILL.md` is the workflow controller. Detailed behavior is split across:

- `references/`: reusable IEEE, methodology, integrity, and validation rules
- `workflows/`: nine ordered stage instructions
- `templates/`: report and LaTeX output templates
- `schemas/`: machine-readable state and evidence definitions
- `scripts/`: optional local helper commands
- `research-output/project-name/`: default generated-output workspace structure

The `04-evidence/` package is the traceability boundary:

```text
source-catalog
  -> evidence-matrix
  -> claim-traceability
  -> paper section
  -> final paper
```
