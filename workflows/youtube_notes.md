# W01 — YouTube notes workflow

Trigger: new video URL/source-only, explicit structured notes request, or saved notes ID. A raw transcript request belongs to 2010. A Community URL never enters this workflow.

Load COMMON.md and inspect the actual native Lecture Notes operation/schema. Inputs: video URL/ID or saved notes ID, requested scope/language, relevant constraints and approvals. For a new video, call take_lecture_notes(video_url); for an existing note use get_notes(notes_id). Never pass video URL as notes_id.

Provider → actual notes/doc → verify matching source identity, substantive sections and coverage → COMMON POST → structured notes or evidence handed to the explicit primary task. No duplicate acquisition. A URL, job ID or metadata is not notes. Respect actual cost and permission conditions. If the operation is unavailable/fails, load 2010 as a conditional fallback and capture permitted transcript evidence only if appropriate; disclose that a transcript is not generated notes. If coverage is partial, limit the result. Do not claim a verbatim transcript from generated notes.

Acceptance: matching source, actual readable content, correct operation, requested deliverable, scope and limitations. Missing necessary notes/body blocks dependent synthesis. Read COMMON once and reuse valid prior evidence.
