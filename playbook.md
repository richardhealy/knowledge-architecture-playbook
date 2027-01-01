# Enterprise Knowledge Architecture Playbook

A repeatable method for turning decades of unstructured organisational knowledge into an AI-ready knowledge base, and for designing the system that serves it. Written for the work that should happen *before* a line of pipeline is built: assessment, information architecture, governance, platform choice, and roadmap.

This is the realised form of the `groundwork` spec. The companion `worked-example.md` applies the whole method to a fictional manufacturer.

---

## The one thing to internalise first

Enterprise RAG projects rarely fail on the model. They fail on information architecture and governance: documents are stale or duplicated, access control never reaches the retrieval layer, chunks lose their table and section context, metadata is missing or inconsistent, and evaluation only ever tests the questions that were always going to work. The managed platforms (Bedrock Knowledge Bases, Foundry IQ (Azure AI Search), Vertex) all retrieve whatever they are handed. None of them decide what is authoritative, who may see it, or whether it is still true.

So the work that moves the needle is upstream of retrieval. This playbook spends most of its effort there on purpose.

---

## Phase 0: Assessment (before designing anything)

Audit what exists before recommending a system. Five inventories:

1. **Knowledge-source inventory.** Every place knowledge lives: file shares, SharePoint, ERP/MES, email, drawings, tribal knowledge in people's heads. For each: owner, format, volume, sensitivity, update frequency, and whether it is the source of truth.
2. **Data-source inventory.** Structured systems and, increasingly, machine and sensor data: schemas, refresh cadence, access path.
3. **Process maps.** How work actually flows through each department, so retrieval can be organised around real processes rather than folder structures.
4. **Use-case capture.** The questions people actually need answered, grouped by who asks and how often. This is what readiness gets measured against.
5. **Readiness pass.** Run a goal-driven readiness scan per intended use case, producing a per-document and corpus-level verdict and a remediation backlog. The `readiness` CLI in the companion `enterprise-ai-architect-application` repository does this: `readiness scan <folder> --goal "<use case>"` scores each document from 0 to 100 against the goal and gives a corpus score, a coverage map, the top gaps and a prioritised remediation backlog. Run it once per use case. Without a tool, scoring a sample of documents by hand against the same goal still gives a usable answer.

Output of Phase 0: a current-state map and a prioritised remediation list, not an architecture diagram. Resist the urge to design before this is done.

---

## Information architecture

The retrievable unit of an enterprise is not "a document," it is "a thing the business cares about, described by documents." Design that model explicitly.

- **Taxonomy and ontology.** Name the entities (departments, processes, equipment, products, materials, failure modes, procedures) and the relationships between them. This is what lets retrieval answer "what procedures touch this machine" rather than only "find documents similar to this query."
- **Metadata schema.** A required core set on every document: title, document type, owning department, author, created and last-reviewed dates, version, source-of-truth flag, sensitivity/classification, and the entities it describes (equipment, process, product). Optional fields per type.
- **Document standards.** A "good document" definition: a clear title, headings, tables kept as tables, no uncontrolled duplicate copies, and the metadata above. Provide a template and a controlled vocabulary so new knowledge enters clean.
- **Source-of-truth model.** For every topic, one authoritative document, with everything else marked as derived or superseded. Conflicting "truths" are the fastest way to lose user trust.

---

## Reference AI architecture

A technology-agnostic blueprint. Each stage is a place to make a deliberate decision, not a fixed product.

```mermaid
flowchart TD
  A[Sources: file shares, SharePoint, ERP/MES, drawings, sensor data] --> B[Ingestion + normalisation]
  B --> C[Metadata enrichment + classification]
  C --> D[Document-type-aware chunking]
  D --> E[Index: hybrid dense + keyword]
  E --> F[Retrieval: hybrid + rerank]
  F --> G{Query type}
  G -->|relational / multi-hop| H[Knowledge graph traversal]
  G -->|structured + narrative| I[Structured query + retrieval]
  G -->|simple lookup| J[Direct retrieval]
  H --> K[Synthesis with citations]
  I --> K
  J --> K
  K --> L[Guardrails + human-in-the-loop]
  C -.governs.-> M[Governance: classification, permissions, lifecycle, provenance, audit]
  M -.enforced at.-> F
  F --> N[Evaluation + observability: retrieval quality, faithfulness, permission correctness, cost]
```

The two stages teams skip, and must not: **governance enforced at retrieval time** (not just at ingest, because permissions and document validity change after indexing), and **evaluation that measures retrieval quality separately from answer quality**, including permission correctness and cost per query, not just happy-path answers.

---

## Governance model

The reference architecture shows governance as a side box that governs enrichment and is enforced at retrieval. This section fills in that box. It covers five controls: classification, permissions, lifecycle, provenance and audit. For each one, agree with the client what it means for them, which metadata fields carry it, and where it is checked.

Most of these controls have two halves: the fields are set at ingest and checked again on every query. The second half is needed because the facts behind the fields change after indexing. Documents are reclassified, people change teams, procedures are superseded and files are deleted. If the check only runs at ingest, the index keeps serving the old state until the next full re-index.

| Control | What to decide | Carried by | Checked at |
|---|---|---|---|
| Classification | the sensitivity levels, and who may assign each | `classification` | ingest (assigned), retrieval (filter) |
| Permissions | which roles and departments see which classifications, plus per-document exceptions from the source system | `owning_department`, `classification`, optional `access_groups` | retrieval, inside the search |
| Lifecycle | the review interval per document type, what happens when it lapses, how supersession and deletion reach the index | `last_reviewed_date`, `version`, `supersedes`, `source_of_truth` | ingest, a scheduled sync, retrieval |
| Provenance | what every chunk and every answer must trace back to | document ID, `version`, source location, ingestion time | ingest (stamped on chunks), answer (cited) |
| Audit | what each query logs, who may read the log, how long it is kept | the audit log | every query |

On every query, the retrieval-time checks run in this order:

```mermaid
flowchart LR
  Q[Query + asker identity] --> G[Resolve groups from identity provider]
  G --> F[Build filter: classification, access groups, lifecycle state]
  F --> R[Hybrid retrieval + rerank inside the filter]
  R --> A[Answer cites document IDs and versions]
  R --> L[Audit log: filter applied, retrieved and cited IDs]
  A --> L
```

**Classification.** Keep the scale short. Four levels (for example public, internal, confidential and restricted) are enough for most organisations. Derive the level at ingest from where the document lives when that location is already access-controlled, and send anything that cannot be classified to a review queue. Until someone reviews it, treat an unclassified document as the highest level.

**Permissions.** Four rules make permission-aware retrieval hold up in practice:

1. Apply the permission filter inside the search, so ranking only ever sees documents the asker may read. Filtering after retrieval causes two problems: the top results can all be removed, leaving a poor answer with no explanation, and counts, snippets or "access denied" notices can reveal that a restricted document exists.
2. Resolve the asker's groups from the identity provider at query time. A copy taken at ingest goes out of date as soon as someone moves team.
3. Deny by default. A document whose access metadata is missing or unreadable is excluded until it is fixed.
4. Agree with the client's security team how quickly a revoked permission must take effect in the knowledge base, then set the access-sync schedule to meet that figure.

Managed platforms differ in how much of this they handle. Most offer metadata filters at query time. Find out whether the platform also syncs access lists from the source systems, or whether keeping `access_groups` current is left to you.

**Lifecycle.**

- Set a review interval per document type (for example 12 months for procedures and 24 for reference material). When `last_reviewed_date` passes it, notify the owner, and decide whether overdue documents are flagged in answers, ranked lower or excluded.
- When a new version is published with `supersedes` set, remove the old version from the default index on the same sync. Keep superseded versions searchable only for people who need the history, such as quality auditors.
- Deleting a document at source must remove its chunks and embeddings from the index. Retention rules and legal holds apply to the index and the audit log in the same way they apply to the source.

**Provenance.** Stamp every chunk with its document ID, version, source location and ingestion time, and have every answer cite the documents and versions it used. Users can then check the source, reviewers can trace a wrong answer back to the chunk that caused it, and the system can re-check permissions and lifecycle against those IDs before the answer is shown.

**Audit.** For each query, log who asked and when, the query text (subject to the client's privacy rules), the filter that was applied (the asker's resolved groups and the lifecycle constraints), the IDs of the chunks retrieved and the IDs cited in the answer. Log IDs rather than content, so the audit log does not become a second copy of restricted material. Decide who may read the log and how long it is kept.

**Ownership.** Each control needs a named owner on the client side. One workable split: document owners keep metadata and review dates current; a knowledge-management lead or data steward owns the classification scheme and the review queue; the security team owns the access model and the revocation target; the platform team owns the sync jobs and the audit log. Record it as a RACI before the pilot starts.

**Testing.** Test governance with a fixed test set, in the same way as retrieval quality. For permissions, create test users with known scopes and write queries whose best answers sit in documents some of those users may not see. The test passes only if no answer uses a document its asker cannot read. For lifecycle, write queries where a superseded version is the closest match; the answer must come from the current version or say that nothing was found. Run both suites on every change to the index, the sync jobs or the access model.

**Outputs of this step:** the classification scheme, an access matrix (roles by department by classification), a lifecycle policy per document type, the provenance fields, an audit-log specification, the ownership RACI and the governance test set.

---

## Platform and technology selection

A decision framework, not a single answer.

- **Anchor on the cloud the organisation already runs.** The authentication, networking, and compliance integration of staying on one cloud outweighs model or feature differences. AWS shop, lean Bedrock Knowledge Bases; Microsoft 365 and Azure shop, lean Foundry IQ (Azure AI Search), as Microsoft's documentation now names it, plus Azure OpenAI in Microsoft Foundry.
- **Managed vs assembled.** Managed RAG (Bedrock Knowledge Bases, Foundry IQ) removes most of the pipeline and the need to operate a vector store; the trade is flexibility and some lock-in. Assemble your own (a vector store such as Qdrant or Weaviate, an orchestration layer, a reranker, RAGAS) only when a real requirement demands the control. Most teams should start managed.
- **IP-sensitive or air-gapped.** For an organisation that will not let its proprietary knowledge leave its boundary, prefer private-network deployment, and keep a self-hostable option (such as Onyx) on the table. Make this an explicit requirement early, because it constrains everything downstream.
- **Cost realities.** Watch the standing costs, the long-context billing cliff (retrieving too much context per query is the silent cost driver), and prompt/context caching, which materially cuts repeat-query cost. A managed vector store can carry a monthly baseline even at zero traffic, depending on how its minimum capacity is set; check the provider's current capacity and pricing pages rather than an old figure. Low-cost vector storage changes that math but has limits of its own: Amazon S3 Vectors, generally available since 2 December 2025 and selectable as the vector store for a Bedrock knowledge base, is billed for what is uploaded, stored and queried, and AWS says it cuts those costs by up to 90%, but it does semantic search only, with no hybrid (keyword) search, and allows 1 KB of custom metadata and 35 metadata keys per vector. If exact-match terms such as part numbers or spec codes matter, or documents carry rich permission metadata, it is the wrong store for that corpus.

Products and prices in this section were last checked on 1 January 2027, against [AWS's S3 Vectors announcement](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-vectors-generally-available), the [S3 Vectors with Bedrock Knowledge Bases guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-bedrock-kb.html) and [Microsoft's Foundry IQ (Azure AI Search) overview](https://learn.microsoft.com/en-us/azure/search/search-what-is-azure-search). Recheck them before putting a recommendation in front of a client, because names, limits and prices move faster than the rest of this playbook.

The output is a recommendation with reasons, plus the two or three alternatives and why they were not chosen. That reasoning is the deliverable, more than the pick itself.

---

## Metadata and document standards (concrete)

Recommended core metadata, every document:

| Field | Why it matters |
|---|---|
| title, type | retrieval filtering and display |
| owning_department | scope and access |
| author, created_date, last_reviewed_date | freshness and trust |
| version, supersedes | lifecycle and conflict resolution |
| source_of_truth (bool) | authority |
| classification | governance and permission trimming |
| entities (equipment / process / product) | the ontology link that powers relational retrieval |

The "good document" standard: real title, headings, tables preserved as tables, one controlled copy, complete core metadata. Provide a one-page template and put it where new documents are created, so the corpus improves at the source rather than only in cleanup.

**Before and after.** Here is one document taken through the standard: a machining process sheet of the kind most manufacturers keep on file shares. The part, machines and people are invented.

Before, as the ingestion job finds it:

```text
\\fs02\Production\Cell 4\Old\PS-114 rev C FINAL (2).docx
  file properties   last saved by "jsmith", modified 2023-11-02
  other copies      \\fs02\Production\Cell 4\PS-114 rev C.docx (same text)
                    \\fs01\Quality\Process sheets\PS-114.pdf (rev B)

PROCESS SHEET
Part BH-220   Rev C
Op  Description        Tool   Speed  Feed
10  Face               CNMG   220    0.20
20  Rough turn OD      CNMG   220    0.25
30  Finish turn bore   DCMT   260    0.08
Note: L-07 only, L-05 won't hold the bore tolerance (ask Dave)
```

"PROCESS SHEET" is bold body text rather than a heading, and the operations are lined up with tabs rather than held in a table. What the pipeline can make of it:

- **Title.** "PROCESS SHEET", the same as every other process sheet, so it says nothing in a result list or a citation.
- **Version.** Three copies at two revisions, with nothing saying which is current. The rev B PDF still gives 0.12 mm/rev for op 30, and the two rev C copies take two of the top results with the same text.
- **Freshness.** The only date is when someone last saved a copy, which says nothing about whether anyone has checked the content.
- **Access.** There is no classification, so under the Governance model above it is treated as the highest level until someone reviews it, and most people cannot retrieve it at all.
- **Structure.** Chunked as running text, a line such as `30  Finish turn bore  DCMT  260  0.08` reaches the model without its column headings or units, so a question about the bore finish feed can be answered with the speed, or with another operation's row.
- **Equipment.** Lathe L-07 appears only in a free-text note. Nothing links the sheet to the machine, so "which procedures apply to L-07?" misses it.

After, as the one controlled copy, with the core metadata as front matter:

```markdown
---
title: "PS-114 Bearing housing BH-220: turning operations"
type: process_sheet
owning_department: Manufacturing Engineering
author: J. Smith
created_date: 2016-09-05
last_reviewed_date: 2026-10-20
version: C
supersedes: B
source_of_truth: true
classification: internal
entities:
  equipment: [L-07]
  process: [turning]
  product: [BH-220]
---

# PS-114 Bearing housing BH-220: turning operations

## Scope

Part BH-220, rev C. Machine: lathe L-07 only, because L-05 cannot hold the bore tolerance.

## Operations

| Op | Description | Tool | Speed (m/min) | Feed (mm/rev) |
|---|---|---|---|---|
| 10 | Face | CNMG | 220 | 0.20 |
| 20 | Rough turn OD | CNMG | 220 | 0.25 |
| 30 | Finish turn bore | DCMT | 260 | 0.08 |

## Change history

| Version | Date | Change |
|---|---|---|
| C | 2021-03-14 | Op 30 feed cut from 0.12 to 0.08 mm/rev |
| B | 2018-04-11 | Op 20 tool changed to CNMG |
| A | 2016-09-05 | First issue |
```

The other two copies leave the default index: the rev C duplicate is deleted, and the rev B PDF is marked superseded, so only people who need the history (such as quality auditors) still see it. Front matter is just one way to carry the fields. In SharePoint they would be site columns, and in a document management system its own properties. What matters is that every core field is filled in and the ingestion job can read it.

What changes for retrieval:

| Question | Before | After |
|---|---|---|
| "What feed do we use to finish the BH-220 bore?" | Can come back as 0.12 from rev B, or as a number without its column heading | 0.08 mm/rev from the current copy, cited as PS-114 rev C. With document-type-aware chunking the operations table stays one chunk, headings included |
| "Which procedures apply to lathe L-07?" | Misses PS-114, because L-07 is only in a free-text note | Finds it through `entities.equipment`, as a metadata filter or a graph edge |
| "Is this still right?" | Cannot tell: the only date is a file save | Reviewed on 2026-10-20, and flagged to the owner when the review interval for process sheets runs out |
| Who can retrieve it | Almost nobody, until someone classifies it | Everyone with internal access |

**Who fills in which field.** Backfilling a large corpus by hand is not realistic, but a script can propose most fields and only a few need a person:

- Derive with a script: `type` (from the folder or the template the file came from), `owning_department` (from the share), `created_date` (from the change history or title block, else the earliest copy found), `version` (from the file name or title block, checked across the copies) and `entities` (part numbers, machine IDs and process names matched against the ERP item master and the equipment register).
- Have the owner confirm: `title` where the document has none, `author` (file properties record who last saved a copy, which is often someone else), `classification` (suggested from where the file lives), and `source_of_truth` and `supersedes` (which copy wins).
- Leave `last_reviewed_date` empty until the owner has read the document, and count an empty value as overdue. Stamping it during the backfill makes every stale document look freshly checked, and the lifecycle rules in the Governance model then have nothing to work with.

---

## Historical and future (sensor) data

- **Historical documents.** Triage by the readiness scan: OCR the scanned set, deduplicate, designate source-of-truth, backfill the minimum viable metadata. Do not try to perfect everything; prioritise by use-case value.
- **Future machine and sensor data.** Plan for it as a first-class, separate modality: time-series and telemetry stored and queried differently from documents, joined at answer time (structured query for the number, retrieval for the narrative). Designing the metadata and entity model now so a machine reading links to the equipment it came from is what makes the future integration cheap rather than a re-platform.

---

## Roadmap and maturity model

Crawl, walk, run. Each phase ships value and de-risks the next.

- **Crawl (foundation).** Phase 0 assessment, information architecture and standards agreed, governance model defined, readiness remediation begun, one high-value use case piloted on a managed stack with evaluation in place.
- **Walk (expand).** Broaden sources, enforce permission-aware retrieval, add the relational (graph) and structured-data paths where use cases need them, stand up observability and a feedback loop.
- **Run (operate).** Continuous ingestion and freshness, online evaluation and drift monitoring, cost governance, and a maintenance model the internal team owns.

### Maturity model

The roadmap says what to do in each phase. The maturity model gives the client a way to say where they are and to check progress at each phase gate. It has five dimensions, each with four levels. Each level describes something a reviewer can check, such as an inventory, a coverage report or a test run, so a score can be checked by someone other than the person who gave it.

| Dimension | 1 Ad hoc | 2 Defined | 3 Managed | 4 Measured |
|---|---|---|---|---|
| **Sources mapped** | Nobody holds a list of where knowledge lives. Each team knows its own shares and systems. | The Phase 0 knowledge-source inventory exists, with owner, format, volume and sensitivity for every source. | Every source a live use case draws on has a named owner, each topic has one designated source of truth, and derived or superseded copies are marked. | New sources reach the index only through an intake step (owner, classification, source-of-truth decision), and the inventory is reviewed on a set schedule. |
| **Metadata coverage** | Documents carry only what the authoring tool added, such as file name and modified date. | The core schema and controlled vocabulary are agreed, and a backfill has started on the documents the first use case needs. | Every indexed document in a live use case has all required core fields, and a document missing one goes to a review queue instead of the index. | Core-field coverage is reported per source and per document type, and new documents get their fields at creation through the template. |
| **Permission correctness** | Access is checked in the front end or not at all, so the knowledge base can return anything it has indexed. | The access matrix (roles by department by classification) is agreed, and every indexed document is classified, with unclassified documents treated as the highest level. | The permission filter runs inside the search, groups are resolved from the identity provider at query time, and the governance permission test set passes with no leaks. | The permission test set runs on every change to the index, the sync jobs or the access model, and the time for a revocation to take effect is measured against the agreed target. |
| **Evaluation coverage** | Quality is judged by trying a few questions in a demo. | Each use case has a fixed test set drawn from use-case capture, including questions the system should decline, and retrieval is scored separately from answers. | The test set runs on every change to chunking, the index, retrieval settings or the model, measuring retrieval quality, faithfulness, permission correctness, latency and cost per query, and a regression blocks the release. | Sampled live traffic and user feedback are evaluated online, failing live questions are added to the test set, and drift is tracked over time. |
| **Freshness** | The index was loaded once, and nobody knows how old its content is. | A review interval is set per document type, `last_reviewed_date` is recorded, and the share of overdue documents is known. | A scheduled sync applies supersession and deletion to the index on its next run, and overdue documents are flagged, ranked lower or excluded as the lifecycle policy says. | The time from a change at source to the same change in the index is measured against a target, and owners of overdue documents are notified automatically. |

**How to score.**

- A dimension sits at the highest level whose description is fully true, with every level below it also true. Partly true counts as the level below.
- Score against the sources and documents the use case in question draws on. Scores differ by use case: metadata coverage can be at 3 for quality records and at 1 for scanned drawings in the same organisation.
- Write down the evidence for each score (the inventory, the coverage report, the date of the last test run). With no evidence, record the level below.
- The overall level is the lowest of the five dimension scores. An average would let good metadata coverage hide a permission leak, and one leak is enough to lose users' trust.

**Targets per phase.**

- **Crawl exit:** every dimension at level 2, and permission correctness and evaluation coverage at level 3 for the pilot use case, because the pilot puts real users in front of the system.
- **Walk exit:** every dimension at level 3 for every live use case.
- **Run:** level 4 on the dimensions the client chooses to invest in, starting with permission correctness and evaluation coverage.

Re-score at every phase gate. The gaps between the current scores and the next phase's targets, each with an owner, become the backlog for that phase.

**Output of this step:** a scorecard per use case (dimension, current level, evidence, target for the next phase, owner of the gap). `worked-example.md` shows one.

---

## Mistakes to avoid

- Building before assessing. The assessment is the cheapest risk reduction available.
- Treating access control as a frontend concern. If permissions do not propagate into retrieval, the system will answer using documents the asker was never allowed to see.
- Letting chunking destroy structure. Tables and sections carry the meaning in technical documents.
- Happy-path evaluation. Measure retrieval quality, faithfulness, permission correctness, latency, and cost per query, not just whether the demo question works.
- Over-retrieval. Pulling too much context per query is the silent driver of both cost and degraded answers.
- Big-bang rollout. A large share of enterprise AI pilots never reach production. In July 2024 Gartner forecast that at least 30% of generative AI projects would be abandoned after proof of concept by the end of 2025, because of poor data quality, inadequate risk controls, escalating costs or unclear business value ([Gartner press release, 29 July 2024](https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025)). The 2025 edition of S&P Global Market Intelligence's Voice of the Enterprise: AI & Machine Learning survey (1,006 IT and business respondents in North America and Europe, covering AI in general, not only generative AI) found that 42% of companies had abandoned most of their AI initiatives before production, up from 17% a year earlier, and that on average 46% of proofs of concept were scrapped before broad adoption ([S&P Global Market Intelligence, "AI experiences rapid adoption, but with mixed outcomes"](https://www.spglobal.com/market-intelligence/en/news-insights/research/ai-experiences-rapid-adoption-but-with-mixed-outcomes-highlights-from-vote-ai-machine-learning)). Two of Gartner's four causes, data quality and risk controls, are the information architecture and governance work this playbook puts first. Phased delivery against one high-value use case, with the crawl exit criteria met before the next use case starts, keeps a failed pilot small and cheap. Treat both figures as dated: the first is a forecast, the second a single year's survey, so check for newer numbers before quoting them to a client.
- No source of truth. Conflicting authoritative documents erode trust faster than any model error.

---

## How to use this playbook

1. Run Phase 0 and produce the current-state map, the remediation backlog and a first maturity scorecard.
2. Agree the information architecture, metadata schema, and document standard.
3. Define the governance model (classification, permissions, lifecycle, provenance, audit), following the Governance model section above.
4. Select the platform with the decision framework and document the reasoning.
5. Pick one high-value use case, build it on the chosen stack with evaluation, and use it to validate the architecture before expanding.

See `worked-example.md` for the whole method applied end to end.
