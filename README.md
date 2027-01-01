# Knowledge Architecture Playbook

A repeatable method for making decades of unstructured organisational knowledge AI-ready, and for designing the knowledge-base system that serves it. Built for the architect's job: assessment, information architecture, governance, platform selection, and roadmap, before any build.

It is written for the person scoping an enterprise knowledge-base or retrieval (RAG) project for a client: an architect or consultant who has to say what to fix and in what order before anyone writes pipeline code. A client sponsor can read the worked example on its own to see what the deliverables look like.

## Why it exists

The premise: enterprise RAG fails on information architecture and governance, not on the model. Documents are stale or duplicated, permissions never reach the retrieval layer, tables lose their context when chunked, and evaluation only tests the questions that were always going to work. So the work that matters is upstream of retrieval, and that is where this playbook spends its effort.

## What is in the repository

| File | What it holds |
|---|---|
| [`playbook.md`](playbook.md) | The method and a technology-agnostic reference architecture: Phase 0 assessment, information architecture, reference AI architecture (Mermaid diagram), governance model, platform selection, metadata and document standards with a before/after example, historical and sensor data, roadmap and a five-dimension maturity model, mistakes to avoid, and a five-step "How to use this playbook". About 4,500 words. |
| [`worked-example.md`](worked-example.md) | The whole method applied end to end to Northwind Forge, an invented 300-person manufacturer, including a maturity scorecard. About 1,250 words. |
| [`PROGRESS.md`](PROGRESS.md) | Where the playbook stands against its spec, known issues, and what comes next. |
| [`CHANGELOG.md`](CHANGELOG.md) | Dated record of what changed. |
| [`docs/dossier/knowledge-architecture-playbook-dossier.pdf`](docs/dossier/knowledge-architecture-playbook-dossier.pdf) | The project dossier: what the playbook is for, the problem it addresses, the approach and the alternatives, diagrams of the method and the reference architecture, trade-offs, the worked example and the checks in use, quality, status and limits. Built from [`docs/dossier/dossier.md`](docs/dossier/dossier.md) by `docs/dossier/build.sh`. |
| [`scripts/check_style.py`](scripts/check_style.py) | Style checker for the four reader-facing documents (this README, the playbook, the worked example and the dossier). |
| [`tests/`](tests/) | Unit tests for the checker, for the links in this README, for the shape of the maturity model and the worked example's scorecard, for the sourced figures in Mistakes to avoid, for the platform section's check date, vendor links and S3 Vectors limit, and for the dossier's sections, images and diagram source. |

For a short account of the whole project, read the dossier. To read the method itself, start with "The one thing to internalise first" and Phase 0 in `playbook.md`, then read `worked-example.md` to see the outputs. The last section of the playbook, "How to use this playbook", is the short version of the whole method.

## Companion projects

It sits alongside other projects in the same portfolio. Two of them are built: a goal-driven document-readiness scanner (the `readiness` CLI in `enterprise-ai-architect-application`) and a measured advanced-retrieval foundation (`quarry`). A dedicated scanner (working name `litmus`) and a governance layer that enforces classification, permissions, lifecycle and provenance at retrieval time (working name `steward`) are planned but not started. The playbook does not depend on either: Phase 0 says how to run a readiness pass with or without a tool, and the Governance model section describes the controls on their own terms.

## Checking the style

The documents use British spelling and no em dashes. To check, from the repository root (Python 3.9 or later, no packages needed):

```
python3 scripts/check_style.py
python3 -m unittest discover tests
```

The first prints each problem with its file and line. The second also tests the checker itself, checks that every relative link in this README points to a file in the repository, checks that the maturity model describes every dimension at every level and that the worked example scores the same dimensions, checks that every figure in the Big-bang rollout item of Mistakes to avoid has a source link beside it, checks that the platform section says when it was last checked and links the vendor pages it used, and checks that the dossier has its nine sections, that its images exist and that its copy of the reference architecture diagram matches the playbook's. Nothing runs these automatically: there is no CI.

The dossier quotes the checker's output, which names American spellings. A fenced block that comes straight after the line `<!-- check_style: skip-next-block -->` is left out of the check for that reason; nothing else is skipped.

To rebuild the dossier PDF after changing `docs/dossier/dossier.md` (needs pandoc 3, WeasyPrint and Node for the Mermaid CLI):

```
PUPPETEER_EXECUTABLE_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" docs/dossier/build.sh
```

## Status

The spec is the `groundwork` page in the AI Portfolio Projects database in Notion: nine contents items, plus governance as one of the five parts of the architect's job. All ten are done. The last one finished was Mistakes to avoid (spec item 8), which now gives the pilot-failure figures with their sources: Gartner's July 2024 forecast that at least 30% of generative AI projects would be abandoned after proof of concept, and S&P Global Market Intelligence's 2025 survey finding that 42% of companies had abandoned most of their AI initiatives before production.

The project dossier exists as of 30 December 2026. The item-by-item table is in [`PROGRESS.md`](PROGRESS.md) and the history is in [`CHANGELOG.md`](CHANGELOG.md).

## Known limits

- The pilot-failure figures in Mistakes to avoid are a 2024 forecast and a 2025 survey. They will date, and Gartner's is a forecast rather than a measured rate.
- The worked example is invented and condensed. It shows the form and order of the deliverables, not findings from a real engagement.
- The platform section names products (Bedrock Knowledge Bases, Amazon S3 Vectors, Foundry IQ (Azure AI Search), Qdrant, Weaviate, Onyx), their limits and cost points as checked on 1 January 2027, with links to the vendor pages used. They will date.
- The dossier is a PDF built from markdown and is not rebuilt automatically. After a change to the playbook or the worked example, its summaries and test counts need checking by hand.
