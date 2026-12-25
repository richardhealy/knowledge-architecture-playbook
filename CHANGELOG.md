# Changelog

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
