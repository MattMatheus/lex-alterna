# Ontology and knowledge graph

The ontology defines the kinds of things in Lex Alterna and how they link. It lets a change to one provision be traced to the doctrines, rights, cases, and statistics it touches, and it supplies the possible readings of an ambiguous term.

See [`schema.yaml`](schema.yaml) for the node and edge types.

## Node types

| Node | Meaning |
|------|---------|
| Provision | A unit of legal text (a US Code section, a CFR section, a constitutional clause), identified by a stable provision ID. |
| Definition/Term | A defined term, either defined in a definitions section or used as a term of art. |
| Sense | One meaning of a term. A term such as "assault" can have a tort sense and a criminal-law sense. |
| Doctrine | A legal doctrine or rule developed across provisions and cases (e.g. standing, comparative fault). |
| Right | A right protected by the Constitution, a statute, or common law. |
| Actor | A person, body, or institution that acts in the legal system (Congress, an agency, a plaintiff). |
| Court | A court. |
| Case | A judicial decision. |
| Statistic | A public data series or metric (e.g. tort filings, incarceration rates). |
| Amendment | A world change from `world/amendments/`. |

## Edge types

| Edge | From -> To | Meaning |
|------|------------|---------|
| `amends` | Amendment -> Provision | The world amendment changes this provision. |
| `supersedes` | Amendment -> Amendment, or Provision -> Provision | The source replaces the target. |
| `cites` | Provision/Case -> Provision/Case | A citation. |
| `defines` | Provision -> Definition/Term | The provision defines the term. |
| `has_sense` | Definition/Term -> Sense | The term has this meaning. |
| `creates_cause_of_action` | Provision/Doctrine -> Doctrine | The source creates a claim someone can bring. |
| `applies_to` | Provision/Doctrine -> Actor/Provision | The source governs the target. |
| `affects_metric` | Provision/Amendment/Doctrine -> Statistic | The source is hypothesized to move this metric. |

## Use in retrieval and disambiguation

- **Multi-hop questions:** follow `cites` and `defines` edges to gather provisions that a single chunk does not contain.
- **Disambiguation:** a query term links to a Definition/Term node, which links through `has_sense` to its Senses, and each Sense links to the doctrines and provisions it touches. Those paths generate the possible readings.
- **Precedence:** `amends` and `supersedes` edges mark which version of a provision is in force in the world.
- **Downstream effects:** `affects_metric` edges connect legal changes to public statistics for policy modeling.

## Storage

Start with SQLite or Postgres (the same database as pgvector) using node and edge tables, or a small graph library. Move to a dedicated graph database only if needed.

## Reference

[Akoma Ntoso](https://docs.oasis-open.org/legaldocml/akn-core/v1.0/akn-core-v1.0-part1-vocabulary.html) (OASIS LegalDocML) is a standard XML vocabulary for legislative and judicial documents, including USLM, the format used for the US Code. Borrow its structural ideas (hierarchy, references, amendments) where useful.
