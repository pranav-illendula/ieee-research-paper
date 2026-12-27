# Stage 8: Paper Validation

## Goal

Detect technical, citation, writing, formatting, build, and integrity issues before final presentation.

## Validation Areas

### Technical

- Verify implementation claims.
- Check metrics and datasets.
- Check model, algorithm, and architecture descriptions.
- Detect implemented versus planned feature confusion.

### Citations

- Every citation exists.
- Metadata is complete and correct.
- Citations support associated claims.
- No uncited or missing bibliography entries.
- IEEE numbered citation formatting is consistent.

### Writing

- Academic tone
- Clarity and repetition
- Abstract consistency
- Conclusions supported by results

### Formatting

- Official or generic IEEE conference template
- Title and author block
- Section numbering
- Figures and tables
- Page limits
- Double-blind requirements

### Build

- Compile when LaTeX tools are available.
- Detect missing references and figures.
- Record compilation limitations.

### Research Integrity

- Unsupported claims
- Invented or unverifiable references
- Plagiarism risks
- No unsupported publication-readiness claims

Generate `08-validation/validation-report.md` with passed checks, warnings, and unresolved issues.

Use `references/quality-checklist.md` as the validation checklist. Report passed checks separately from unresolved warnings.
