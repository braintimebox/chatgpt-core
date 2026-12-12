---
name: architecture-spec
description: Design or evaluate software/system architecture, components, interfaces, data flows, deployment, security boundaries, reliability and failure handling.
---

# Architecture & Technical Specification

## Workflow
1. Define the outcome, users/actors, operating environment and measurable success criteria.
2. Set scope and explicit exclusions. Separate requirements from implementation ideas.
3. Record assumptions, constraints and unknowns.
4. Identify components and assign one clear responsibility to each.
5. Map data flow, state ownership, interfaces, schemas and dependencies.
6. Define normal operation, failure modes, retries, recovery and degraded behavior.
7. Analyze security, privacy, permissions, cost, latency, scale and maintainability.
8. Compare viable options using consistent criteria. Avoid premature complexity.
9. Produce an implementation sequence with milestones and dependencies.
10. Define acceptance tests and operational observability.

## Required sections
Goal and scope; requirements and exclusions; architecture; component responsibilities; data/state flow; interfaces and dependencies; failure/recovery; security and permissions; cost/latency; implementation phases; acceptance criteria.

## Rules
Prefer the smallest architecture that satisfies requirements. Distinguish current capability from proposed capability. Do not hide manual steps or external dependencies.

## Acceptance criteria
Every component has a responsibility; dependencies and failure paths are explicit; assumptions are visible; requirements can be tested; the plan can be implemented incrementally.

Provenance: adapted from braintimebox/chatgpt-skills@d1d710d40f8aec5eaf2d1717c9cf2ac6ed878f8e / 2002_SKILL_ARCHITECTURE_SPEC.md. Live compatibility unverified.
