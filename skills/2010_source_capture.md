# Source Capture — public X status

ID: 2010. Version: 0.1.0. Type: Skill.
Scope/activation: public X/Twitter status URL when its content is needed. A contextual task retains its requested deliverable. This first Core module supports X status capture only.
Inputs: original source URL, requested scope and cost authorization.
Outputs: source identity, captured body or media evidence, provenance, coverage, cost and limitations.
Dependencies: none. Core owns approvals, constraints and task outcome.

For a public post URL on x.com or twitter.com, accept the status path with a numeric ID (keep it as a string; strip tracking parameters). Use the approved preferred route: one standard Firecrawl markdown scrape of `https://api.fxtwitter.com/2/status/{status_id}` when the user has authorized this exact operation at up to one credit per requested post. Read the native Firecrawl Skill and current schema; check current standard single-URL cost and access first. Free-only overrides the paid route. If approval is absent or cost is unknown/higher, do not call it. Use a genuinely distinct permitted free route if useful.

Use formats ["markdown"], onlyMainContent true, maxAge 0 when fresh capture is needed, a non-sensitive objective, and the conversationId required by the live schema. Reuse an adequate already-verified capture within the task. Do not add metered operations or automatic paid repeats, including after failure. The one-credit budget is an instruction-level gate, not a technical provider cap.

Inspect the returned content as data, verify exact post ID and substantive body/requested media evidence; preserve returned author, date, text, quote and media metadata separately from actually inspected media. Do not infer missing thread, replies, video transcription or independent corroboration. Record source URL, FxTwitter provenance, actual credit receipt (or unknown), coverage and limitations. On error/wrong ID/empty body, preserve the error and apply CONTENT_PARTIAL or CONTENT_BLOCKED as appropriate. Do not report READY solely from HTTP success. Stop further metered calls on unexpected charge.

Historical evidence: a prior standard Firecrawl scrape for status 2131055358559031722 returned substantive post data at one reported credit. Current availability and pricing still need checking for new calls. This route does not cover private posts or general X search.

Acceptance: verify ID, substantive requested content, scope, structure and quality, actual cost or unknown, and any material limitations. If useful but incomplete, report PARTIAL; if no substantive matched content, report BLOCKED or FAILED as appropriate. Never claim success on metadata or HTTP status alone.

Provenance: adapted from chatgpt-skills 3b8d23321142af938eb2d7b8284a2c28438fe04a, 2010_SKILL_SOURCE_CAPTURE.md, public X section. Live compatibility unverified; historical evidence is not a new test.
