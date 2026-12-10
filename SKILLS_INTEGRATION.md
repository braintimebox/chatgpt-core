# Internal Module Architecture

This file defines how Core-owned modules work together. It has no dependency on another repository.

## Ownership

- Core owns the normative runtime and module contracts.
- `skills/` contains task methods.
- `profiles/` contains domain context and output constraints.
- `workflows/` contains explicit multi-stage orchestration.
- `registry/` is the machine-readable source of truth for module metadata and route rules.
- `tests/` validates schemas, dependencies, route conflicts and behavioral scenarios.

## Module contract

Every module must declare:
- unique ID, name, version and type;
- purpose and activation conditions;
- required inputs and produced outputs;
- dependencies and conflicts;
- constraints and side-effect boundaries;
- procedure;
- failure/recovery behavior;
- acceptance criteria;
- provenance and change history.

A module that cannot meet this contract is either redesigned, demoted to a reference, merged into its true owner or removed. Do not preserve a module merely because it already exists.

## Routing authority

There must be one authoritative machine-readable route definition. Human-readable route indexes are generated from it or explicitly marked non-normative. Conflicting route rules are a validation failure.

## Optional extensions

External collections, including the separate `chatgpt-skills` repository, may be evaluated as optional extension sources. Core must never fetch them to satisfy a mandatory runtime dependency.
