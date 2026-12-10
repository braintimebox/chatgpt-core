# Loading and Runtime Protocol

## Canonical version

The Core repository owns the runtime and all Core modules. Operational use requires a tagged release. During development, record the exact branch and commit and treat it as provisional.

Never mix normative files or module revisions from different releases.

## Load sequence

1. Read `CORE_CONTRACT.md`, `CAPABILITY_MODEL.md` and this protocol from one revision.
2. Parse the internal module registry and route rules from that same revision.
3. Determine the task outcome and hard constraints before loading task modules.
4. Load the complete primary Skill, applicable Profile and mandatory dependencies.
5. Load a Workflow only if the task genuinely requires multi-step orchestration.
6. Inspect live tool availability only for operations required by the plan.
7. Record retrieval failures, truncation and unresolved dependencies.

A summary, filename, route match or registry record does not substitute for the full mandatory module.

## Request-time capability assessment

The runtime must not claim a complete inventory of all ChatGPT capabilities. It may inspect:
- capabilities declared in the Core registry;
- tools/actions actually exposed in the current session;
- provider connection or authorization status when the provider exposes a reliable check;
- task-specific constraints and user approvals.

Do not probe unrelated accounts or enumerate hidden capabilities. Do not infer price, permissions or connection state from a tool's name.

## Failure behavior

- Core contract unavailable: do not claim Core compliance.
- Mandatory module unavailable or truncated: stop dependent execution or clearly label a bounded alternative.
- Optional module unavailable: continue without it if acceptance criteria remain achievable.
- Tool absent: report that the operation is not exposed in this session; do not invent an integration.
- Provider disconnected or unauthorized: report the specific state and use only a distinct permitted alternative.
- Verification unavailable: report the result as unverified, not successful.
- Preserve independent completed work and never replay successful writes during recovery.

## Runtime limitation

Markdown cannot force ChatGPT to retrieve URLs, expose tools, connect accounts or run background work. The runtime operates only through capabilities actually available in the active ChatGPT session.
