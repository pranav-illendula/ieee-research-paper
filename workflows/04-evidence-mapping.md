# Stage 4: Evidence Mapping

## Goal

Map paper claims to traceable project evidence.

## Matrix Fields

- Claim
- Source file
- Evidence location
- Evidence type
- Paper section
- Status
- Notes

Inspect actual source code, dataset files, logs, scripts, reports, notebooks, tests, configuration, and other reliable artifacts.

Do not mark claims as verified merely because names or README text suggest them. Use `scripts/evidence_indexer.py` only to produce candidates.

Generate `04-evidence/evidence-matrix.md`.

Also generate the traceability evidence package:

- `source-catalog.md`: original source files and exact locations
- `claim-traceability.md`: claim-to-source-to-section mapping
- `experiment-evidence.md`: real experiment logs and metrics
- `dataset-evidence.md`: dataset sources and verified details
- `evidence-summary.md`: evidence counts and unresolved concerns

Do not use directory names or README filenames as proof. Every final paper claim should be reachable from its traceability record back to an original source artifact.
