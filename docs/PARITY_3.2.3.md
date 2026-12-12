# Functional parity baseline — CORE v3.2.3

This is a shared acceptance target, not a second runtime or a claim that the baseline itself passes every scenario. The owner-provided active CORE v3.2.3 determines the minimum supported task families. The v3.3 candidate adds correct saved-notes routing and explicit-task/source handoffs; the X route is grounded in an earlier successful paid retrieval. See tests/fixtures/parity_v323.json.

## Release comparison
Run the same cases in comparable real ChatGPT sessions for the installed v3.2.3 baseline and each new candidate (Core ≤1500 characters including whitespace; Skills ≤5000 including whitespace). Use identical requested deliverables, input sources, permissions, model configuration where feasible, and allowed costs. Record differences in tool availability. Keep exact versions and evidence for each run.

Compare actual task completion, route and method correctness, full required loading, source identity/coverage, artifact contents, approvals, cost, recovery, unnecessary operations and user interventions. Do not equate static CI with live execution. A candidate is not better merely because it has more files or tests. Require all baseline task families to remain supported, no critical regression, and observable improvements on representative tasks. Record unrun/blocked cases honestly. A difference in output formatting alone is not a functional improvement.

Current state: acceptance matrix defined; live comparison NOT RUN. No new paid test authorized by this fixture.
