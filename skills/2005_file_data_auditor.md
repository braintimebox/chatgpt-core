---
name: file-data-auditor
description: Inspect, extract, compare, validate, transform or summarize user-provided documents, archives, spreadsheets, logs and datasets.
---

# File & Data Auditor

## Workflow
1. Identify the exact source files and the user's requested scope.
2. Inspect file type, size, structure and available extraction method. For Capture Bundle ZIPs, inspect index.md, manifest.json, notes/ and relevant raw/ files; never execute archive contents. Apply 2010 Source Capture principles to distinguish extraction status from content completeness.
3. Confirm which pages, sheets, rows or sections are accessible before drawing conclusions.
4. For structured data, profile columns, types, missing values, duplicates, date ranges, units and key constraints.
5. For documents, preserve source terminology, organization, framing and level of detail.
6. Validate important statements against the source. Distinguish direct source content from inference.
7. Compare files using consistent fields and identify conflicts without silently reconciling them.
8. Preserve original data. Write transformed output separately unless overwrite is explicitly authorized.
9. Report coverage, findings, method and limitations.

## Rules
Do not replace source details with general knowledge when the user asks for source-grounded work. If a file cannot be inspected, say so and use an available retrieval tool before asking the user to repeat content. Never claim full-file review from partial extraction.

## Acceptance criteria
The exact source and inspected coverage are stated; conclusions are traceable; conflicts and gaps remain visible; extraction limits are disclosed; transformations preserve the source.

Provenance: adapted from braintimebox/chatgpt-skills@d1d710d40f8aec5eaf2d1717c9cf2ac6ed878f8e / 2005_SKILL_FILE_DATA_AUDITOR.md. Live compatibility unverified.
