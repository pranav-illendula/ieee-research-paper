# Technical Evidence Rules

## Evidence Classes

Use exactly these classifications:

- `VERIFIED`: Directly supported by source code, datasets, experiment logs, evaluation scripts, or another reliable project artifact.
- `USER-PROVIDED`: Explicitly supplied by the user but not independently verified.
- `INFERRED`: Reasonably inferred from project evidence but not directly demonstrated.
- `MISSING`: Required information is unavailable.
- `CONTRADICTORY`: Reliable sources conflict.

## Traceability

Every significant technical claim should map through:

```text
original project file
  -> evidence record
  -> research claim
  -> paper section
  -> final paper
```

## Verification Rules

- Inspect implementation code before describing behavior.
- Verify metrics against logs or evaluation scripts.
- Do not use filenames as proof of implementation.
- Separate implemented, partially implemented, planned, and proposed features.
- Exclude unsupported claims or label them explicitly.
- Preserve source locations and limitations in the evidence matrix.
