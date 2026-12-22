---
name: review-a-pull-request
description: Review a pull request against its requirements and existing contracts. Use when inspecting a proposed change, investigating failing checks, or verifying a correction before merge.
---

# Review a Pull Request

1. Record the repository, base branch, and head commit. Read the request and the diff, then trace affected behavior through the normal entry points and existing tests.
2. Prioritize changes that alter data, external contracts, or fallback behavior. Check concrete failure paths such as duplicate deliveries, unexpected model responses, and provider timeouts. When a result is attributed to a provider, verify the source matches the actual response.
3. Report each confirmed finding with its impact, triggering conditions, and file location. Distinguish a reproduction from a risk inferred from the implementation. If asked to fix a finding, add a focused regression check when existing tests would miss it.
4. Recheck results against the final head commit. Mark checks as passed, failed, skipped, or pending based on what ran. Follow the repository's review and merge process.

Lead with findings in severity order. If there are none, say so and describe any remaining coverage gaps.
