---
pagetitle: "knowledge-architecture-playbook: project dossier"
lang: en-GB
---

```{=html}
<section class="title-page">
  <p class="kicker">Project dossier</p>
  <h1 class="doc-title">Knowledge Architecture Playbook</h1>
  <p class="one-liner">A repeatable method for making decades of unstructured organisational knowledge ready for retrieval and AI, covering assessment, information architecture, governance, platform choice and roadmap, with a worked example that shows every deliverable.</p>
  <div class="byline">
    <img class="avatar" src="assets/author.jpg" alt="Richard Fernandez">
    <div>
      <p class="author">Richard Fernandez</p>
      <p class="date">1 January 2027</p>
    </div>
  </div>
  <p class="stack-line">Markdown · Mermaid · Python 3.9+ standard library (style checker and tests) · pandoc + WeasyPrint (this dossier)</p>
</section>
```

## 1. Summary

The playbook is a method for the part of an enterprise knowledge-base or retrieval (RAG) project that happens before anyone writes pipeline code: finding out what knowledge exists and how ready it is, deciding how it should be organised and governed, choosing a platform with reasons, and planning the rollout in phases that can each be checked. It is written for the architect or consultant scoping such a project for a client. A client sponsor can read the worked example on its own to see what the deliverables look like.

The repository holds two documents and a small set of checks. `playbook.md` (about 4,500 words) is the method and a technology-agnostic reference architecture. `worked-example.md` (about 1,250 words) applies the whole method to Northwind Forge, an invented 300-person manufacturer. A Python style checker and 35 unit tests, using only the standard library, keep the documents consistent with each other and with the house style.

## 2. The problem

Northwind Forge, the client in the worked example, has decades of engineering drawings, process sheets, quality records, supplier email and troubleshooting know-how, mostly on file shares and in long-serving employees' heads. It wants a private AI knowledge base. The usual first move is to point a managed RAG service at the file shares and see what comes back.

The playbook's before/after example shows what goes wrong when that happens to a single document. One machining process sheet exists as three copies at two revisions. The ingestion job finds:

- a title of "PROCESS SHEET", the same as every other process sheet;
- a rev B PDF that still gives the old 0.12 mm/rev feed for the bore, while two identical rev C copies take two of the top search results;
- no review date, only the date someone last saved a copy;
- no classification, so a governed system has to hide it from almost everyone until someone reviews it;
- an operations table laid out with tabs, which chunks into rows of numbers without their column headings or units;
- the only machine it applies to, lathe L-07, mentioned in a free-text note, so "which procedures apply to L-07?" misses it.

Each of these is a document or governance fault, and a stronger model or a larger context window fixes none of them. Across the corpus the same faults add up to answers users cannot trust, documents served to people who should not see them, and evaluations that only test the questions that were always going to work. The playbook cites two published figures on how often AI pilots stop short of production (a Gartner forecast from July 2024 and S&P Global Market Intelligence's 2025 survey), and two of Gartner's four named causes, data quality and risk controls, are the upstream work this method covers.

## 3. The approach

The playbook puts its effort upstream of retrieval, in the order the decisions depend on each other:

1. **Assess before designing.** Phase 0 builds five inventories (knowledge sources, data sources, process maps, use cases, and a readiness pass per use case) and produces a current-state map and a remediation backlog rather than an architecture diagram.
2. **Model the business, then the documents.** The information architecture names the entities people ask about (equipment, processes, products, failure modes, procedures), sets a required core metadata schema, a "good document" standard and a source-of-truth rule for every topic.
3. **Govern at query time as well as at ingest.** Five controls (classification, permissions, lifecycle, provenance, audit), each with the fields that carry it and the point where it is checked.
4. **Choose a platform with reasons.** A decision framework anchored on the cloud the client already runs, managed before assembled, with an explicit requirement for IP-sensitive or air-gapped clients, and the cost points to watch. The deliverable is the reasoning and the alternatives, as much as the pick.
5. **Roll out in phases that can be scored.** Crawl, walk, run, with a maturity model of five dimensions by four levels, so each phase gate has evidence to check.

### Alternatives considered

- **Start from a reference implementation.** A working RAG stack is a more concrete artefact, but it fixes the platform before the assessment and pushes governance and metadata into code that has to be rewritten per client. The playbook stays technology-agnostic and leaves the build to the pilot, which runs on whichever stack the platform step chose.
- **Vendor-specific guides.** Bedrock Knowledge Bases, Foundry IQ (Azure AI Search) and Vertex each have good documentation, but each retrieves whatever it is handed. None of them decides what is authoritative, who may see it or whether it is still true, which is where projects go wrong. The platform section names products only inside a decision framework.
- **A checklist without a worked example.** A checklist is shorter, but a client cannot see from it what a remediation backlog, an access matrix or a maturity scorecard looks like. The worked example exists to show the outputs.
- **An averaged maturity score.** A single averaged number is easier to report, but it lets good metadata coverage hide a permission leak. The playbook takes the lowest dimension as the overall level.

## 4. How it works

### Component map

| Part | Where it lives | What it does |
|---|---|---|
| Method and reference architecture | `playbook.md` | Phase 0, information architecture, reference AI architecture, governance model, platform selection, metadata standards with a before/after example, historical and sensor data, roadmap and maturity model, mistakes to avoid, and a five-step summary |
| Worked example | `worked-example.md` | The method applied to Northwind Forge: inventory, readiness by use case, information architecture, platform recommendation with alternatives, maturity scorecard, roadmap, client-specific mistakes |
| Style checker | `scripts/check_style.py` | Reports em dashes and American spellings, with file and line, in the README, the playbook, the worked example and this dossier |
| Tests | `tests/` | The checker's own behaviour; README links; the maturity model's shape and the worked example's scorecard; sourced figures in Mistakes to avoid; the platform section's check date, sources and S3 Vectors limit; this dossier's sections, images and diagram source |
| Project record | `README.md`, `PROGRESS.md`, `CHANGELOG.md` | Status against the spec, known limits, dated history |
| Dossier | `docs/dossier/` | This document, its diagram sources and `build.sh` |

### The method as a flow

Each step produces something the next one needs. The phase gate loops back: the gaps between the current maturity scores and the next phase's targets, each with an owner, become the backlog for that phase.

![The method from assessment to rollout. Each phase gate re-scores the maturity model.](diagrams/method.png){width=72%}

### The reference architecture

This is the diagram from the Reference AI architecture section of `playbook.md`, rendered from the same Mermaid source (a test checks that the two stay identical). Each box marks a decision to make for the client rather than a fixed product. The playbook singles out two stages that teams skip: governance enforced at retrieval time, because permissions and document validity change after indexing, and evaluation that scores retrieval separately from answers, including permission correctness and cost per query.

![Reference AI architecture from `playbook.md`.](diagrams/reference-architecture.png){width=92%}

### Governance at query time

The Governance model section turns the side box in the diagram into a table of five controls with what to decide, which metadata field carries each, and where it is checked. On every query the checks run in a fixed order: resolve the asker's groups from the identity provider, build a filter from classification, access groups and lifecycle state, retrieve and rerank inside that filter, cite document IDs and versions in the answer, and log the filter and the retrieved and cited IDs. Four permission rules make this hold up: filter inside the search, resolve groups at query time, deny by default, and agree a revocation target with the client's security team.

### Scoring progress

The Maturity model subsection scores five dimensions (sources mapped, metadata coverage, permission correctness, evaluation coverage, freshness) at four levels (ad hoc, defined, managed, measured). Each level describes something a reviewer can check, such as an inventory, a coverage report or a test run. A dimension sits at the highest level that is fully true; a score without evidence drops a level; the overall level is the lowest dimension. Targets are set per phase: at the crawl exit, every dimension at level 2, and permission correctness and evaluation coverage at level 3 for the pilot.

## 5. Key decisions and trade-offs

- **Technology-agnostic.** The method outlives any one vendor and fits whichever cloud the client runs. The cost is that it cannot be run as software, and the platform section still has to name products and prices, which date (they were last checked on 1 January 2027, and the section says so and links its sources).
- **Assessment before architecture.** Phase 0 ends in a current-state map and a backlog, not a design. A client who wants a diagram in week one has to wait for it: the playbook tells the architect not to design until Phase 0 is done.
- **Governance checked on every query.** This catches reclassification, team moves, supersession and deletion that happen after indexing. It costs a sync job for access lists, a lifecycle sync, and an audit log the client has to own and retain.
- **Lowest-dimension maturity score.** One weak dimension sets the overall level, so a client sees "level 1" even when most of the work is done. The playbook accepts that, because one permission leak is enough to lose users' trust.
- **People fill in only some fields.** The metadata backfill lets a script propose type, department, dates, version and entities, and leaves title, author, classification and source-of-truth decisions to owners. `last_reviewed_date` stays empty until a person has read the document, so the backfill looks worse at first but the lifecycle rules have real dates to work with.
- **An invented worked example.** Northwind Forge shows the form and order of the deliverables without disclosing a client. It cannot show findings from a real engagement.
- **Tests on prose.** The checks catch drift that a reader would notice (an American spelling, a broken link, a maturity dimension missing from the scorecard, a percentage without a source). They cannot check whether the advice is right; that still needs a reviewer.

## 6. In use

### The worked example, end to end

Northwind Forge is assessed first. The readiness pass, run once per intended use case, scores the same corpus very differently by goal:

| Use case | Readiness | Why |
|---|---|---|
| `troubleshooting-assistant` | Low | The knowledge that matters most lives in people, not documents; recency and equipment linkage are weak |
| `engineering-spec-lookup` | Medium | Drawings exist but are scanned images with no metadata |
| `qa-compliance-retrieval` | Medium-high | Quality records are structured and authoritative; tagging and controlled-copy discipline are the gaps |

That finding reorders the roadmap: the highest-value use case is the least ready, so early work becomes capturing troubleshooting knowledge through a structured intake while the pilot runs on quality records. The platform recommendation is Bedrock Knowledge Bases on AWS with private networking and hybrid retrieval, with the reasons and the alternatives set out (managed over assembled because Northwind has no ML platform team; AWS because its identity and back office already sit there; hybrid because part numbers and spec codes must match exactly).

The maturity scorecard for the pilot's sources, as it appears in `worked-example.md`:

| Dimension | Now | Crawl target | Owner of the gap |
|---|---|---|---|
| Sources mapped | 2 | 2 | Knowledge-management lead |
| Metadata coverage | 1 | 2 | Quality manager |
| Permission correctness | 1 | 3 | IT security |
| Evaluation coverage | 1 | 3 | Platform team |
| Freshness | 1 | 2 | Knowledge-management lead |

The overall level is 1, set by the four dimensions at 1, and the five rows are the crawl-phase backlog. The worked example's own table also gives the evidence and the gap for each row; it is shortened here.

### The checks, run on this repository

Run from the repository root on 1 January 2027, after the platform section was rechecked:

```text
$ python3 scripts/check_style.py
style check passed

$ python3 -m unittest discover tests
...................................
----------------------------------------------------------------------
Ran 35 tests in 0.008s

OK
```

To show what the checker reports, a scratch copy of the repository had three faults put into `playbook.md`: an em dash in the Phase 0 heading, and the American spellings of "normalisation" in the reference architecture diagram and "prioritise" in the historical data section. Running the checker on that copy printed:

<!-- check_style: skip-next-block -->
```text
$ python3 scripts/check_style.py
playbook.md:17: em dash: use a colon, comma or brackets
playbook.md:48: American spelling 'normalization': use 'normalisation'
playbook.md:248: American spelling 'prioritize': use 'prioritise'
3 style problem(s) found
```

It exits with status 1 when it finds anything and 0 when it does not.

## 7. Quality

The spec is the `groundwork` page in the AI Portfolio Projects database in Notion. It lists nine contents items and names governance as one of the five parts of the architect's job. All ten are done; `PROGRESS.md` has the item-by-item table with the date each was finished.

The 35 tests run with `python3 -m unittest discover tests` and need nothing outside the standard library:

| File | Tests | What they check |
|---|---|---|
| `test_check_style.py` | 9 | The checker reports em dashes and American spellings with the right line and British form, checks fenced blocks, skips only a block marked for skipping (used for the quoted output in section 6), passes British lookalikes, and every document in its list passes |
| `test_readme_links.py` | 5 | Every relative link in the README points to a file, the README links the playbook, worked example, progress, changelog and this dossier's PDF, and it has Status and Known limits sections |
| `test_maturity_model.py` | 5 | The model has four numbered levels and the five dimensions with a real description in every cell; the worked example scores the same dimensions with valid levels and targets no lower than the current score |
| `test_mistakes_sources.py` | 6 | The Big-bang rollout item states figures, links its sources over https, keeps a source in every sentence that gives a percentage, and names a year |
| `test_platform_section.py` | 7 | The platform section says when its products and prices were last checked, links the vendor pages it used over https, uses Microsoft's current name for its search service, and gives the hybrid-search limit of S3 Vectors; the worked example explains why hybrid retrieval rules that store out |
| `test_dossier.py` | 3 | This dossier has its nine numbered sections in order, every image it uses exists, and its reference architecture source matches the diagram in `playbook.md` |

Most of these tests were written to fail on the text they replaced (the Fixed list in `PROGRESS.md` records which). Nothing runs them automatically: the repository has no CI. The checks cover consistency and style. Whether the method is sound is checked by review, and the worked example is the main way a reader can test it against their own situation.

## 8. Status and limits

**Works.** All ten spec items: the five-part method, the reference architecture and governance model with diagrams, the metadata standard with a before/after example, the roadmap and scored maturity model, sourced pilot-failure figures, and the worked example with a scorecard.

**Limits.**

- The pilot-failure figures are a 2024 forecast and a 2025 survey. They will date, and Gartner's is a forecast rather than a measured rate.
- The worked example is invented and condensed. It shows the form and order of the deliverables, not findings from a real engagement.
- The platform section names products, limits and cost points as checked on 1 January 2027. They will date, so the section links its sources and asks for a recheck before a client sees a recommendation.
- The readiness pass points to the `readiness` CLI in the companion `enterprise-ai-architect-application` repository. The dedicated scanner and governance layer mentioned as companion projects (working names `litmus` and `steward`) are planned but not started.
- No CI runs the style check or the tests.

**Next.** Keep the platform section and the pilot-failure figures current.

## 9. Stack and links

- **Documents:** Markdown, with Mermaid for diagrams (GitHub renders both).
- **Checks:** Python 3.9 or later, standard library only (`re`, `pathlib`, `unittest`).
- **This dossier:** pandoc 3 with the WeasyPrint engine, diagrams rendered by `@mermaid-js/mermaid-cli`. Rebuild with `docs/dossier/build.sh`.
- **Repository:** [github.com/richardhealy/knowledge-architecture-playbook](https://github.com/richardhealy/knowledge-architecture-playbook)
- **Read next:** `playbook.md` from "The one thing to internalise first" and Phase 0, then `worked-example.md`. The playbook's last section, "How to use this playbook", is the five-step version of the whole method.
- **Companion projects:** `enterprise-ai-architect-application` (the `readiness` CLI used in Phase 0) and `quarry` (a measured advanced-retrieval foundation).
