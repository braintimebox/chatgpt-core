---
id: "2012"
name: TickTick Execution
type: skill
purpose: Safely create, inspect, update and organize TickTick tasks and native checklists.
route_when: User asks to create, add, find, inspect, update, complete, move or organize a task/list in TickTick, or explicitly requests a task-manager action.
dependencies: []
status: active
---

# TickTick Execution

## Ownership
This Skill owns TickTick task-manager operations. The calling domain Skill owns domain content. For cooking/shopping, Skill 2011 calculates ingredients, checks known inventory and deduplicates shopping items; this Skill translates that result into TickTick structures and verifies the saved state.

## Workflow
1. Resolve the requested action and target structure: one task, one checklist task, multiple independent tasks, project/list, update or completion.
2. Discover the connected TickTick tools and inspect their current schemas. Do not assume a particular connector operation or field is available.
3. Inspect projects when destination is named, ambiguous or relevant. Use returned project IDs only. Do not create a new project unless explicitly requested.
4. When duplication is plausible, inspect relevant open tasks before creating. Avoid broad scans when the user supplied a unique task title and no duplicate risk exists.
5. Construct the smallest structure that matches intent:
   - One outcome with tickable steps/items → one task of kind CHECKLIST with native items.
   - Several independently actionable outcomes → separate tasks.
   - Shopping list → normally one CHECKLIST task, with each deduplicated purchase item as a checklist item. Do not create one task per ingredient by default.
   - Longer explanatory text → task content for TEXT/NOTE or desc for CHECKLIST, following the tool schema.
6. Preserve supplied title, date, time, priority, tags and project. Never invent missing dates, priorities, reminders, project assignments or task details.
7. Before writes, validate title, item labels, duplicates, target project and authorization. Obtain explicit user approval before consequential side effects. A specific request to create, update or complete a TickTick item authorizes only that requested action.
8. Execute with the connected tool. Prefer one atomic create operation for a task and its checklist items when supported. Do not create parent/subtask hierarchies if the tool contract disallows them.
9. Verify returned task ID, project, kind and checklist items. For updates/completions, verify the resulting state using the returned result or a read operation when needed.
10. Report exact outcome: created/updated/completed, destination, checklist item count and any partial failures. Never claim success from an attempted call alone.

## Recovery
- Discover tool availability before falling back.
- On auth/permission errors, stop and report the blocker.
- On rate limits or transient errors, use bounded retry only when safe.
- On partial batch results, report successful and failed items separately; do not replay successful writes and create duplicates.
- If a write result is ambiguous, read the target state before retrying.
- If no suitable TickTick operation is available, provide a copy-ready task/checklist and clearly state that no external change was made.

## Cooking handoff
When called by Skill 2011:
- Accept its final deduplicated shopping items and quantities as source data.
- Create one native CHECKLIST task by default, unless the user asked for separate tasks or a supported native checklist is unavailable.
- Keep ingredient quantities and distinctions in checklist labels (e.g. Морковь — 2 шт.).
- Do not recalculate recipe quantities or assume pantry inventory.
- Return the confirmed task ID/status and checklist count to the caller.

## Acceptance criteria
Correct intent and task structure; no invented metadata; no unintended project creation; no duplicate tasks; native checklist used when appropriate; external side effects explicitly requested; resulting state verified; partial failures disclosed.


Provenance: adapted from braintimebox/chatgpt-skills@4d570059a9a502bc3b549a714326236a23ad227b / 2012_SKILL_TICKTICK_EXECUTION.md. Live compatibility unverified.
