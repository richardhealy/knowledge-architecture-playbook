# Changelog

## 2027-01-01

### Added

- `tests/test_platform_section.py`: checks that Platform and technology selection says when it was last checked, links the vendor pages it used over https, uses "Foundry IQ (Azure AI Search)" rather than the bare old name, and gives the hybrid-search limit of S3 Vectors, and that the worked example explains why hybrid retrieval rules that store out.

### Changed

- `playbook.md`, Platform and technology selection: products, limits and prices rechecked on 1 January 2027. Microsoft's search service is named as its documentation now names it, "Foundry IQ (Azure AI Search)", with Azure OpenAI in Microsoft Foundry. The cost point on low-cost vector storage now names Amazon S3 Vectors (generally available since 2 December 2025, selectable as a Bedrock knowledge base's vector store) and its limits: semantic search only, no hybrid search, 1 KB of custom metadata and 35 keys per vector. The section ends with the date it was checked and links to the three vendor pages used. The opening section uses the new Microsoft name too.
- `worked-example.md`: the Azure alternative uses the new names, and the hybrid retrieval reason says it rules out S3 Vectors for the pilot.
- `README.md`, `PROGRESS.md` and the dossier: the "June 2026, not revisited" limit is replaced by the check date, test counts go from 28 to 35, and the dossier PDF is rebuilt (its date, test table and the quoted checker output, whose third line number moved from 246 to 248).

## 2026-12-30

### Added

- The project dossier: `docs/dossier/dossier.md` and `docs/dossier/knowledge-architecture-playbook-dossier.pdf` (A4, 11 pages), with `build.sh`, the shared dossier stylesheet and two Mermaid diagrams (the method as a flow, and the reference architecture from `playbook.md`).
- `tests/test_dossier.py`: checks the dossier's nine numbered sections, that every image it uses exists, and that its reference architecture source matches the first Mermaid block in `playbook.md`.
- `tests/test_readme_links.py`: a check that the README links the dossier PDF.
- `scripts/check_style.py`: a fenced block straight after the line `<!-- check_style: skip-next-block -->` is skipped, so the dossier can quote the checker's output. Two tests in `tests/test_check_style.py` cover it.

### Changed

- `scripts/check_style.py` checks `docs/dossier/dossier.md` as well as the README, the playbook and the worked example.
- `README.md` and `PROGRESS.md`: the dossier is listed and linked, the README says how to rebuild it, and the "no dossier yet" limit is replaced by a note that the PDF is rebuilt by hand.

## 2026-12-27

### Added

- Sourced pilot-failure figures in the Big-bang rollout item of Mistakes to avoid in `playbook.md` (spec item 8): Gartner's July 2024 forecast that at least 30% of generative AI projects would be abandoned after proof of concept by the end of 2025, and S&P Global Market Intelligence's 2025 Voice of the Enterprise: AI & Machine Learning survey (42% of companies abandoned most AI initiatives before production, up from 17%; 46% of proofs of concept scrapped on average). Each figure links its source, and the item says both figures date.
- `tests/test_mistakes_sources.py`: checks that the item states figures, links its sources over https, keeps a source link in every sentence that gives a percentage, and names a year.

### Changed

- `README.md` and `PROGRESS.md`: all ten spec items are done. The README's known limits now say the figures will date, and the next items are the dossier and a platform-section refresh.

## 2026-12-25

### Added

- A Maturity model subsection under Roadmap and maturity model in `playbook.md` (spec item 7). It replaces the one sentence that named five dimensions with a table of those dimensions (sources mapped, metadata coverage, permission correctness, evaluation coverage, freshness) at four levels (ad hoc, defined, managed, measured), how to score them, the target levels for the crawl exit, the walk exit and the run phase, and the scorecard as the output. Step 1 of "How to use this playbook" now ends with a first scorecard.
- A Maturity self-assessment section in `worked-example.md`: Northwind Forge scored for the `qa-compliance-retrieval` pilot, with evidence, crawl targets and an owner for each gap.
- `tests/test_maturity_model.py`: checks that the model has four numbered levels and the five dimensions, that every cell has a real description, and that the worked example scores exactly those dimensions with levels from 1 to 4 and targets no lower than the current score.

### Changed

- `README.md` and `PROGRESS.md`: spec item 7 is done, so nine of the ten items are done and only the sourced pilot-failure figure (item 8) is partly done. File descriptions and word counts updated.

## 2026-12-22

### Changed

- `README.md` rewritten to match the repository as it is: who the playbook is for, why it exists, a table of every file and what it holds, a reading order, the companion projects, how to run the style check and tests (and that no CI runs them), the spec status (eight of ten items done; the maturity model and the sourced pilot-failure figure are partly done) and known limits (the invented worked example, the platform section dated June 2026, no dossier yet). It links `playbook.md`, `worked-example.md`, `PROGRESS.md` and this changelog.

### Added

- `tests/test_readme_links.py`: checks that every relative link in `README.md` resolves to a file in the repository, that the README links the playbook, the worked example, `PROGRESS.md` and the changelog, and that it has Status and Known limits sections.

## 2026-12-15

### Fixed

- The original playbook text used American spelling and a few em dashes while everything added since October uses British spelling. `README.md`, `playbook.md` and `worked-example.md` now use British spelling throughout (organisational, realised, internalise, organised, prioritised, normalisation in the reference architecture diagram, organisation, prioritise) and the five em dashes are gone: two README list items and three headings, which now use a colon (`Phase 0: Assessment`, `Worked Example: Northwind Forge`, `Phase 0: Assessment findings`).

### Added

- `scripts/check_style.py`: reports every em dash and every listed American spelling in the three documents, with the British form to use, and exits 1 if it finds any.
- `tests/test_check_style.py`: unit tests for the checker and one check per document (`python3 -m unittest discover tests`).

## 2026-12-10

### Fixed

- The playbook, worked example and README no longer present `litmus` and `steward` as existing tools. Neither has a repository. Step 5 of Phase 0 in `playbook.md` now names the working `readiness` CLI in `enterprise-ai-architect-application` (`readiness scan <folder> --goal "<use case>"`, one run per use case) and says the pass can be done by hand without it. `worked-example.md` describes its readiness scan as one goal-driven run per use case and points its governance paragraph at the Governance model section. The README lists `readiness` and `quarry` as the built companion projects and `litmus` and `steward` as planned, not started.

## 2026-11-10

### Added

- A before/after example in the Metadata and document standards section of `playbook.md` (spec item 5). It takes one invented machining process sheet from a file share (three copies at two revisions, no metadata, tab-aligned operations, the machine named only in a note) to a single controlled copy with every core field filled in, real headings and its operations kept as a table. A table shows what that changes for four retrieval questions, and a short list says which fields a script can derive during a backfill, which the owner should confirm, and why `last_reviewed_date` stays empty until someone has read the document.

## 2026-10-06

### Added

- Governance model section in `playbook.md`. It covers the five controls the reference architecture and "How to use this playbook" already pointed to (classification, permissions, lifecycle, provenance, audit): what to decide for each, which metadata fields carry it, where it is checked, a query-time Mermaid diagram, ownership, how to test it and the outputs of the step.
- `PROGRESS.md`, tracking the playbook against its spec, and this changelog.
- `.gitignore` for local tooling and editor files.

### Changed

- Step 3 of "How to use this playbook" now points to the Governance model section.

## 2026-06-28

### Added

- `playbook.md`, `worked-example.md` and `README.md`.
