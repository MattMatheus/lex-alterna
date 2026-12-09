# Baseline corpus

The baseline is the real, public law of the United States. It is the reference point that world amendments are applied on top of.

**Never edit the baseline to reflect a world change.** World changes go in [`world/amendments/`](../../world/amendments/README.md).

## Planned ingestion

Near-term focus is **torts** (see [`docs/GOALS.md`](../../docs/GOALS.md)). Torts are mostly state common law, so do not bootstrap with US Code Title 18.

1. **Doctrine / common-law sources (torts-first).** Restatement-style public summaries and other openly available doctrine text under `doctrine/…` IDs (e.g. comparative fault). These are teaching baselines, not a substitute for jurisdiction-specific statutes.
2. **Case law.** Opinions from [CourtListener](https://www.courtlistener.com/) that illustrate tort doctrines used in evals.
3. **US Code.** Download bulk XML in USLM format from the Office of the Law Revision Counsel ([download page](https://uscode.house.gov/download.html)). **Title 18 is Crimes and Criminal Procedure** — ingest it with the criminal-law curriculum module, not as the torts bootstrap. Add other titles as modules need them.
4. **eCFR.** Pull federal regulations from the [eCFR API](https://www.ecfr.gov/developers/documentation/api/v1) when a module needs them.

Each parsed provision is stored with its stable ID, citation, heading, text, place in the hierarchy (title, chapter, section, subsection), source URL, and the release point or date it came from. Large downloaded files are not committed (see `.gitignore`).

The ingestion code lives in `src/lexalterna/ingest/`.

## ID scheme

| Source | Pattern | Example |
|--------|---------|---------|
| US Code | `usc/<title>/<section>` | `usc/18/1111` |
| US Code subsection | `usc/<title>/<section>/<subsection>` | `usc/18/1111/a` |
| eCFR | `cfr/<title>/<section>` | `cfr/28/35.104` |
| Constitution | `const/art/<n>/sec/<n>`, `const/amend/<n>` | `const/amend/14` |
| Doctrine | `doctrine/<area>/…` | `doctrine/torts/negligence/comparative-fault` |
| Case | `case/<court>/<citation-slug>` | (later) |

Rules:

- IDs are lowercase and use `/` as the separator.
- An ID names the provision, not its text at a point in time. When Congress amends the real law, the baseline is refreshed to a new release point, and the release point is recorded as metadata.
- Amendments in `world/amendments/` refer to provisions by these IDs.
