# Lex Alterna: project goals

## What this is
A counterfactual US legal system. Real public law is the immutable baseline
(`corpus/baseline/`, keyed by stable provision IDs like `usc/18/1111`). The "world"
is a versioned layer of amendments on top (`world/amendments/`). We change rules,
then model downstream effects using public statistics. Personal learning
project: public data only, nothing about the owner's employer or work.

## Why it exists
1. Learn US law to a solid above-layman level: structure, federalism,
   jurisdiction and standing, torts, contracts, criminal law, individual
   rights, admin law (`docs/curriculum.md`).
2. Learn retrieval engineering that holds up when the corpus contradicts the
   model's training. When world law differs from real law, the system must
   answer from the corpus and cite the provision, never from memory.
3. Learn ontology and knowledge-graph design (`ontology/schema.yaml`): typed
   nodes and edges such as amends, supersedes, cites, defines, has_sense.
4. Learn decision models (weighted scoring, AHP) for reranking and for choosing
   how to handle ambiguity.

## The hard problems we care about most
- **Multi-part questions:** decompose, retrieve per part, answer every part.
- **Disambiguation:** find the plausible readings (tort vs crime, federal vs
  state, real vs world law), then decide whether to ask, answer all readings,
  or pick one and state the assumption.

The graph proposes readings; the decision model chooses what to do with them.

## How we work
- Evals come before pipelines. `evals/schema.yaml` defines items with parts,
  gold provision IDs, ambiguity axes, and expected behavior. Every change to
  retrieval should be measured against them.
- Baseline first, then add one layer at a time: chunk + embed + pgvector,
  then hybrid BM25, reranker, structure-aware chunking, defined-term entities,
  supersedes edges, graph expansion, decision model. Measure what each adds.
- Metrics: hits@1, hits@5, decomposition accuracy, per-part recall,
  completeness, reading recall, behavior-choice accuracy, answer correctness.
- Local stack: Python 3.12, Postgres + pgvector (`docker-compose.yml`).
- Never edit `corpus/baseline/` by hand; world changes go in `world/amendments/`.
- Keep it simple and readable; this is a learning project, so prefer clear
  code and written reasoning over clever abstractions.
- Record design decisions in the Notion project page's Decisions section and
  experiment results in its Experiment log.

## Not goals
Legal advice, production readiness, covering all 50 states, or predictive
accuracy. Policy effects are explicit models built on stated assumptions.
