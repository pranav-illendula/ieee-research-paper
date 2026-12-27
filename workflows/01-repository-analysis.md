# Stage 1: Repository Analysis

## Goal

Understand the project through implementation evidence before drafting any paper text.

## Inputs

- Local repository path or accessible GitHub repository
- Optional README or existing technical report
- Optional target conference or output preferences

## Process

1. Inspect repository structure and relevant source files.
2. Exclude `.git`, dependencies, virtual environments, build output, caches, and secrets.
3. Identify project type, problem, architecture, technologies, algorithms, data, experiments, tests, and deployment.
4. Read source code before using documentation as proof.
5. Use `scripts/repository_inventory.py` only as a helper; review its output manually.
6. Generate `01-analysis/repository-analysis.md` in the selected research output directory.

## Analysis Requirements

Report:

1. Project overview
2. Problem addressed
3. Existing solution
4. Technical architecture
5. Technologies and frameworks
6. Important modules
7. Algorithms and methodologies
8. Experimental evidence
9. Potential research contributions
10. Limitations and uncertainties

For each description, distinguish `VERIFIED`, `USER-PROVIDED`, `INFERRED`, `MISSING`, or `CONTRADICTORY`.

Do not assume the project is ML-based. Omit irrelevant sections and do not execute project code.

## Approval Checkpoint

Present the repository analysis and ask for approval before creating the scaffold. If the repository changed, reanalyze affected files.
