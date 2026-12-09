# Lex Alterna

A counterfactual US legal system: public-law baseline, amendment overlays, RAG evals and a knowledge graph. A personal learning project.

> **Not legal advice.** Lex Alterna is a learning and research experiment. Nothing in this repository is legal advice, and the "world" law described here is fictional.

## Purpose

Lex Alterna takes the legal system of the United States, changes the rules, and explores what follows. The real, public law is kept as an unchanged **baseline**. The world's changes are kept as a separate, versioned layer of **amendments** on top of it. Downstream policy effects are modeled with public statistics; those models rest on written-down assumptions and are not predictions.

## Design: baseline plus overlay

- `corpus/baseline/` holds the real law (US Code, eCFR, doctrine summaries, and later case law), keyed by stable provision IDs such as `usc/18/1111` or `doctrine/…`. It is never edited to reflect the world.
- `world/amendments/` holds the world's changes as versioned **markdown files with YAML frontmatter**. Each amendment names the provision IDs it targets and the operation (`replace`, `insert`, or `repeal`). See [docs/GOALS.md](docs/GOALS.md) for precedence.
- The **world view** of the law is computed by applying the amendments to the baseline. This gives a clean diff between real law and world law, and that diff is what the retrieval experiments test.

## Goals

- **Learn US law** to an above-layman level: torts, rights, standing, procedure, and how the pieces fit together.
- **RAG that prefers the amended corpus over training weights.** Most models already "know" real US law. When the world changes a rule, the agent should retrieve and cite the amended version.
- **Ontologies and knowledge graphs.** Typed nodes (provisions, terms, senses, doctrines, rights, cases, statistics, amendments) and typed edges (amends, supersedes, cites, defines, and so on), so a change can be traced to what it touches. See [`ontology/`](ontology/README.md).
- **Decision models** such as AHP or weighted scoring, used to rerank retrieved content and to choose how to handle an ambiguous question: ask a clarifying question, answer every reading, or pick one and state the assumption.
- **Evaluation focused on multi-part questions and disambiguation.** Every eval item records its sub-questions and its possible readings, not just one gold chunk. See [`evals/`](evals/README.md).

## Roadmap

Each curriculum module (see [`docs/curriculum.md`](docs/curriculum.md)) is paired with one world-change experiment.

| # | Module | Suggested world-change experiment |
|---|--------|-----------------------------------|
| 1 | Constitution and federalism | Shift one power between the federal and state governments |
| 2 | Jurisdiction, standing and civil procedure | Loosen or tighten standing requirements |
| 3 | Torts | Comparative fault to contributory negligence (see the [example amendment](world/amendments/example-negligence-contributory.md)) |
| 4 | Contracts basics | Change a formation or enforceability rule, e.g. consideration |
| 5 | Criminal law and procedure | Change a mens rea requirement or an exclusionary-rule exception |
| 6 | Individual rights (1st, 4th, 5th, 14th Amendments) | Change a Fourth Amendment warrant exception |
| 7 | Administrative law | Change the standard of judicial review of agency action |

Build order for the system (detail and success bar in [`docs/GOALS.md`](docs/GOALS.md)):

1. Write the eval set before the pipeline, starting with about 50 torts items (agents may draft; user owns gold). Include real-vs-world items.
2. Ingest **torts-first** baseline material: doctrine/common-law sources (Restatement-style public summaries) and case law via CourtListener. **US Code Title 18 is federal criminal law** — ingest it with the criminal module, not as the torts bootstrap.
3. Stand up the local baseline retriever with **Podman** + Postgres/pgvector; add hybrid BM25, embeddings, and a reranker one layer at a time. Cloud agents: defer DB or use SQLite.
4. Add the amendment overlay and measure precedence against the first success bar (20 real-vs-world items, ≥80% hits@1 with world text vs no-amendment baseline).
5. Add the ontology and graph, then decision-model reranking and disambiguation.

## Layout

```
corpus/baseline/     Real public law, keyed by stable provision IDs
world/amendments/    Versioned world changes (markdown + YAML frontmatter)
ontology/            Knowledge-graph schema
evals/               Eval schema and eval items
data/SOURCES.md      Public data sources
docs/curriculum.md   Learning modules
docs/GOALS.md        Goals, near-term focus, success bar
docs/BOT.md          Bot conventions
compose.yml          Local Postgres + pgvector (Podman)
src/lexalterna/      Python package (ingest, retrieve, graph, evals stubs)
```

## Data

Only public data is used. Sources are listed in [`data/SOURCES.md`](data/SOURCES.md).

## License

The code in this repository is licensed under the [MIT License](LICENSE). The source legal texts (the US Code, the Code of Federal Regulations, federal court opinions) are works of the US government and are in the public domain.
