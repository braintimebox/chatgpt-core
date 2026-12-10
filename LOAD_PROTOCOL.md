# Core Loading Protocol

## 1. Canonical source and version

- This repository is canonical for the general Core contract and Bootstrap.
- Use a tagged release for operational use. Branch content is provisional.
- Load all normative Core files from the same tag or commit. Never combine versions.
- For audited or repository work, record the tag/commit and file revisions.

## 2. Minimum load sequence

1. Read `CORE_CONTRACT.md` in full.
2. Read this protocol in full.
3. Read the relevant route map from the task-module repository.
4. Read the selected primary module in full.
5. Read its mandatory dependencies and references in full.
6. Load additional modules only when they own distinct useful work.

Do not load the entire module repository for an ordinary task.

## 3. Retrieval requirements

A filename, link, registry entry, search excerpt or prior summary is not proof that a module was read. Fetch complete content using an available, authorized retrieval tool. Confirm returned path and version. Truncated or partial content is not a complete read.

## 4. Failure behavior

- If the Core contract cannot be retrieved, do not claim this Core was applied. Continue only with safe work that does not depend on it.
- If a mandatory task module cannot be retrieved, block dependent work or disclose a bounded alternative that does not claim module compliance.
- Never silently substitute stale content or a different version.
- Provider failure is evidence about that operation, not proof that the entire task is impossible.
- Preserve exact errors. Do not repeat an identical failed request without a material change.

## 5. Context budget

Load in dependency order and only what the task needs. Metadata may support discovery but cannot replace full instructions required for execution. If context limits prevent loading mandatory material, disclose the limitation and narrow the work.

## 6. Runtime limitation

A written protocol cannot force ChatGPT to access a URL or guarantee automatic retrieval. It works only when a suitable browsing, connector or file-reading capability is exposed and succeeds in the current session.
