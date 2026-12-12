# W03 — Kitchen recipe and task handoff

Inputs: requested dish/servings, available equipment and ingredient states, deadline, explicit output and authorization. Load 2011 and COMMON. For a default full recipe also load 3000; a different requested format overrides presentation, not culinary correctness.

2011 → locked RecipePlan with complete ingredients/quantities, ordered method, critical path/timing, doneness, safety, and shopping_items → kitchen-recipe-presentation v1.0.0 → 3000 default recipe and copy-ready shopping list. Do not recalculate quantities or replace the plan. Return detected inconsistency to 2011; preserve verified parts.

An explicit requested artifact uses the actual supported artifact method on that same plan. Verify the file's actual recipes, ingredients, steps and requested page/language constraints when observable. A title, cover or placeholder is not a recipe. If artifact generation fails, preserve the usable recipe and report the gap.

An explicit TickTick action requiring calculation loads 2012; 2011 passes deduplicated shopping_items to 2012 → approved task/checklist operation → verify actual task ID, project, item count and state. If the user already supplied the list, 2012 uses it directly without calling 2011. No external task or purchase merely because a recipe exists.

Acceptance: same plan throughout; quantities reconcile; safe method and realistic timing; requested artifact or task state actually verified. Missing required presentation/action is PARTIAL or BLOCKED as appropriate, not a claim of completed external work.
