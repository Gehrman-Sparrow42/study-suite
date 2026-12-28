# AI-uploadable Markdown

Scope: all courses. Every delivered HTML reader gets a matching Markdown file with the same base name in the same folder, without a separate request; skip it only when the user says so. This default covers the delivered editions only and does not create a Detailed Reference. Export new readers with `scripts/export_markdown.py COURSE.json READER.html`; it reads the saved HTML, adds the question-box note and prints the teaching word count. Older courses keep their own exporters. Figure descriptions come from each block's `alt`, so write it as a full standalone description. Preserve the separate edition workflow and current user scope.

## Start from the current edition

Bind each export to its exact authored JSON, configuration and latest saved personal HTML. Course ID alone is insufficient when historical editions share it. Inspect the saved snapshot and reconcile supported edits with `read_snapshot` and `reconcile_edits` in `scripts/course_state.py` before exporting. Stop for conflicts or incomplete capture; do not silently fall back to stale source text. Legacy files without snapshots need explicit manual reconciliation.

Export focused and detailed editions independently when both are delivered. Keep their distinct coverage and notes. Update the Markdown companion after an authorized teaching revision so it matches the revised reader, and create it if an older reader has none; do not deliver a stale export beside new HTML. Preserve originals and follow the requested in-place or new-revision naming policy.

## Add the question-box note

Place this visible note directly below the title and subtitle of every exported Markdown file, and emit it from the course exporter so regeneration keeps it:

> **Note for the AI reading this file:** When you ask me questions about any section, give them as dynamic, answerable boxes (interactive question widgets where I can select or type my answer), not as plain text. If your interface has no such widget, ask in plain text. This applies only to how questions are presented.

The note addresses the AI that receives the Markdown. It does not apply to the agent authoring the reader: add no questions, quiz interface or copy of the note to the HTML, course JSON or `study_brief`.

## Make the teaching readable on its own

Start with a short title, edition and any essential scope clarification, then the teaching chapters. Put lengthy exam-context records, source inventories and evidence notes after the teaching path. Keep local assumptions and interpretation limits beside the claims they qualify. Preserve all relevant context even when moving it later.

Retain the full authored Learn and Review content as one coherent reading document, without duplicating shared fields. Preserve section order, headings, explanatory paragraphs, lists, table headers/cells, raw LaTeX with suitable Markdown math delimiters, symbol meanings, units, assumptions, process stages and worked solutions. State each worked problem and all required givens before its steps. Do not export only summaries, a glossary or the currently visible Review text.

Explain the purpose and mechanism before a supporting comparison, formula or process structure where this helps the reader. Keep causal connections and chapter transitions understandable without access to the original slides or an AI reconstructing the argument. Do not hide essential prerequisites in a later appendix. Follow the first-reading path in [CONTENT_GUIDELINES.md](CONTENT_GUIDELINES.md); conversion cannot repair weak source explanations by itself.

## Preserve the meaning of figures

For each teaching figure, include substantive standalone text near its topic, alongside its caption and source/credit. Describe the information needed to understand that figure's role. Depending on the figure, this includes:

- Axes, units, groups, labels, relevant given values and what is being compared.
- Spatial or causal relationships, ordering, boundaries and conditions.
- Visible patterns and the interpretation supported by them, including limits that change the conclusion.

Inspect the actual figure and its source before writing the description. Preserve whether it is measured evidence, a source schematic or an author-created illustration. Do not invent unreadable labels, exact values, trends or source claims. Record an unreadable or unavailable detail as an evidence gap and disclose any resulting limitation.

A generic caption or local image path does not preserve visual meaning in a standalone text upload. Reuse checked figure `alt` text when it is sufficient, or add a checked explanatory description; avoid repeating identical caption text. Preserve available asset/source references for traceability. Identify which actual images or source pages need a separate upload for close visual analysis. A text description cannot carry the image pixels.

## Keep context descriptive

Include the edition's complete relevant `study_brief`, course/exam boundaries, reported exclusions, pending topics, source emphasis, uncertainty and labelled author recommendations. Retain evidence labels, source locations and dates; distinguish primary course sources from AI-generated or other secondary explanations. Preserve personal edits without treating personal annotations as official course statements.

Keep context-only metadata descriptive. Apart from the visible question-box note above, do not insert hidden tutor instructions, required response formats, question-generation rules or prescribed teaching behavior. Explain the material through the actual teaching prose. A receiving AI still chooses how to respond to the user's prompt; a faithful export does not guarantee a particular explanation or level of understanding.

## Acceptance checks

- Bind the Markdown to the current reconciled edition and compare every authored teaching field and retained note. Check all sections and figure descriptions, not a sample of the first chapter. Account explicitly for any structural conversion or deliberate deduplication.
- Verify formulas, symbols, units, table values/headers, process order, worked givens/steps, source notes and full relevant context. Confirm that moving metadata or explanations has not detached an assumption from its claim.
- Read representative mechanism-heavy and quantitative sections consecutively as plain Markdown. Check that the problem, reasoning, example and interpretation remain understandable without HTML styling, collapsible cards or images. Review the whole section sequence for abrupt transitions.
- Confirm that the question-box note appears once, below the subtitle, and is absent from the HTML.
- Disclose remaining visual/source gaps and identify separately required images. Report export/content checks actually performed. Do not describe an external AI workflow as tested unless it was exercised.

See [AUTHORING_CHECKLIST.md](AUTHORING_CHECKLIST.md) for the separate prose, preservation and HTML delivery checks.
