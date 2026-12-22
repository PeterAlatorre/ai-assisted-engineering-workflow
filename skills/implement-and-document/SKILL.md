---
name: implement-and-document
description: Implement a scoped software change and document its behavior and verification. Use when a feature, fix, or integration needs a reproducible path from acceptance criteria to working code.
---

# Implement & Document

1. Translate the request into observable acceptance criteria. For each affected entry point, identify the input, expected result, and failure behavior. Verify the current implementation before changing it.
2. Preserve existing contracts where the request permits. For asynchronous or AI integrations, identify what is persisted before a remote call, what happens if it fails, and which effects may repeat. Use synthetic inputs for examples.
3. Make the smallest change that satisfies those criteria. Add a check for any regression the existing suite would miss. For model outputs, exercise the response contract and invalid output with a fixture.
4. Run the affected tests and update the documentation with reproducible commands and expected results. State where a dependency was simulated or where an environment was unavailable.

Summarize the behavior implemented, the checks run, and any remaining uncertainty. Point reviewers to the relevant code, commands, and evidence.
