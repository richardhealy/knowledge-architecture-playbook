# Progress

The spec for this playbook is the `groundwork` page in the AI Portfolio Projects database in Notion. It lists nine contents items and names governance as one of the five parts of the architect's job (assessment, information architecture, governance, platform reasoning, roadmap).

## Against the spec

| Spec item | State |
|---|---|
| 1. Assessment framework | Done (Phase 0 in `playbook.md`) |
| 2. Information architecture | Done |
| 3. Reference AI architecture, diagrammed | Done (Mermaid flowchart) |
| Governance model (classification, permissions, lifecycle, provenance, audit) | Done 2026-10-06 (Governance model section, with a query-time diagram) |
| 4. Platform selection | Done |
| 5. Metadata and document standards | Done 2026-11-10 (core fields, the "good document" standard, and a before/after example: one process sheet as found and as the controlled copy, what changes for retrieval, and who fills in each field) |
| 6. Historical and future sensor data | Done |
| 7. Roadmap and maturity model | Done 2026-12-25 (crawl, walk, run roadmap, plus a maturity model: five dimensions by four levels, scoring rules, targets per phase, and a scorecard for Northwind Forge in `worked-example.md`) |
| 8. Mistakes to avoid | Done 2026-12-27 (the Big-bang rollout item gives Gartner's July 2024 forecast and S&P Global Market Intelligence's 2025 survey figures, each with a link to its source) |
| 9. Worked example | Done (`worked-example.md`) |

## Known issues

- None open. The dossier PDF is built by hand, so its summaries and test counts need checking after a change to the playbook or the worked example.

## Fixed

- 2026-12-30: there was no project dossier. `docs/dossier/dossier.md` and the PDF built from it (`knowledge-architecture-playbook-dossier.pdf`, 11 pages) now explain the playbook for a reader coming to it cold: summary, the problem (taken from the before/after process sheet), the approach and the alternatives not taken, a component map with diagrams of the method and the reference architecture, trade-offs, the worked example and the checks in use (real output), quality, status and limits, stack and links. `scripts/check_style.py` now checks the dossier too, and skips one fenced block when the line before it is `<!-- check_style: skip-next-block -->`, so the dossier can quote the checker's own output. `tests/test_dossier.py` checks the dossier's nine sections, that its images exist and that its reference architecture source matches the playbook's diagram; `tests/test_readme_links.py` checks that the README links the PDF. 22 tests before, 28 after.
- 2026-12-27: spec item 8 asks Mistakes to avoid to give the pilot-failure statistic, and the Big-bang rollout item only said the rate was high. It now gives two sourced figures: Gartner's forecast (press release, 29 July 2024) that at least 30% of generative AI projects would be abandoned after proof of concept by the end of 2025, with the four causes Gartner named, and the 2025 edition of S&P Global Market Intelligence's Voice of the Enterprise: AI & Machine Learning survey (1,006 respondents in North America and Europe), where 42% of companies had abandoned most of their AI initiatives before production (17% a year earlier) and 46% of proofs of concept were scrapped on average. It says which of Gartner's causes the playbook addresses and that both figures date. The publishers' pages refused automated fetches, so the figures were checked against Gartner's and S&P's own search listings and trade coverage of both. `tests/test_mistakes_sources.py` checks that the item states figures, links its sources over https, has a source in every sentence that gives a percentage, and names a year (three of its tests fail on the previous text).
- 2026-12-25: the maturity model in spec item 7 was one sentence naming five dimensions, with nothing to score against. The Roadmap and maturity model section now has a Maturity model subsection: a table of the five dimensions (sources mapped, metadata coverage, permission correctness, evaluation coverage, freshness) at four levels, each describing something a reviewer can check; scoring rules (overall level is the lowest dimension, a score without evidence drops a level); targets for the crawl and walk exits and the run phase; and the scorecard as the step's output. `worked-example.md` scores Northwind Forge against it for the first use case. `tests/test_maturity_model.py` checks that every dimension is described at every level and that the worked example scores the same dimensions with valid levels (five of its tests fail on the previous text).
- 2026-12-22: the README had no status, known limits or links to this file and the changelog. It now says who the playbook is for and why it exists, lists every file with what it holds, gives a reading order, states the spec status (eight of ten items done, items 7 and 8 partly done) and the known limits, and links `playbook.md`, `worked-example.md`, this file and the changelog. `tests/test_readme_links.py` checks that every relative link in the README points to a file in the repository, that those four documents are linked, and that the Status and Known limits sections exist (its README checks fail on the previous README).
- 2026-12-15: the original text used American spelling (organization, prioritize, normalization and others, 11 words) and 5 em dashes, so it read differently from the text added since 2026-10-06. All of it is now British spelling with no em dashes, in the Mermaid labels too. `scripts/check_style.py` reports any em dash or listed American spelling in `README.md`, `playbook.md` and `worked-example.md`, and `tests/test_check_style.py` runs it against the three documents (its three document checks fail on the previous text).
- 2026-12-10: `README.md`, `playbook.md` and `worked-example.md` referred to `litmus` (readiness scanner) and `steward` (governance layer) as if they existed. Neither has a repository; both are "Not started" in Notion. The readiness pass now points to the working `readiness` CLI in `enterprise-ai-architect-application`, the worked example no longer names either tool, and the README says which companion projects are built and which are only planned.

## Next

1. Revisit the platform section, which still describes products and costs as of June 2026.
2. Keep the pilot-failure figures in Mistakes to avoid current.
