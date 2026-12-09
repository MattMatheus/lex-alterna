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

## Near-term focus
Start with **torts**, not the full curriculum. Expand evals and corpus module by
module after the first retrieval loop works.

- Write toward ~50 torts eval items (multi-part and ambiguous), including
  real-vs-world items for the contributory-negligence experiment.
- Agents may draft eval items; the user owns gold answers and expected behavior.
- Torts are mostly **state common law**, not federal statute. Torts-first
  baseline material should be doctrine/common-law sources (Restatement-style
  summaries of public doctrines, plus case law via CourtListener), not US Code
  Title 18.
- **US Code Title 18 is federal criminal law.** Ingest it with the criminal-law
  curriculum module, not as the torts bootstrap.

## First success bar
Starting values — revisit once the eval runner exists:

- Hold a set of **20 real-vs-world** items (world rule differs from real law).
- With amendments applied, world text ranks first (**hits@1**) on **at least
  80%** of those items versus the same run with **no amendments** (baseline
  only / model-prior path).

Other metrics in `evals/README.md` still matter; this bar is the first gate for
"amendment precedence works."

## How we work
- Evals come before pipelines. `evals/schema.yaml` defines items with parts,
  gold provision IDs, ambiguity axes, and expected behavior. Every change to
  retrieval should be measured against them.
- Baseline first, then add one layer at a time: chunk + embed + pgvector,
  then hybrid BM25, reranker, structure-aware chunking, defined-term entities,
  supersedes edges, graph expansion, decision model. Measure what each adds.
- Metrics: hits@1, hits@5, decomposition accuracy, per-part recall,
  completeness, reading recall, behavior-choice accuracy, answer correctness.
- **Local stack:** Python 3.12; Postgres + pgvector via **Podman**
  (`compose.yml`, `podman compose up -d`). Prefer local embedding / reranker /
  LLM options; use APIs when needed. Specific model picks are TBD (record in
  Notion Decisions when chosen).
- **Cloud agents:** cloud VMs have no container runtime. Defer Postgres there,
  or use a lighter path (in-memory / SQLite) until work moves to a machine with
  Podman. Do not assume `podman compose` works in cloud.
- Never edit `corpus/baseline/` by hand; world changes go in `world/amendments/`.
- Keep it simple and readable; this is a learning project, so prefer clear
  code and written reasoning over clever abstractions.
- **Working style:** PRs for code changes. Notion project page for Decisions
  and the Experiment log. Check-in cadence TBD. Bot conventions: `docs/BOT.md`.

## Amendment format and precedence
Amendment metadata lives in **YAML frontmatter** on markdown files under
`world/amendments/` (same pattern as other owner projects). The markdown body
holds the world text (empty body for `repeal`).

Frontmatter fields:

| Field | Meaning |
|-------|---------|
| `id` | Stable amendment ID, e.g. `amend/torts/0001`. |
| `title` | Short description. |
| `targets` | Provision IDs the amendment acts on. |
| `operation` | `replace`, `insert`, or `repeal`. |
| `effective_date` | World effective date (`YYYY-MM-DD`). |
| `status` | `draft`, `active`, `superseded`, or `example`. |
| `supersedes` | Optional amendment ID this one replaces. |
| `example` | Optional; `true` for format demos only. |
| `rationale` | Optional short why (or put a longer rationale in the body). |

**Precedence when building the world view:**

1. Ignore `status: example` and `status: draft` (not applied).
2. Among `active` and `superseded` history, follow the `supersedes` chain so
   only the surviving active amendment for a target applies.
3. If two active amendments still conflict on the same target, later
   `effective_date` wins; tie-break by amendment `id` (lexicographic).

Amendments remain append-only: revise by adding a new file and setting the old
one to `status: superseded` with the new file's `supersedes` pointing at it.

**Migration note:** the scaffold shipped one YAML example. New amendments
should be `.md` with frontmatter. Existing YAML may be converted in place (see
`world/amendments/`); loaders should prefer markdown and can accept YAML until
none remain.

## Not goals
Legal advice, production readiness, covering all 50 states, or predictive
accuracy. Policy effects are explicit models built on stated assumptions.
