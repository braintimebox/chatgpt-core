# W04 — Compound evidence and design handoffs

Use only when the explicit task requires both producer and consumer; load COMMON and only the selected methods.

Research-dependent decision: 2000 → relevant current evidence with provenance, uncertainty and unresolved facts → 2007 → comparison using the user's decision criteria, alternatives, trade-offs and recommendation. Primary outcome is the decision. Reuse verified evidence; do not launch duplicate research.

Architecture-dependent automation: 2002 → component responsibilities, interfaces, constraints, state and acceptance checks → 2006 → trigger/action design, idempotency, retries, side effects and failure tests. Primary outcome is the automation; creating an external automation requires a real supported operation and scoped approval.

If a task includes an independent input source or file, use only the selected capture/inspection helper and pass its actual evidence to the primary method. Do not make a new generic workflow mandatory merely because an input exists.

Acceptance: producer's concrete result is consumed, task-specific acceptance criteria are met, assumptions and unresolved dependencies are visible. If a necessary upstream output fails, repair it or block only dependent work; retain independent verified work.
