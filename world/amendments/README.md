# World amendments

This folder holds the world's changes to the law. Each amendment is a versioned YAML file. The world view of the law is the baseline with these amendments applied.

The baseline in [`corpus/baseline/`](../../corpus/baseline/README.md) is never edited.

## Fields

| Field | Meaning |
|-------|---------|
| `id` | Stable amendment ID, e.g. `amend/torts/0001`. |
| `title` | Short description. |
| `targets` | List of provision IDs the amendment acts on. |
| `operation` | One of `replace`, `insert`, `repeal`. |
| `text` | The new world text (empty for `repeal`). |
| `rationale` | Why the world made this change, and what it is meant to test or teach. |
| `effective_date` | Date the amendment takes effect in the world (YYYY-MM-DD). |
| `status` | `draft`, `active`, `superseded`, or `example`. |

## Versioning

Amendments are append-only. To change an earlier world change, add a new amendment and set the old one's `status` to `superseded`. Record which amendment supersedes which in the knowledge graph with a `supersedes` edge.

## Example

[`example-negligence-contributory.yaml`](example-negligence-contributory.yaml) is an **example only**. It shows the format by switching the negligence rule from comparative fault to contributory negligence.
