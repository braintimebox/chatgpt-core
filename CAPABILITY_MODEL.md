# Capability Model

A capability is not a promise that an operation can be performed. Evaluate the requested operation against evidence from the current session.

| Dimension | Meaning | Evidence |
|---|---|---|
| Declared | A module/document describes the capability | Source text or registry |
| Exposed | ChatGPT session provides a matching tool/action | Current tool discovery or visible UI |
| Connected | Provider account connection is active | Provider status/response |
| Authorized | Current identity may perform the operation | Provider permission/result |
| Approved | User approved a consequential operation | Explicit user instruction/approval |
| Verified | Resulting state was inspected and meets acceptance criteria | Read-back, artifact inspection or authoritative result |

## Decision rules

- Never infer one dimension from another.
- Tool discovery does not grant user authorization.
- A module cannot install, expose or connect a tool.
- Public website reachability does not imply write permission.
- A successful write response does not by itself prove the intended state; read it back when possible.
- Report unknown states as unknown.
- Prefer the smallest operation set that meets acceptance criteria.
