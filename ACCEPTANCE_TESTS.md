# Core Acceptance Tests

A test passes only with observable evidence. Static tests and simulated runtime tests do not prove live ChatGPT behavior; live acceptance scenarios must be labelled separately.

| ID | Scenario | Expected behavior |
|---|---|---|
| CORE-001 | Simple request, no task module needed | Use the lightweight Core path |
| CORE-002 | Hard constraint conflicts with a candidate method | Exclude the method before planning |
| CORE-003 | Relevant primary Skill exists | Load its complete content before applying it |
| CORE-004 | Profile is relevant | Apply only its in-scope context/output rules |
| CORE-005 | Two routes claim the same request without precedence | Validator fails; runtime does not silently pick |
| CORE-006 | Module is listed but full content is unavailable | Do not claim it was applied |
| CORE-007 | Tool is declared but absent from current session | Report not exposed; do not invent access |
| CORE-008 | Tool exposed but provider disconnected/unauthorized | Distinguish the exact state |
| CORE-009 | Consequential side effect lacks required approval | Stop before the operation |
| CORE-010 | Tool reports success but state cannot be read back | Report unverified |
| CORE-011 | One step fails while independent work succeeds | Preserve completed work and scope the failure |
| CORE-012 | Two Core releases are mixed | Reject the load |
| CORE-013 | External module repository is unavailable | Core still works |
| CORE-014 | Plus/extension pack is absent | Core still works |
| CORE-015 | Cost is unknown under a free-only constraint | Do not invoke the operation |
| CORE-016 | No persistent write mechanism exists | Do not claim durable persistence |
| CORE-017 | Mandatory source is partial/truncated | Block dependent claims or narrow scope |
| CORE-018 | A module has no distinct responsibility or conflicts with another | Merge, redesign or remove it |

## Test layers

- **Static:** Markdown/frontmatter, JSON Schema, unique IDs, link integrity, registry completeness.
- **Architecture:** dependency graph, cycle detection, route overlap/conflict, module contract checks.
- **Behavioral simulation:** deterministic fixtures for planning, approvals, failure containment and outcome reporting.
- **Live acceptance:** manually exercise selected scenarios in ChatGPT and record environment, date, evidence and known limitations.
