# Stage 2: Paper Scaffold

## Goal

Create a project-adapted conference-paper outline without inventing unavailable content.

## Process

1. Use the repository analysis and project type.
2. Adapt the generic IEEE conference structure:
   - Title
   - Author details
   - Abstract
   - Index terms
   - Introduction
   - Related work
   - Architecture or system design
   - Methodology
   - Implementation
   - Experimental setup
   - Results and discussion
   - Conclusion and future work
   - Acknowledgment
   - References
3. Remove sections unsupported by the project or domain.
4. Mark which sections are verified, expected, missing, or not applicable.
5. Generate `02-scaffold/paper-outline.md`.
6. Create an initial LaTeX scaffold only when it is appropriate for the target format.

## Rules

- Do not force ML sections into software-engineering projects.
- Do not include results sections with invented experiments.
- Do not claim novelty until evidence and literature review support it.
- Adapt heading names and subsections to the actual system.
- Keep placeholders visibly labeled and never present them as facts.

## Approval Checkpoint

Present the outline and ask for approval or revisions before author and conference collection.
