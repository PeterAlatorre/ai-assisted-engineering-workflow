# AI-Assisted Engineering Workflow

Three reusable skills for delivering software with Claude Code, OpenAI Codex, or GitHub Copilot. The workflow starts with an acceptance criterion and ends with a reviewed change, recorded test results, and a specific handoff to the Product Owner.

## Skills

| Skill | Use it when | Output |
| --- | --- | --- |
| [Implement & Document](skills/implement-and-document/SKILL.md) | A change needs code and instructions someone else can reproduce | Implementation, focused verification, and updated documentation |
| [Review a Pull Request](skills/review-a-pull-request/SKILL.md) | A PR needs an evidence-based review | Findings ordered by impact, fixes when requested, and residual risk |
| [Validate & Hand Off](skills/validate-and-hand-off/SKILL.md) | A change needs release evidence or product acceptance | Test results tied to the reviewed commit and a Product Owner handoff |

Open the corresponding `SKILL.md` when starting a task. The instructions work as prompts or can be added to an assistant's local skills directory. The repositories below contain the code, PR history, and verification evidence.

## Case studies

- [Serverless Orders](examples/orders.md) demonstrates a durable order event, idempotent processing, and verification of retries and queue settings.
- [Ticket Triage](examples/ticket-triage.md) demonstrates a Claude-on-Bedrock integration, a reproducible evaluation, and privacy-conscious operational metrics.

The case studies use public repositories and synthetic fixtures. The Product Owner handoffs are examples.

## Practice exercise

- [Review a shipping-threshold change](examples/practice-exercise.md) is a local, under-15-minute walkthrough of implementation, PR review, and Product Owner handoff using a synthetic Python example.
