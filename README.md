# Knowledge Architecture Playbook

A repeatable method for making decades of unstructured organisational knowledge AI-ready, and for designing the knowledge-base system that serves it. Built for the architect's job: assessment, information architecture, governance, platform selection, and roadmap, before any build.

It is written for the person scoping an enterprise knowledge-base or retrieval (RAG) project for a client: an architect or consultant who has to say what to fix and in what order before anyone writes pipeline code. A client sponsor can read the worked example on its own to see what the deliverables look like.

## Why it exists

The premise: enterprise RAG fails on information architecture and governance, not on the model. Documents are stale or duplicated, permissions never reach the retrieval layer, tables lose their context when chunked, and evaluation only tests the questions that were always going to work. So the work that matters is upstream of retrieval, and that is where this playbook spends its effort.

## What is in the repository

| File | What it holds |
|---|---|
| [`playbook.md`](playbook.md) | The method and a technology-agnostic reference architecture: Phase 0 assessment, information architecture, reference AI architecture (Mermaid diagram), governance model, platform selection, metadata and document standards with a before/after example, historical and sensor data, roadmap and a five-dimension maturity model, mistakes to avoid, and a five-step "How to use this playbook". About 4,300 words. |
| [`worked-example.md`](worked-example.md) | The whole method applied end to end to Northwind Forge, an invented 300-person manufacturer, including a maturity scorecard. About 1,250 words. |
| [`PROGRESS.md`](PROGRESS.md) | Where the playbook stands against its spec, known issues, and what comes next. |
| [`CHANGELOG.md`](CHANGELOG.md) | Dated record of what changed. |
| [`scripts/check_style.py`](scripts/check_style.py) | Style checker for the three reader-facing documents (this README, the playbook and the worked example). |
| [`tests/`](tests/) | Unit tests for the checker, for the links in this README, and for the shape of the maturity model and the worked example's scorecard. |

To read it, start with "The one thing to internalise first" and Phase 0 in `playbook.md`, then read `worked-example.md` to see the outputs. The last section of the playbook, "How to use this playbook", is the short version of the whole method.

## Companion projects

It sits alongside other projects in the same portfolio. Two of them are built: a goal-driven document-readiness scanner (the `readiness` CLI in `enterprise-ai-architect-application`) and a measured advanced-retrieval foundation (`quarry`). A dedicated scanner (working name `litmus`) and a governance layer that enforces classification, permissions, lifecycle and provenance at retrieval time (working name `steward`) are planned but not started. The playbook does not depend on either: Phase 0 says how to run a readiness pass with or without a tool, and the Governance model section describes the controls on their own terms.

## Checking the style

The documents use British spelling and no em dashes. To check, from the repository root (Python 3.9 or later, no packages needed):

```
python3 scripts/check_style.py
python3 -m unittest discover tests
```

The first prints each problem with its file and line. The second also tests the checker itself, checks that every relative link in this README points to a file in the repository, and checks that the maturity model describes every dimension at every level and that the worked example scores the same dimensions. Nothing runs these automatically: there is no CI.

## Status

The spec is the `groundwork` page in the AI Portfolio Projects database in Notion: nine contents items, plus governance as one of the five parts of the architect's job. Nine of those ten are done. One is partly done:

- Mistakes to avoid (spec item 8): the spec asks for the enterprise GenAI pilot-failure statistic, and the playbook only says the rate is high, with no figure or source.

The item-by-item table is in [`PROGRESS.md`](PROGRESS.md) and the history is in [`CHANGELOG.md`](CHANGELOG.md).

## Known limits

- The partly done spec item above.
- The worked example is invented and condensed. It shows the form and order of the deliverables, not findings from a real engagement.
- The platform section names products (Bedrock Knowledge Bases, Azure AI Search, Qdrant, Weaviate, Onyx) and cost points as they stood when it was written in June 2026. Apart from a spelling pass, it has not been revisited since.
- There is no project dossier yet. When it exists it will live under `docs/dossier/`; it is the last item under Next in `PROGRESS.md`.
