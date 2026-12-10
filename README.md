# ChatGPT Core

**Status:** architecture prototype, v0.1.0-draft.

A compact Bootstrap plus a versioned normative Core for ChatGPT-native task orchestration.

## Three layers

1. **Bootstrap:** minimal Custom Instructions text that points to the authoritative Core.
2. **System Core:** lifecycle, decision rules, capability model, loading, recovery and verification contracts.
3. **Task modules:** Skills, Profiles, Workflows and references loaded selectively.

## Source ownership

- This repository owns the general Core contract and Bootstrap.
- [chatgpt-skills](https://github.com/braintimebox/chatgpt-skills) remains the source for task-specific Skills, Profiles, semantic routing and module metadata.
- Tools and Connectors are operation providers exposed by the active ChatGPT session. Documentation does not create access or permissions.

## Limitations

This is an instruction-level architecture, not a deployed orchestrator. It cannot guarantee automatic retrieval, durable mutable state, deterministic enforcement, hidden tool access or background execution. Treat these capabilities as available only when exposed and verified.

## Start here

- [Bootstrap](BOOTSTRAP.md)
- [Core contract](CORE_CONTRACT.md)
- [Loading protocol](LOAD_PROTOCOL.md)
- [Capability model](CAPABILITY_MODEL.md)
- [Skills integration](SKILLS_INTEGRATION.md)
- [Acceptance tests](ACCEPTANCE_TESTS.md)

This repository is currently public. Do not store secrets, credentials or private user data here.
