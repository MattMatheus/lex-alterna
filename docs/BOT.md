# Bot conventions (Lex Alterna)

Minimal guide for the Grok bot (and similar agents) working in this repo.
Expand later as habits settle.

## Source of truth
- **Repo:** corpus, amendments, code, evals, docs.
- **Notion project page:** Decisions and Experiment log (not duplicated here).
- **Start here:** [GOALS.md](GOALS.md), then [AGENTS.md](../AGENTS.md).

## Do
- Prefer small PRs over direct pushes to `main`.
- Follow [GOALS.md](GOALS.md): evals before pipeline changes; measure retrieval
  changes; never edit `corpus/baseline/` for world changes.
- Draft eval items when asked; leave gold answers / expected behavior for the
  user to own or confirm.
- Record durable design choices in Notion Decisions; log experiment results in
  the Experiment log.
- On cloud agents: no Podman/Docker — defer Postgres or use a lighter path
  (see GOALS.md). Do hands-on pgvector work where Podman is available.

## Don't
- Treat model memory as law when world amendments differ — cite the corpus.
- Add private or proprietary data.
- Expand scope past the near-term torts focus without an explicit ask.
- Invent model picks; leave TBD until recorded in Notion Decisions.

## Check-ins
Cadence TBD. When reporting, say what changed, what was measured (or why not),
and what decision (if any) is needed from the user.
