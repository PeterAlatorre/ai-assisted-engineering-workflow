---
name: validate-and-hand-off
description: Verify a specific revision and prepare a Product Owner handoff with reproducible evidence. Use for release readiness, staging validation, or a request for product acceptance.
---

# Validate & Hand Off

1. Tie the verification to a PR and commit. Select scenarios from the acceptance criteria, including the primary user path and the failure or recovery behavior the change introduces.
2. For each check, record the environment, action, expected result, observed result, and evidence link. Distinguish fixtures, local services, CI, and managed cloud behavior. If the revision changes, rerun affected checks.
3. State which criteria are ready for product acceptance and which still depend on access, testing, or approval. Never infer product approval from CI status.
4. For the Product Owner, summarize what changed in user terms and include a specific action to try and the result to expect. Include technical details only when they affect the decision.

Use this concise format:

- **Change** — <user-visible result and PR>
- **Verified** — <environment, scenario, observed result, evidence>
- **Open** — <remaining checks or decisions>
- **Product Owner check** — <action, expected behavior, and requested decision>
