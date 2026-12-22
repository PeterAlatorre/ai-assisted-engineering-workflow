# Serverless Orders

A .NET API accepts orders and delivers an asynchronous event to SQS. The acceptance criterion was that a saved order remains eligible for publication if the queue is unavailable, and duplicate delivery produces one projection entry.

- **Implementation** — DynamoDB saves the order and its outbox entry in one transaction. A publisher sends a stable event ID. The Lambda consumer handles partial batch failures and records the event conditionally. SQS is configured to send repeatedly failing messages to a dead-letter queue.
- **Review** — The integration switched from a conditional write to a transaction. A simultaneous write could trigger a transaction conflict, so the final PR includes bounded retries and tests for both successful creation and an existing order.
- **Verification** — GitHub Actions validated and built the SAM template, ran .NET tests against DynamoDB Local, and exercised the HTTP API. Local checks simulated duplicate events, publication failures, and repeated consumer failures. The case study has no live AWS redrive result.

[Implementation and review](https://github.com/PeterAlatorre/aws-serverless-orders-dotnet/pull/4) · [Passing CI run](https://github.com/PeterAlatorre/aws-serverless-orders-dotnet/actions/runs/51126421187)

## Example Product Owner handoff

Submit a synthetic order twice with the same idempotency key and payload. Expect the original order ID on replay and one saved order. The HTTP and local persistence checks passed. Live queue delivery and redrive still require a deployed environment if those behaviors are part of acceptance.
