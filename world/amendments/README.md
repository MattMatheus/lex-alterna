# World amendments

This folder holds the world's changes to the law. Each amendment is a versioned
**markdown file with YAML frontmatter**. The world view of the law is the
baseline with these amendments applied (see [docs/GOALS.md](../../docs/GOALS.md)
for precedence rules).

The baseline in [`corpus/baseline/`](../../corpus/baseline/README.md) is never edited.

## Format

Metadata goes in YAML frontmatter; the markdown body is the new world text
(empty body for `repeal`).

| Field | Meaning |
|-------|---------|
| `id` | Stable amendment ID, e.g. `amend/torts/0001`. |
| `title` | Short description. |
| `targets` | List of provision IDs the amendment acts on. |
| `operation` | One of `replace`, `insert`, `repeal`. |
| `effective_date` | Date the amendment takes effect in the world (YYYY-MM-DD). |
| `status` | `draft`, `active`, `superseded`, or `example`. |
| `supersedes` | Optional amendment ID this one replaces. |
| `example` | Optional; `true` for format demos only. |
| `rationale` | Why the world made this change (optional if explained in the body). |

## Versioning

Amendments are append-only. To change an earlier world change, add a new
amendment, set the old one's `status` to `superseded`, and set the new file's
`supersedes` to the old `id`. The knowledge graph can also record a
`supersedes` edge.

## Example

[`example-negligence-contributory.md`](example-negligence-contributory.md) is an
**example only**. It shows the format by switching the negligence rule from
comparative fault to contributory negligence.

## Migration from YAML

The scaffold originally used standalone `.yaml` amendment files. New
amendments should be `.md` with frontmatter. Loaders may still accept legacy
YAML until none remain; convert any leftover YAML in place when touching them.
