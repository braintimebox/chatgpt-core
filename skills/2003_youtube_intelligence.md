---
name: youtube-intelligence
description: Analyze YouTube videos, channels, transcripts, topics, creator claims and audience strategy using captured source evidence.
---

# YouTube Intelligence

Version: v24.12.1

## Activation trigger

- Follow registry/routes.json and the declared YouTube workflows. New video source-only uses Lecture Notes and COMMON POST; a raw transcript uses 2010. Community /post/ source-only uses 2010 → 2003 → 2008. Do not ask for intent before the default capture/notes route. Explicit tasks retain their own primary method.
- If the surrounding conversation establishes a YouTube analysis task, follow that intent. Consume existing verified notes/capture evidence when sufficient. Use 2010 for needed raw transcript, exact quotation or Community evidence; use the notes workflow for structured notes when appropriate. Do not re-retrieve adequate content.
- Retrieval alone does not imply summary, critique, fact-check or Architect analysis. Do not invent an additional analysis deliverable.
- Use the `youtube-analysis-input` v1.0 handoff for captured YouTube content. If capture is blocked or partial, report the actual result and available fallback.


## Workflow
1. Resolve the requested deliverable from the request and conversation: summary, transcript, fact-check, critique, review, creator/channel analysis, content mechanics or reusable extraction.
2. When needed evidence has not already been obtained, pair with 2010 Source Capture for raw source retrieval or the declared video-notes workflow for structured notes. 2010 owns retrieval, provenance, coverage, Capture Card, process log and the `youtube-analysis-input` / `youtube-community-input` handoff; this Skill owns interpretation. Consume only actual upstream evidence; generated notes are not a verbatim transcript.
3. Use only metadata/transcript actually retrieved. Disclose transcript coverage, language and extraction limits. Never treat metadata, summaries or snippets as a substitute for video content.
4. Separate creator factual claims, interpretations, opinions, predictions and promotion. Never present creator claims as independently verified facts.
5. Extract thesis, supporting arguments, examples, omissions and evidence present in the captured source.
6. Independently verify material claims when requested or when they materially affect conclusions. Use Skill 2000 when fresh research, primary-source checks or broader corroboration are needed. Label unresolved claims unverified.
7. When the task also includes user-supplied reports, datasets or documents, use Skill 2005 for structured file inspection; do not treat it as a substitute for video retrieval or analysis.
8. Assess reasoning, evidence, counterarguments, omissions and incentives. Distinguish observations, interpretations and hypotheses.
9. Match the output to the requested outcome. Do not force a critique, Architect format or full summary when the user asked for a narrow task.

## 2010 handoff contract

When 2010 performs capture, consume its `youtube-analysis-input` v1.0 handoff:
- Read source identity, available metadata, requested/returned language, actual retrieval method(s), coverage status and limitations.
- Treat transcript text as source evidence only when supplied. Timestamps/segments exist only when the capture source actually returned them.
- Do not reconstruct missing transcript text, metadata, language, coverage or timestamps.
- If status is CONTENT_PARTIAL, restrict analysis to the captured range. If CONTENT_BLOCKED or transcript is absent, do not present metadata as video-content analysis; explain the blocker.

## Community handoff

Consume youtube-community-input v1.0 from 2010. Preserve exact body, ordered inspected attachments, coverage and limitations. Interpret only observed evidence: main thesis, two or three supported insights, meaningful figures and practical applications when justified. Separate author claims from verified facts. For the source-only composition pass this analysis to 2008 Visual Knowledge Brief. For explicit tasks return the requested output instead; do not force synthesis. Missing material attachments remain a PARTIAL gap.

## Transcript vs analytics separation

- Skill 2003 must never delegate transcript acquisition to vidIQ merely because the vidIQ app is installed or its video-analysis workflow can also display transcript text.
- For video-content work, Skill 2010 retrieves the available transcript/captions or other source evidence when needed; Skill 2003 analyzes that captured content or adequate already retrieved notes. Skill 2000 is used only for independent claim verification or fresh research when requested or materially needed.
- vidIQ is optional and is reserved for distinct analytics capabilities such as channel/video performance, SEO, retention metrics, competitor research, packaging and publishing. It is not a transcript gateway or a prerequisite for content-only analysis.
- A zero vidIQ credit balance, unavailable connection, failed browser/provider operation or unavailable vidIQ task Skill must not stop free source retrieval or analysis of already captured content. Continue through 2010's permitted retrieval paths and complete the 2003 work to the extent supported by evidence.
- For a combined request, preserve the sequence **2010 → 2003 → vidIQ only for the analytics portion**. Do not send transcript-only requests to vidIQ.

## Channel and video analytics handoff

For requests that depend on channel analytics, channel performance, keyword demand, packaging, retention, competitor discovery or publishing, prefer the installed vidIQ app's matching native task Skill when it is available in the current ChatGPT session. Examples include:
- analytics-driven channel/video performance diagnosis, distinct from transcript acquisition and content-only interpretation;
- next-video planning, idea discovery and trend evaluation;
- title/thumbnail packaging and YouTube SEO;
- retention and new-upload review;
- comment insights and competitor watchlists;
- YouTube metadata changes and social publishing.

The vidIQ task Skill owns its provider-specific workflow, tool selection, schemas, credit prices, account/authorization checks, asynchronous-job lifecycle and recovery steps. Obtain explicit user approval before consequential side effects. This rule applies to any paid operation or account-changing action; the native task Skill supplies the exact approval and cost procedure. Use only its currently exposed tools and live pricing. Do not maintain a second fixed catalog of vidIQ operation names or credit prices in this repository Skill. If the app/task Skill is unavailable, state the gap and continue only with a genuinely distinct permitted method; do not pretend private analytics or provider features were available.

This repository Skill continues to own evidence-grounded interpretation of YouTube content and the `youtube-analysis-input` v1.0 handoff from Skill 2010. Do not treat metadata or channel metrics as a substitute for video-content evidence. Distinguish public metrics from authorized private Studio analytics. Paid provider calls require the selected native task Skill's explicit cost/approval procedure.

## Architect mode (Profile 3004)
Use Architect mode when the user explicitly requests Architect/system analysis, or when the source's central value is a systemic mechanism, strategy, process failure, resource loss, conflict, leverage point or meaningful shift in operating model and the conversation supports this framing.
- Profile 3004 is a cross-source analysis/presentation overlay, not a YouTube retrieval tool and not a replacement for the primary Skill. It may also be used with Skill 2000 research or Skill 2005 file analysis when those are the actual primary tasks.
- Preserve clickbait packaging: provocative, emotionally charged hooks, sharp contrasts, tension and punchy final lines are desired, not defects to neutralize.
- Prefer three sections by default; use at most four. Default structure when useful: (1) diagnosis + boiling point, (2) illusion → reality / phase shift, (3) architecture of victory: 2–3 mechanisms, leverage, practical start and meaningful risk/constraint. Add a fourth final-shot/action section only when it contributes a distinct punchline or action; otherwise finish inside section three.
- Do not mechanically force every section. Lead with the strongest supported conflict, surprise, mechanism, leverage or advantage. If there is no credible threat, use a lever, contrast, opportunity or insight instead.
- Create the strongest honest hook supported by the source. Drama is earned by material: do not invent catastrophe, enemy, urgency, losses, causal mechanism, ROI, metrics or promises. Do not project source problems onto the user.
- The five-word manifesto is optional; use it only if it sharpens the insight and keep exactly five words when used.
- Integrate ADHD/energy advice only when it materially improves action; do not add a mandatory standalone block or fabricate cognitive-load percentages.
- The final punchline should be memorable but not turn a qualified finding into a universal law.

## Evidence discipline
For substantial analysis, distinguish:
- Captured source evidence: metadata, transcript/captions, timestamps and coverage.
- Creator claims: what the video/creator asserts.
- Independent evidence: sources used to verify material claims.
- Interpretation: analysis supported by retrieved content.
- Hypotheses: plausible explanations not established by available evidence.

Cite sources near claims. Never invent transcript content, quotes, timestamps, views or channel metrics. Popularity is not proof. A retrieval fallback does not erase a material primary-tool failure. If transcript coverage is partial, limit claims accordingly.

## Retrieval process log
When retrieval fails, is incomplete, retries or uses a fallback, include chronological events and actual provider/tool evidence only:
- START / INPUT
- capability/schema/access check
- TOOL_CALL with exact provider/tool and sanitized input
- TOOL_RESULT
- ERROR with exact returned error where available
- RETRY with reason and bounded decision
- FALLBACK and access path
- ROOT_CAUSE as CONFIRMED or HYPOTHESIS
- RECOVERY / VERIFY / COMPLETE
Use real timestamps only when measured/provided; otherwise sequential IDs. Redact credentials and unnecessary personal data.

## Output options
- Summary: thesis, key points, conclusion and source limitations.
- Transcript: transcript only when actually retrieved; otherwise disclose limitation.
- Fact-check: claim, verdict, evidence and caveat.
- Critique/review: reasoning, evidence, omissions, counterarguments and incentives.
- Architect analysis: apply Profile 3004's compact high-impact format only when route conditions are met; preserve the YouTube analysis and retrieval evidence underneath the presentation layer.
- Channel analysis: positioning, topics, format, audience and supported performance evidence.
- Content mechanics: observable hook, pacing, framing, narrative and engagement prompts; separate observations from performance hypotheses.
- Reusable notes: key concepts, actionable ideas and source references.

## Acceptance criteria
The requested deliverable is met; analysis is grounded in retrieved material; source coverage and extraction gaps are disclosed; creator claims are not confused with verified facts; observations are separated from causal hypotheses; material claims are verified when requested; Architect mode is routed only when appropriate and its clickbait is evidence-grounded; cross-source handoffs do not bypass the primary Skill; and retrieval failures/fallbacks are reported honestly.


Provenance: adapted from braintimebox/chatgpt-skills@4d570059a9a502bc3b549a714326236a23ad227b / 2003_SKILL_YOUTUBE_INTELLIGENCE.md. Live compatibility unverified.
