# Architecture Decisions

## ADR-001: Core is standalone

**Decision:** Core owns its runtime, registry, routes, Skills, Profiles, Workflows and tests. External repositories are optional extension sources only.

**Reason:** Core must remain operational if any external project disappears or changes.

**Rejected:** using `chatgpt-skills` as a runtime source of required modules.

## ADR-002: ChatGPT-native runtime first

**Decision:** first runtime target is instruction-level orchestration within ChatGPT. Repository code validates the specification; it does not pretend to control the ChatGPT product.

**Reason:** current deployment boundaries do not establish an approved external runtime, database, gateway or background service.

**Revisit when:** a concrete requirement cannot be met in ChatGPT-native execution and a separate deployment/security/cost decision is approved.

## ADR-003: Capability intelligence is request-time and evidence-bounded

**Decision:** inspect only relevant catalog entries and current-session operations for each task. Do not run background scans or claim a complete hidden inventory.

**Reason:** tool exposure, connection and authorization are session/provider facts, not static repository facts.

## ADR-004: One machine-readable routing authority

**Decision:** registry/routing JSON is authoritative; human-readable indexes are generated or non-normative.

**Reason:** duplicated route definitions drift and create silent conflicts.

## ADR-005: GitHub Actions first; other infrastructure deferred

**Decision:** start with GitHub Actions and a small Python validation suite. Codespaces is optional. Defer CircleCI and Cloudflare.

**Reason:** a second CI provider and hosted backend increase operational complexity without a demonstrated baseline requirement. Current quotas/pricing must be checked before implementation choices that depend on them.

## ADR-006: No mass migration of legacy modules

**Decision:** treat legacy Skills/Profiles as source material. Audit, normalize, test and selectively re-home them. Do not copy all modules unchanged.

**Reason:** preserving legacy conflicts would undermine the goal of a clean system designed around requirements and platform limits.
