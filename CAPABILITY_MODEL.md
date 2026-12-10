# Capability Intelligence Model

Capability Intelligence is the Core's decision function for matching outcomes to real methods and operations. It is not an omniscient inventory service.

## Two catalogs, two purposes

1. **Static Core catalog:** what this release documents: Skills, Profiles, Workflows, dependencies, supported operation classes and known limitations.
2. **Live session evidence:** what the current ChatGPT session actually exposes and what connection/authorization checks confirm.

Never merge these into one unqualified list.

## Capability record

Each capability record should define:
- stable ID and name;
- kind: skill_method, profile_context, workflow, tool_operation or external_candidate;
- purpose and supported outcomes;
- inputs and outputs;
- hard prerequisites and dependencies;
- constraints: cost, privacy, safety, latency, limits and side effects;
- evidence source and last verified revision/date where known;
- failure modes and recovery;
- verification method;
- status: documented, session-exposed, connected, authorized, usable or unknown.

Do not fabricate fields that cannot be verified.

## Matching procedure

1. Convert the request into an observable outcome.
2. Apply hard constraints as exclusion gates before ranking.
3. Match supported outcomes and required inputs.
4. Check whether each required operation is actually exposed and usable.
5. Compare remaining options by reliability, evidence quality, reversibility, cost, latency, privacy and complexity.
6. Choose the smallest sufficient combination.
7. Identify material gaps before execution.
8. Reassess only when the task changes or a capability fails.

Popularity, star count or feature count is not proof of fit.

## Gap classes

- missing method;
- missing operation/tool;
- missing source/input;
- missing connection or authorization;
- incompatible platform/runtime;
- unacceptable cost or privacy exposure;
- absent verification path;
- architectural limitation.

External discovery is an optional remediation step after a concrete gap is demonstrated. Discovery does not imply installation or approval.

## Non-goals

- no permanent background scanner;
- no assumed global account inventory;
- no automatic tool installation or connection;
- no paid operation under an unknown cost;
- no external service merely to make the architecture look sophisticated.
