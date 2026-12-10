# System Architecture

**Status:** target architecture draft.

## 1. Runtime context

The primary runtime is ChatGPT-native instruction orchestration. GitHub stores versioned source and validation code. CI validates repository artifacts. Neither GitHub nor CI is the live task runtime.

## 2. Logical components

```text
User request
    |
    v
Request Interpreter
    |  outcome, inputs, deliverable
    v
Constraint Resolver
    |  hard gates, preferences, approval boundary
    v
Module Planner <---- Core Module Registry
    |                 Skills / Profiles / Workflows
    v
Capability Assessor <---- Current-session tool evidence
    |                     connection / authorization evidence
    v
Execution Plan
    |  dependencies, risks, stop conditions, verification
    v
Approval Gate
    |
    v
Operation Executor
    |
    v
Result Verifier
    |
    v
Reporter
    |
    +---- gap record / improvement proposal (no auto-install)
```

## 3. Component responsibilities

### Request Interpreter
Normalizes intent into outcome, deliverable, source inputs and acceptance criteria. It must preserve relevant constraints from the conversation.

### Constraint Resolver
Applies hard constraints before selecting capabilities. Hard constraints are exclusion gates, not weighted preferences. Conflicts are surfaced rather than silently reconciled.

### Module Planner
Reads the single authoritative registry. Selects one primary Skill, relevant Profiles and only necessary Workflows/supporting Skills. It rejects duplicate ownership, incompatible modules and unresolved route ambiguity.

### Capability Assessor
Compares required operations with live session evidence. It does not treat the repository registry as a live tool inventory. It records unknown states as unknown.

### Execution Planner
Builds an ordered plan with inputs/outputs, dependencies, cost, side effects, approval requirements, stop conditions and verification method.

### Approval Gate
Blocks consequential actions until the required explicit approval is present. Approval is scoped to the exact action and does not imply provider authorization.

### Operation Executor
Uses only operations actually exposed and authorized in the current ChatGPT session. It preserves exact errors and avoids replaying successful writes.

### Result Verifier
Checks artifacts, returned state or read-back evidence against acceptance criteria. If no verification path exists, reports unverified.

### Reporter
Returns outcome, evidence, assumptions, limitations, partial work and next step. It never inflates status.

## 4. Data and state

- Normative rules: Markdown contracts in this repository.
- Module metadata and route rules: JSON registry files.
- Module content: versioned Markdown files in `skills/`, `profiles/`, `workflows/`.
- CI fixtures: `tests/fixtures/`.
- Live operation state: only what current-session tools expose.
- Conversation task state: current conversation; not guaranteed durable.
- Release provenance: Git commit and tag.

No separate mutable database is required for the baseline.

## 5. Interfaces

- Bootstrap -> Core contract and load protocol.
- Runtime -> registry: resolve module IDs, dependencies, route precedence and conflicts.
- Runtime -> module: load complete version-pinned Markdown.
- Planner -> capability assessor: required operation contract.
- Assessor -> ChatGPT session: inspect exposed tool schemas and relevant provider status.
- Executor -> operation provider: exact exposed action and schema.
- Verifier -> artifact/state: read-back or inspect output.
- CI -> repository: validate structure, schemas, dependencies, routes and regression fixtures.

## 6. Failure and recovery

- Missing module: block dependent work, continue independent tasks.
- Ambiguous route: do not guess; fail validation and use a safe Core-only path only if valid.
- Missing tool: report exact missing operation; do not invent a substitute.
- Provider error: classify auth, permission, rate limit, transient, invalid input or unsupported operation; retry only when justified.
- Partial execution: preserve successful results; resume only failed/dependent steps.
- Verification unavailable: mark unverified.
- Mixed release versions: reject.
- CI failure: do not release; retain branch for correction.

## 7. Security, privacy and cost

- Public CI uses read-only or minimum permissions; no secrets for untrusted PR execution.
- No credentials or private user data in repository fixtures.
- Paid providers are excluded from baseline automated tests.
- Unknown cost is treated as disallowed under a free-only constraint.
- External candidates are untrusted until reviewed; static review is not security certification.

## 8. Scale and maintenance

The architecture scales by adding well-contracted modules, not by adding more routing layers. Keep one registry, one route authority, one runtime contract and a bounded test suite. Revisit infrastructure only when measured CI limits, repository size or runtime requirements justify it.
