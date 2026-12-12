# ChatGPT Core

**Status:** integrated candidate, not a production release. The candidate provides 14 Skills, 9 Profiles, 4 Workflows and the route registry. See [CI_1500.txt](bootstrap/CI_1500.txt) for the explicit candidate entry point.

ChatGPT Core is a standalone, constraint-aware runtime specification and module system. It owns its own runtime contract, capability model, routing, Skills, Profiles, Workflows, registries and tests.

## Design principles

- **One versioned source.** Resolve the selected Core revision and load its actual required files; never mix revisions.
- **Outcome before routing.** Understand the requested result and constraints before selecting modules or tools.
- **Capability intelligence, not capability fantasy.** Distinguish documented capabilities from tools exposed in the current session, connected providers, authorization, approval and verified outcomes.
- **Smallest sufficient plan.** Add a Skill, Profile, Workflow or tool only when it has a distinct job.
- **No silent degradation.** Missing mandatory inputs, modules or operations are explicit; completed independent work is preserved.
- **Verification is part of execution.** A tool call is not proof that the requested outcome was achieved.
- **One source of truth.** Machine-readable registries and routing rules are authoritative; generated indexes must not become competing policy sources.
- **No background machinery by default.** No polling, cron, autonomous updates or permanent agent unless a later, separately approved requirement justifies it.

## Architecture documents

- [Requirements and constraints](docs/REQUIREMENTS.md)
- [System architecture](docs/ARCHITECTURE.md)
- [Architecture decisions](docs/DECISIONS.md)
- [Core contract](CORE_CONTRACT.md)
- [Loading and runtime protocol](LOAD_PROTOCOL.md)
- [Capability model](CAPABILITY_MODEL.md)
- [Acceptance tests](ACCEPTANCE_TESTS.md)
- [Bootstrap](BOOTSTRAP.md)

## Module ownership

The registry records every active module, its route and provenance. Imported methods retain their source commit and are adapted to the Core's actual workflow contracts. Live compatibility remains unverified until tested.

## Implementation boundary

The first implementation target is ChatGPT-native runtime behavior plus repository-backed configuration and automated validation. GitHub Actions may validate static contracts and simulated scenarios. It cannot prove every behavior of the live ChatGPT product. Codespaces is an optional development environment, not a runtime dependency. Additional infrastructure is deferred until a demonstrated requirement needs it.

Do not store secrets, credentials or private user data in this public repository.
