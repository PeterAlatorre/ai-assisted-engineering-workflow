# Ticket Triage

A C# REST API uses Claude on Amazon Bedrock to suggest a category and priority for fictional support tickets and stores results in SQL Server.

- **Implementation** — A versioned set of eight synthetic tickets exercises the classification endpoint and records expected and actual labels, classifier source, and latency. Telemetry records attempts, duration, and outcomes using fixed labels. The classification log includes a trace ID and excludes ticket content and prompts.
- **Review** — The evaluation initially accepted any nonempty source label. A regression check now rejects a Demo response when the API reports Bedrock, even if the predicted labels match.
- **Verification** — Python fixtures, stubbed Bedrock contract checks, and the running local API passed. The Demo baseline was seven of eight correct for category and seven of eight for priority. That baseline describes the deterministic Demo classifier. A separate earlier AWS CloudShell smoke test verified the Bedrock and SQL Server integration with synthetic tickets.

[Evaluation PR](https://github.com/PeterAlatorre/aws-ticket-triage/pull/2) · [Telemetry PR](https://github.com/PeterAlatorre/aws-ticket-triage/pull/4) · [AWS smoke test record](https://github.com/PeterAlatorre/aws-ticket-triage#run-claude-on-bedrock)

## Example Product Owner handoff

Create a fictional billing ticket and request a classification. Expect a supported category, a priority, and a short reason. Review classifications on the synthetic cases before deciding whether the suggestions are useful in the intended workflow. The small fixture set is a regression check and leaves model quality on a representative dataset open.
