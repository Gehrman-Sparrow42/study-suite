# High-yield authoring checklist

Use this before delivering or revising any course. Current user instructions take precedence.

Do not launch a scientific-review subagent for Study Suite creation or updates. Perform source-grounded factual checks in the authoring workflow; an explicit user request is required to add that reviewer to a Study Suite task.

For a batch refresh, inventory every delivered edition and bind it to its exact source/baseline, not only its course ID: historical normal/high-yield editions can share an ID. Preserve their independent edits and intended scope. Inspect specialized legacy readers for interactive tools and storage behavior before replacing a runtime; use a presentation adapter when a generic reader would discard those features. Do not redo already-current content merely to count it as refreshed.

## Content and language

- For laboratory/process courses, use one useful end-to-end overview linking preparation, measurement-based decisions, cultivation/operation, recovery and reported outputs. Preserve final-volume and denominator conditions. When expanding or merging a flow, audit each stage label against its actual action; never assign labels by position alone.
- Use bullets for parallel information and selective bold terms/lead-ins; keep connected reasoning in prose. Verify real list and emphasis rendering, not literal markup, and preserve it through saved edits and recovery.
- State facts directly. Remove routine instructor/lecture narration; retain attribution only where it resolves a source-specific convention, ambiguity, disagreement or exam instruction. Source notes carry normal provenance.

- **High-yield check first.** Does the coverage map give every topic a tier (teach, one line, leave out)? Is the measured teaching text within about 5,000 words? Does the opening block say what to study first and why? If the section list matches an older long edition, select again.
- Retain the first-tier concepts, source terminology, essential mechanisms and useful worked calculations. Reduce repetition and peripheral detail before removing teaching substance.
- Do a repetition pass across summaries, bodies, tables and takeaways: merge repeated explanations and general caveats unless they serve a distinct learning purpose. Put document-wide limits in one concise location; retain the conditions that change a local claim's meaning, including in Review.
- Do an answer-coherence pass on major examinable topics and supplied historical prompts: can the student build a connected answer with the relevant definition, mechanism/reasoning, example or comparison, and justified conclusion? Repair missing causal links and method-choice explanations. Do not substitute a list of keywords, a rigid universal answer template or unsupported exam predictions.
- Do a first-reading pass across the major sections in Learn: is the motivating problem clear, are terms introduced through understandable mechanisms, and do examples/results explain why the next topic follows? Repair the prose and ordering across the relevant scope; a new introduction above unchanged term lists is insufficient. Check both editions. Tables/formula keys support the explanation, and repeated framework headings or filler recaps do not replace it.
- Do a visual-coverage pass: identify important concepts that must be drawn or interpreted and supply useful source figures or labelled schematics where prose leaves the relationship difficult to understand. Check axes, units, labels, caption, nearby explanation, mobile legibility and offline export. Avoid decorative additions and fixed figure quotas.
- Use simple English and short, direct sentences. Easier English should lower reading effort, not add beginner-level explanations.
- For introductory recognition tables, give each item one plain-language identifying behaviour (for example, trigger → response). Omit application catalogues and secondary technical distinctions unless required by the course scope. Retain conditions that prevent a misleading statement; do not give every accuracy caveat equal prominence as a learning target.
- Assume basic algebra, logarithms, percentages, powers and routine unit notation. Do not explain fraction bars, multiplication or obvious arithmetic.
- Prefer compact bullets for parallel facts, distinctions and cautions; numbered steps for mechanisms and worked methods. Avoid creating another card merely to repeat its parent's summary.
- Each sentence should add a definition, mechanism, implication, condition, distinction or necessary source qualification. Cut instructions such as “read these points with the explanation above.”
- Read every worked example without its solution or neighboring cards: can the student identify the scenario, all supplied data/units, the requested result(s) and essential assumptions? State the problem before calculations; an answer-only summary fails this check. Check every example, including added illustrations and continuations of multi-part tasks.
- Report the measured word count of the reader. Do not claim measured study-time savings from it.

## Formula keys

- Compare primary formulas and notation with the actual slides, including prerequisite refreshers: symbols, case, subscripts, abbreviations and formula form must remain recognizable without translation. Audit surrounding prose, table cells and worked steps too. Retain chapter-local symbol meanings; flag source errors and distinguish added derivations instead of silently standardizing the source.
- Explain domain-specific quantities, units, sign conventions, timing and validity conditions near the formula.
- Prefer a compact two-column key. Define repeated symbols once per related formula family; state when their meaning changes elsewhere.
- Distinguish genuine ambiguities: scaling exponent versus period count; cost index versus interest rate; current versus intensity; fixed versus total capital.
- Preserve assumptions needed for correct use in Review: payment timing, matching periods, model scope, contribution margin, cost boundary, concentration/voltage convention, etc.
- Skip legends for self-explanatory operators. Do not turn symbol definitions into elementary mathematics lessons.

## Learn and Review

- Learn shows the teaching explanation. Review keeps core statements, formulas/keys, essential conditions, mechanism/worked steps and concise takeaways.
- Ordinary explanatory `body` text already hides in Review. Plain-text bullet paragraphs can stay in that editable host without adding cards.
- When an explanation needs a separate structured bullet block, use `learn_only: true`. A list is not automatically a persistent takeaway.
- Verify what disappears and what stays visible. An active Review button alone is not proof that the shorter mode works.
- In Review, verify the actual problem statement and essential givens remain visible before the worked steps; move them out of any Learn-only body. Preserve missing-input/ambiguity notes rather than silently completing the source.
- Search may temporarily reveal a matching explanation; clearing search must restore Review visibility.

## Preservation and delivery

- Include and verify `study_brief`: course level, source/lecturer mapping, exam boundaries, emphasis with evidence labels, omissions/pending topics, uncertainty, course depth and labelled opinions about study priorities. The brief must contain no directives about how the receiving AI should teach, generate questions, structure responses or behave. Distinguish reported facts, inferences and author recommendations. Refresh it when scope changes, preserve it through exports/updates, and never put credentials or contact details in hidden metadata.

- Deliver one focused_learning reader by default. Create a separate Detailed Reference / balanced_high_yield edition only on an explicit user request for the current task; full topic coverage does not imply a second edition. For requested additional editions use the same inventory but separate authored JSON/config, coverage decisions, stable course IDs and HTML filenames. Reach the word budget by selecting topics; a label-only config change does not create another depth. Preserve existing unrequested editions.

- Inventory the supplied material and retain a coverage/omission record. Preserve original source files and existing HTML editions.
- Inspect the latest saved HTML snapshot before revising. Reconcile personal notes; stop for conflicting edits rather than replacing them.
- Preserve stable IDs and source provenance. Do not publish private course materials or generated exports with reusable project changes.
- For an explicitly requested in-place correction, inspect the saved snapshot, change only intended fields in the existing HTML and its source, and verify edit/export behavior. Do not force a new fix-specific HTML filename. New weeks and alternate reading scopes still preserve separate editions.
- Deliver a clearly named final edition plus its rebuildable JSON, config, selected assets and concise resume/coverage notes beside the course.
- Confirm that every delivered HTML reader has a matching, current Markdown file of the same name, requested or not, unless the user declined it. Apply [MARKDOWN_EXPORTS.md](MARKDOWN_EXPORTS.md): export each current reconciled edition in full, teaching chapters before lengthy metadata, preserving notes, math, tables, worked givens/steps and descriptive context. Check field completeness and reading order independently; include meaningful figure descriptions, source credits and separately needed images. Refresh the companion after content revisions and disclose remaining gaps. Export success alone does not establish teaching quality or test an external AI's response.
- Build and structurally validate. Browser-check actual Learn/Review content, formula rendering, text/formula edits, an edited bullet if applicable, real save/reopen, and a dense mobile section.
- Keep the final report brief: link the recommended edition, state meaningful changes/checks, and disclose only material limitations.

- Check the overall reading experience against the Bionano direction: meaningful topic groups, clear semantic titles, readable paired concepts, appropriate wide tables/callouts, quiet metadata, no clipped content, and full-window widescreen/mobile evidence.

- Treat Bionano as the primary future-output reference, not a minor styling influence. Use visual process chains where the mechanism warrants one; verify editable steps, final-stage emphasis, individual explanation folding, section folding, search reveal/restore, and export/reopen. Preserve essential content outside optional detail.

- Reject large empty lanes caused by unequal card rows or orphan figures, even when overflow tests pass. Check meaningful companion placement and actual full-viewport balance after resizing, folding and editing; do not move the hole to the opposite side.

- For dense worked problems, separate persistent Problem/Given/Find/Boundary paragraphs before calculations. For small tables, consider compact=true to pair them with their related process/explanation; inspect actual readability.

- For a metadata-only retrofit, bind each delivered HTML to its exact baseline and preserve visible markup, runtime and saved edits. Specialized guides may need hidden text/JSON without a generic-template rebuild. Update matching source JSON and verified source-bundle renderers, retain historical baselines, and test actual export/reopen where supported.
