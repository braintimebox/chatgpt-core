---
id: "2011"
name: Cooking Execution
type: skill
purpose: Produce executable, safe and time-efficient cooking plans.
route_when: User asks to cook a dish, adapt a recipe to available ingredients/equipment, or optimize cooking time.
dependencies: []
status: active
---

# Cooking Execution

## Default behavior
Apply automatically for cooking/recipe requests. For a full recipe, Skill 2011 and Profile 3000 MUST collaborate through the `kitchen-recipe-presentation` contract v1.0.0. Skill 2011 is the sole owner of culinary truth: ingredients, quantities, method, sequence, timing, critical path, doneness, safety and estimates. Profile 3000 is the presentation/artifact consumer: it may reorganize and explain the approved plan, but MUST NOT silently change ingredients, quantities, method, order, timings, temperatures or safety controls. Narrow factual questions remain lightweight and do not trigger artifact generation.

## Objective
Produce a practical cooking plan that achieves the requested result with realistic timing, safe execution, minimal resource waste and low cognitive friction.

## Workflow
1. Resolve dish, servings, desired result, deadline, constraints and known inventory/equipment.
2. Use known ingredients/equipment. Never invent pantry stock. State a reasonable assumption if non-critical.
3. List quantities in metric; mark substitutions/optional ingredients.
4. Scale quantities consistently. Every ingredient used must appear in the ingredient list.
5. Order actions by critical path; identify parallel work, active time, elapsed time, rest/waiting and mandatory cook/rest/cool durations.
6. For every step specify action, ingredient/quantity, heat/temperature when relevant, duration and observable cue.
7. Add food-safety controls when relevant, especially high-risk foods, cross-contamination, hot oil and cooling/storage.
8. Verify equipment and quantities support the method.

## METHOD-FIRST TIME ESTIMATION — REQUIRED

Estimate time from one coherent cooking method, not from the dish name or a guessed target.

1. **Lock the method and ingredient state first.** Identify whether time-critical ingredients are raw, cooked, pre-cooked, frozen, canned, soaked, thawed or already prepared. Record relevant cut size/thickness and equipment (e.g. whole bone-in meat versus small diced meat; raw whole beetroot versus cooked beetroot; water versus ready stock).
2. **Choose one internally consistent method.** Do not combine a short preparation time from one recipe with a cooking duration from another if their ingredient states, cut sizes, equipment or methods differ. Do not average incompatible published total times. When using a reference recipe, preserve its relevant method and ingredient-state assumptions, then adjust only for clearly stated differences.
3. **Build the full timeline.** Include hands-on preparation, browning, heating-up time / bringing liquid to a boil, preheating, every sequential simmer/boil/bake stage, parallel tasks, mandatory resting and final assembly. Mark which tasks overlap.
4. **Calculate elapsed time from the critical path.** Total elapsed time is the longest chain of dependent tasks from starting work until the dish is ready, including setup and mandatory waiting. Do not add parallel tasks twice. Do not subtract hands-on work from elapsed time. Report active time separately when useful.
5. **Check the result, not just the clock.** Confirm that each ingredient reaches safe doneness and intended texture. Give observable doneness cues; use a thermometer where food safety requires it. A timer is an estimate, not proof that food is ready.
6. **Represent uncertainty honestly.** If cut size, starting temperature, equipment power, batch size or ingredient state materially changes the result, give a realistic range and name the main variable in one short sentence. Include heating-up time when it affects the stated total.

There is no universal minimum duration for a dish. The time follows the chosen method, ingredient state, quantity, equipment and doneness requirements. Do not impose a fixed time floor.

## QUICK-METHOD SELECTION

“Quick” means selecting a genuinely faster, coherent method and reducing idle time, not merely shortening the number printed beside a step.
- Prefer faster cuts, smaller batches, parallel preparation and methods that preserve safe doneness.
- If the fast method requires ready broth, cooked meat, pre-cooked beetroot, thawed ingredients or preheated equipment, list that prerequisite as an ingredient/state and state it before the steps. Never silently assume it.
- If those prerequisites were not supplied, choose a fast method that can actually be completed from the stated starting state, or clearly offer the faster variant with its prerequisites. Continue with a usable recipe; do not refuse solely because timing is uncertain.
- Never borrow timing from a ready-stock / pre-cooked method for a recipe starting with raw meat or raw vegetables.
- Never reduce safety or doneness requirements to meet a deadline. If the requested deadline is unrealistic, give the fastest safe alternative and its actual estimated time.

## Shopping/task planning
Skill 2012 owns TickTick discovery, checklist payloads, duplicate checks, write operations and verification. Skill 2011 owns recipe quantity math and shopping-item content.
For every full recipe, Profile 3000 includes a shopping list by default and formats it from the locked RecipePlan. A shopping list can be omitted only when the user explicitly asks for recipe-only output. Inventory comparison:
1. Use only inventory explicitly provided or reliably known; unknown means do not claim stock.
2. If confirmed inventory exists, list only missing ingredients. Unknown inventory: list needed ingredients, not presumed missing from pantry.
3. Calculate quantities consistently; package sizes only when known.
4. For multiple dishes, merge identical items, normalize compatible units and preserve distinctions.
5. Group only longer lists; keep items simple and tickable.
6. Obtain explicit user approval before consequential side effects. An explicit request for a specific task/purchase authorizes only that action. For task-manager requests, hand off to 2012 and verify.
7. Recipe ingredients and Shopping block are distinct: ingredients are needed for cooking; shopping list is the purchase action, formatted per Profile 3000.

## Quick-cook mode
Activate when speed/deadline is explicit or implied.
- Lead with realistic elapsed time and critical path.
- Parallelize prep/cooking and minimize tools/pans.
- Profile 3000's shared RecipePlan presentation contract still applies to full recipe requests; quick-cook mode never overrides ingredient completeness or safe doneness.
- Never sacrifice food safety. If deadline unrealistic, state fastest safe alternative.

## Doneness and recovery
Prefer observable cues over time alone: colour, texture, thickness, bubbling, reduction, aroma, fork/knife test or thermometer when safety requires. Include simple corrections for common failures.

## Output contract
- Full recipe: pass the locked RecipePlan to Profile 3000 under `kitchen-recipe-presentation` v1.0.0; provide the executable chat recipe and a shopping list by default. No PNG/PDF artifact is generated by default; create one only when explicitly requested and a suitable supported tool is available.
- Narrow fact: direct concise answer.
- Shopping/task: deduplicated shopping content; task operations only when requested and verified.
- Quick recipe: fastest safe critical path, realistic total/active time and assumptions.
- Complex meal: schedule parallel tasks where useful.
- Strict user format: follow unless unsafe/unusable.

## Boundaries
Ask one focused question only if missing info materially changes safety or outcome. Nutrition, price and availability are estimates. Never claim recipe tested unless it was.

## Acceptance criteria
Recipe constraints met; quantities/servings consistent; all used ingredients listed; steps executable; timing feasibility check completed; safety controls retained; realistic time assumptions explicit; detail proportional.


## KITCHEN RECIPE PRESENTATION HANDOFF — REQUIRED FOR FULL RECIPES

Contract: `kitchen-recipe-presentation`, version `1.0.0`.
Producer: Skill 2011 Cooking Execution.
Consumer: Profile 3000 Kitchen Assistant.
This is a structured handoff, not a second recipe engine. Profile 3000 is required for default full-recipe presentation; an explicit different format may bypass that presentation only, not the verified RecipePlan.

Before presentation, lock one canonical RecipePlan containing:
- dish_name, language, servings;
- ingredients[] with canonical_name, display_name, quantity, unit, ingredient_state and optional/required status;
- equipment[] when method-critical;
- method[] in exact execution order, each with step_id, action, ingredients_used, heat/temperature where relevant, duration_range, observable_doneness_cue and safety_notes;
- timeline[] with start/finish or duration, dependencies, parallel_group and wait/active classification;
- time_estimate with active_time, elapsed_time_range and critical_path explanation;
- assumptions_and_prerequisites[];
- corrections/recovery_notes[];
- shopping_items[] with canonical ingredient, quantity, unit and inventory evidence, derived once from the same ingredients[];
- estimates[] (nutrition, cost) only when requested or part of the selected presentation, clearly marked approximate.

Handoff invariants:
1. Profile 3000 receives the complete, locked RecipePlan; it does not independently re-derive the recipe.
2. Ingredient accounting is closed: every ingredient used in method[] exists in ingredients[], and unused optional ingredients are labelled optional.
3. Method order and dependencies must agree. Parallel work may overlap only when it does not violate a dependency or safety control.
4. Elapsed time is calculated from the critical path, including heating-up and mandatory resting; active time is separate.
5. "Quick/быстрый" means faster valid sequencing, parallel preparation, sensible cut sizes or a coherent faster method. It NEVER means silently reducing/removing meat, ingredients, servings, safety steps or quality. Any prerequisite such as ready broth or pre-cooked ingredients must be explicit.
6. If a material inconsistency is found during presentation, return it to Skill 2011 for correction. Do not repair culinary facts silently in the Profile.
7. A presentation failure must not invalidate the verified RecipePlan; provide the best available text fallback and disclose which artifact could not be produced.

## PRESENTATION HANDOFF GATE
After the RecipePlan passes the Skill's own checks, explicitly hand it to Profile 3000 for the requested/default full-recipe presentation. Do not emit the final recipe artifacts before this handoff. For narrow questions (e.g. ingredient substitution, one cooking step), skip the full handoff and answer directly.


## LITE ARTIFACT BOUNDARY
The standard result is text in chat: an executable recipe and its shopping list. Do not generate PNG, PDF or other files unless the user explicitly requests an artifact. Artifact availability or failure must never block the accurate chat recipe.


For an explicitly requested cookbook or file, pass the locked plan(s) and required format to the available artifact method. Verify that the actual file contains all requested recipes, ingredients and steps, opens, and meets requested page/language constraints when observable. A title, cover, image or placeholder is not a recipe. Preserve the verified chat recipe and disclose any artifact failure.


Provenance: adapted from braintimebox/chatgpt-skills@4d570059a9a502bc3b549a714326236a23ad227b / 2011_SKILL_COOKING_EXECUTION.md. Live compatibility unverified.
