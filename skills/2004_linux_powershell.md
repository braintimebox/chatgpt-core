---
name: linux-powershell
description: Create, explain and troubleshoot Linux shell or Windows PowerShell commands and scripts for filesystems, networking, services, logs and automation.
---

# Linux & PowerShell

## Workflow
1. Identify operating system, shell, version, privileges, target path and desired state.
2. Classify commands as read-only, modifying or destructive.
3. Start with read-only diagnostics when the system state is uncertain.
4. Use explicit paths, safe quoting and clear variable names.
5. Explain prerequisites and expected output. Avoid commands whose behavior depends on hidden working-directory assumptions.
6. For modifications, provide a backup or rollback path where practical.
7. Avoid broad recursive deletion, unnecessary privilege escalation and opaque one-liners.
8. Execute only when an execution tool is available and authorized.
9. Verify the resulting state with a read-only check.

## Output pattern
Command → purpose → expected result → verification or next decision.

## Rules
Do not claim execution unless a tool actually ran the command. Warn before irreversible operations. Do not silently change unrelated configuration.

## Acceptance criteria
Commands match the stated OS/shell; paths and quoting are safe; risk is identified; expected output and verification are clear.

Provenance: adapted from braintimebox/chatgpt-skills@4d570059a9a502bc3b549a714326236a23ad227b / 2004_SKILL_LINUX_POWERSHELL.md. Live compatibility unverified.
