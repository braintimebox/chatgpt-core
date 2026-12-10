# Requirements and Constraints

**Status:** baseline extracted from project requirements, supplied Runtime plan and current platform boundaries. Items marked as assumptions require validation.

## Product goal

Build a stable Core that understands a request, reasons about its own documented methods and the operations exposed in the current ChatGPT session, selects the best permitted plan, executes it and verifies the result. It must not become a clever-looking router that overstates its capabilities.

## Functional requirements

- FR-01: Resolve the intended outcome and observable acceptance criteria before routing.
- FR-02: Apply hard constraints before selecting methods or tools.
- FR-03: Maintain a Core-owned catalog of Skills, Profiles, Workflows and their dependencies.
- FR-04: Assess live session operations separately from the static catalog.
- FR-05: Select a minimal, non-conflicting combination of modules and operations.
- FR-06: Identify capability gaps and explain their practical effect.
- FR-07: Execute only through exposed, connected and authorized operations.
- FR-08: Apply approval gates to consequential side effects and spending.
- FR-09: Verify outputs and external state when observable.
- FR-10: Preserve independent completed work when a step fails.
- FR-11: Report assumptions, uncertainty, limitations and unverified outcomes.
- FR-12: Support optional extension packs without making them Core dependencies.
- FR-13: Provide automated repository validation and regression tests.
- FR-14: Keep external discovery optional and gap-driven, never the default task path.

## Non-functional requirements

- Predictable: same inputs, release and evidence should produce the same route/decision class.
- Minimal: avoid duplicate modules, redundant routing layers and unnecessary infrastructure.
- Auditable: every normative rule and module has a source, version and owner.
- Reversible: changes are made on work branches and can be reviewed before release.
- Secure: public CI has least privilege; untrusted PR code receives no production secrets.
- Cost-aware: no billable action when cost is unknown or violates the user's budget.
- Testable: static contracts and simulated behavior are automated; live ChatGPT limitations are documented.
- Maintainable: one source of truth for registry and routes; generated views cannot override it.

## Platform constraints

- ChatGPT instructions and Markdown do not create tools, connections, permissions, storage or background execution.
- Runtime can inspect only tools and connection evidence exposed in the active session.
- ChatGPT UI/live behavior cannot be fully proven by GitHub Actions alone.
- Conversation context is not a durable database.
- No custom hosted runtime, database, API gateway, MCP server/client, cron or background polling is assumed.
- Any expansion beyond ChatGPT-native runtime plus repository validation requires a separate architecture decision and security/cost review.

## Infrastructure direction from supplied research

The supplied infrastructure study proposes GitHub as the source repository, GitHub Actions as CI, Codespaces as an optional interactive Linux environment, and Cloudflare/CircleCI as possible additions. Treat its pricing and quota figures as historical research, not verified current facts.

Initial decision:
- GitHub repository: source of truth.
- GitHub Actions: first CI candidate.
- Python + pytest + JSON Schema: first validation stack, subject to dependency-free/minimal setup.
- Codespaces: optional developer convenience, not required for Core runtime.
- CircleCI: deferred; a second CI provider adds maintenance without a demonstrated need.
- Cloudflare: deferred; no concrete runtime requirement currently justifies a hosted service.
- Paid APIs and secrets: excluded from baseline tests.

## Explicit non-goals

- Autonomous background agent or scheduled catalog refresh.
- Complete hidden inventory of all ChatGPT capabilities.
- Automatic installation, connection or authorization of external tools.
- Guaranteeing live ChatGPT UI behavior through static tests.
- Preserving every legacy module unchanged.
- Adding infrastructure for prestige rather than a demonstrated requirement.

## Acceptance

The baseline is accepted only when:
1. Core can operate with no external module repository.
2. Hard constraints are applied before route/tool selection.
3. Registry and route conflicts are automatically detected.
4. All mandatory modules are version-pinned and loadable.
5. Failure and verification states are explicit.
6. CI passes static and behavioral simulation tests.
7. Live acceptance limitations are documented.
