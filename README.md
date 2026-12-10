# Knowledge Architecture Playbook

A repeatable method for making decades of unstructured organizational knowledge AI-ready, and for designing the knowledge-base system that serves it. Built for the architect's job: assessment, information architecture, governance, platform selection, and roadmap, before any build.

- `playbook.md` — the method and a technology-agnostic reference architecture.
- `worked-example.md` — the whole method applied end to end to a fictional manufacturer.

The premise: enterprise RAG fails on information architecture and governance, not on the model. So the work that matters is upstream of retrieval, and that is where this playbook spends its effort.

It sits alongside other projects in the same portfolio. Two of them are built: a goal-driven document-readiness scanner (the `readiness` CLI in `enterprise-ai-architect-application`) and a measured advanced-retrieval foundation (`quarry`). A dedicated scanner (working name `litmus`) and a governance layer that enforces classification, permissions, lifecycle and provenance at retrieval time (working name `steward`) are planned but not started. The playbook does not depend on either: Phase 0 says how to run a readiness pass with or without a tool, and the Governance model section describes the controls on their own terms.
