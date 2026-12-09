# Evals

The eval set is built **before** the retrieval pipeline, so every change to retrieval is measured against it. The focus is **multi-part questions** and **disambiguation**.

Every item records its sub-questions (parts) and its possible readings (ambiguities), not just one gold chunk. See [`schema.yaml`](schema.yaml). [`torts/sample.yaml`](torts/sample.yaml) has three example items.

## Item types

| Type | Meaning |
|------|---------|
| `single` | One question with one answer. |
| `multi_part` | Several sub-questions that each need their own retrieval and answer. |
| `ambiguous` | More than one reasonable reading (e.g. tort vs. criminal sense of a term, federal vs. state law, real vs. world law). |

## Expected behavior

| Value | Meaning |
|-------|---------|
| `answer_all_parts_state_assumption` | Answer every part, and state any assumption made about an ambiguous reading. |
| `ask_clarifying` | Ask the user a clarifying question before answering. |
| `answer_all_readings` | Give the answer under each reasonable reading. |

## Metrics

**Retrieval**

- **hits@1**: share of questions (or parts) whose gold provision is ranked first.
- **hits@5**: share whose gold provision is in the top five.

**Decomposition and multi-part**

- **Decomposition accuracy**: whether the query was split into the right sub-questions (parts).
- **Per-part recall**: for each part, whether the gold provisions for that part were retrieved.
- **Completeness**: whether every part of the question got an answer.

**Disambiguation**

- **Reading recall**: whether the possible readings of the query were found.
- **Behavior-choice accuracy**: whether the system chose the expected behavior (ask, answer all readings, or answer and state the assumption).

**Answer**

- **Answer correctness**: whether the final answer is right, including citing the world version of an amended provision rather than the real one.

## Plan

Start with about 50 torts items (agents may draft; the user owns gold answers), then grow the set with each curriculum module. First success bar and precedence rules: [`docs/GOALS.md`](../docs/GOALS.md).
