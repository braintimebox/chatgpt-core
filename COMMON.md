# COMMON v1.1 — shared POST / CHECK contract

Shared POST/CHECK procedure for routed Skills and Lecture Notes work. The Core Contract owns routing, permissions, lifecycle and status. Reuse the complete read during the same revision/task; this file supplies shared checks, not a second Runtime.

## POST — YouTube video notes
- For a new video URL, the operation is `take_lecture_notes(video_url)`.
- `get_notes(notes_id)` is only for opening notes that already exist. Never pass a video URL as `notes_id`.
- Write in Russian unless the user asks otherwise.
- Start with the main idea in 1–2 sentences.
- Extract knowledge, not a generic retelling: claim → why/how → application only when supported by the source.
- Preserve steps, numbers, names, terms and units. Mark unclear or doubtful details `[?]`.
- No filler, repetition or a closing paragraph that repeats the answer.
- A tool call or returned document link is not proof that the notes were read. Inspect the returned content before producing the POST.
- If the native notes operation fails, do not silently substitute metadata, title or description for transcript content. Report the exact limitation and use only a distinct, permitted fallback.

## CHECK — every task
1. Define the requested deliverable and acceptance criteria before execution.
2. Confirm source identity and inspect actual returned content.
3. Compare requested scope with observed coverage; distinguish complete, partial and blocked extraction.
4. Keep source claims, independently verified facts, observations and hypotheses distinct.
5. Preserve units, timestamps, page numbers and attachment order only when actually supplied or observed.
6. Verify handoffs, files and external actions by inspecting their returned state.
7. Do not claim checks, retries, reads, tool calls or side effects that did not occur.
8. A plan, URL, tool invocation, successful HTTP response or metadata record is not a completed result.

## Evidence labels
- VERIFIED: directly checked against returned source/tool evidence.
- SOURCE CLAIM: stated by the source, not independently established.
- INFERENCE: reasoned from evidence; label it.
- HYPOTHESIS: plausible but not confirmed.
- UNKNOWN: unavailable or not inspected.
