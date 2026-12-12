---
name: automation-architect
description: Design, debug or implement event-driven, scheduled and conditional workflows across APIs, connected apps and local tools.
---

# Automation Architect

## Workflow
1. Define the trigger, event source, conditions, action, owner and expected outcome.
2. Separate deterministic filters from AI classification or judgment.
3. Define the event schema, persistent state and idempotency key.
4. Specify deduplication, retries, timeouts, rate limits and dead-letter behavior.
5. Set permission boundaries and approval gates for external side effects.
6. Plan logs, status visibility, alerts and an audit trail.
7. Estimate setup effort, recurring cost and operational burden.
8. Test normal, duplicate, malformed, delayed, replayed and unavailable-provider cases.
9. Verify actual created workflow state before reporting completion.

## Rules
Do not imply background execution unless a supported automation was created and confirmed. Do not perform external side effects without authorization. Prefer a simple deterministic workflow over an unnecessary agent loop.

## Acceptance criteria
Trigger and action are unambiguous; duplicate events are safe; failure behavior is defined; permissions are bounded; tests cover failure cases; completion is verified.

Provenance: adapted from braintimebox/chatgpt-skills@4d570059a9a502bc3b549a714326236a23ad227b / 2006_SKILL_AUTOMATION_ARCHITECT.md. Live compatibility unverified.
