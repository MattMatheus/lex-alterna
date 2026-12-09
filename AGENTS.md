# Guidance for coding agents

> **Start here:** read [docs/GOALS.md](docs/GOALS.md) for what this project is for and how we measure progress.
> Bot conventions: [docs/BOT.md](docs/BOT.md).

This file is for coding agents (for example Grok Build) working in this repository.

## What this project is

Lex Alterna is a personal learning project: a counterfactual "world" version of US law. Real public law is the baseline; the world's changes are a separate, versioned amendments layer. See [README.md](README.md).

## Layout

```
corpus/baseline/     Real public law, keyed by stable provision IDs. Never edited to reflect the world.
world/amendments/    The world's changes as versioned markdown (YAML frontmatter), plus an example.
ontology/            Knowledge-graph schema (node and edge types).
evals/               Eval schema and eval items (evals/torts/sample.yaml holds examples).
data/SOURCES.md      Public data sources.
docs/curriculum.md   Learning modules, each paired with a world-change experiment.
docs/GOALS.md        Project goals, success bar, near-term focus.
docs/BOT.md          Minimal conventions for the Grok bot.
src/lexalterna/      Python package: ingest/, retrieve/, graph/, evals/ (stubs).
compose.yml          Local Postgres with pgvector (Podman).
```

## Provision IDs

Every provision has a stable, lowercase ID built from its source and citation:

- US Code: `usc/<title>/<section>`, e.g. `usc/18/1111`. Subsections can be appended: `usc/18/1111/a`.
- eCFR: `cfr/<title>/<section>`, e.g. `cfr/28/35.104`.
- Constitution: `const/art/<article>/sec/<section>` or `const/amend/<amendment>`, e.g. `const/amend/4`.
- Cases: `case/<court>/<citation-slug>` (later).
- Doctrines (common-law / Restatement-style): `doctrine/…`, e.g. `doctrine/torts/negligence/comparative-fault`.

An ID identifies a provision, not a version. Whether a text is the real baseline or a world amendment is recorded by the layer it comes from and by the amendment that changed it. See [corpus/baseline/README.md](corpus/baseline/README.md).

## Rules

1. **The baseline is never edited.** Do not modify files under `corpus/baseline/` to reflect a world change. Every change to the law goes in `world/amendments/` as an amendment file.
2. **Amendments are append-only.** To revise an earlier world change, add a new amendment that supersedes it and mark the old one `status: superseded`.
3. **Public data only.** Use only public sources (see [data/SOURCES.md](data/SOURCES.md)). Do not add private or proprietary material anywhere in this repo.
4. **Not legal advice.** Keep the disclaimer in the README.
5. **Evals before pipeline changes.** When changing retrieval, run the eval set and report the metrics so the effect is measured.
6. Keep it modest. This is a starting point; prefer small, testable steps. Near-term focus is torts (see [docs/GOALS.md](docs/GOALS.md)).

## Local stack

Target: Postgres with pgvector, hybrid retrieval (BM25 plus embeddings), and a reranker. Use **Podman** on a laptop or other machine with a container runtime. Cloud agents have no containers — defer the DB or use a lighter path (SQLite / in-memory); see [docs/GOALS.md](docs/GOALS.md).

```bash
podman compose up -d            # start pgvector Postgres on localhost:5432
python3.12 -m venv .venv && source .venv/bin/activate
pip install -e .
```

## Running the evals

The eval runner is a stub for now (`src/lexalterna/evals/`). The planned command is:

```bash
python -m lexalterna.evals run --items evals/torts --world world/amendments
```

Eval items follow [evals/schema.yaml](evals/schema.yaml). Metrics are listed in [evals/README.md](evals/README.md): hits@1, hits@5, decomposition accuracy, per-part recall, completeness, reading recall, behavior-choice accuracy, and answer correctness. Agents may draft items; the user owns gold answers.
