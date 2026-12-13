# CLAUDE.md

Operational guidance for Claude Code and other editing agents in this repository.

## Repository purpose

TaxonMech is a LinkML knowledge base of microbial taxa and strains, seeded from
kg-microbe's source transforms plus primary genome metadata, GOLD's public
workbook, AllTheBacteria metadata and StrainInfo deposit evidence (sources:
[README.md](README.md)). One generated YAML record lives under
`data/taxa/<domain>/<slug>.yaml` for each taxon in scope. The committed
inventories in `data/raw/`, `data/atb/` and `data/straininfo/` and the scope
in `curation/seed_scope.tsv` are the reproducible inputs.

The prokaryotic backbone comes from the complete pinned NCBI primary dump.
Complete native catalogs in `data/catalog/`, `data/bacdive/`, `data/bvbrc/`,
`data/gold/`, `data/seqcode/` and `data/straininfo/` retain entries without an
NCBI mapping. Read [docs/SOURCE_COVERAGE.md](docs/SOURCE_COVERAGE.md) before a
refresh. Never describe an overlap crosswalk or an external directory link as
a complete source census. Preserve all classified strains in taxon records;
the site's pages of 200 are a presentation boundary, not a data cap.

**A primary use case is strain identifier to genome identifier relationships.**
Prioritize NCBI GenBank/RefSeq assemblies and include all available genome
identifier systems when source evidence links them to BacDive and
culture-collection strain identifiers. Keep NCBI links in `genome_assemblies`
and typed GTDB, BV-BRC / PATRIC, IMG and AllTheBacteria links in
`genome_records`, including multiple links per strain. Keep sample, project and GOLD organism references
separate from genome identifiers and genome counts.

Keep strain identity, taxon classification and genome-record identity distinct;
shared taxonomy, a matching strain name or co-occurrence on a BacDive record
does not establish genome equivalence. Preserve source provenance, supplied
accession versions and each database's identifier syntax.

Source-specific linking rules (GOLD's organism/project/analysis chain,
AllTheBacteria sample joins and status filters, StrainInfo deposit matching,
culture-deposit matching for GTDB, GOLD and other cross-source joins) are in
[docs/agents/source-refresh-and-linking.md](docs/agents/source-refresh-and-linking.md).
Read it before changing, curating or reviewing strain or genome links, genome
counts, or how those sources appear on the site (record pages, `sources.html`
attribution).

Read these before changing domain behavior:

- [README.md](README.md) — public model and generated current statistics.
- [docs/HARMONIZATION.md](docs/HARMONIZATION.md) — identity, mapping and seeding design.
- [docs/CURATION.md](docs/CURATION.md) — what a record is and the evidence rules.
- [docs/SCHEMA.md](docs/SCHEMA.md) — field guide.
- [.claude/skills/add-record/SKILL.md](.claude/skills/add-record/SKILL.md)
  ([.claude/skills/add-yaml-record/SKILL.md](.claude/skills/add-yaml-record/SKILL.md))
  — propose, review, scope, and seed new microbial taxon records.
- [.claude/skills/curate-yaml-record/SKILL.md](.claude/skills/curate-yaml-record/SKILL.md)
  — audit one taxon record; generated YAML remains read-only.
- [.claude/skills/review-yaml-category/SKILL.md](.claude/skills/review-yaml-category/SKILL.md)
  — audit a coherent taxon category or cohort without editing records,
  including member selection and lump/split boundaries.
- [.claude/skills/review-open-issues/SKILL.md](.claude/skills/review-open-issues/SKILL.md)
  — read-only, evidence-backed sweep of the open issue queue.

Sibling repositories use the same conventions: TraitMech, HabitatMech,
CultureMech, MediaIngredientMech, CommunityMech, CellStructureMech,
ProteinTraitsMech, AntibioticMech, NaturalProductMech. The upstream pattern is
monarch-initiative/dismech.

## Authoritative commands

```bash
just qc                # every local and CI quality gate
just report            # current corpus statistics
just test              # unit and corpus-integrity tests
just validate-all      # closed-schema validation of every record
just verify-corpus     # prove data/taxa reproduces from data/raw + the scope
just render            # regenerate the committed site under pages/
just docs-stats        # refresh the generated README statistics block
just propose-scope ... # rank candidate taxa for curation/seed_scope.tsv (prints; never writes)
just new-history ...   # scaffold an append-only curation-history record
just validate-history  # validate history/ against the vendored schema
just vendored-check    # claw-governed files match canon at scripts/.vendored_canon_ref
just validate-products # id<->label gate via OAK, for curator-added graph nodes
```

`just qc` is authoritative: lint, README statistics, raw-data provenance,
tests, history records, closed-schema validation, corpus reproduction,
generated-site drift, publication size budget, corpus report. CI runs the same script.

For an upstream refresh, follow the command sequence and extraction inputs in
[docs/agents/source-refresh-and-linking.md](docs/agents/source-refresh-and-linking.md).

## Scope rule: species and strains only

**TaxonMech records are species-level and below** — species, subspecies,
strains and other infraspecific taxa, and unranked NCBI taxa that sit under a
species. Genera, families and every higher rank are **never records**; they
appear only as `lineage` entries. The seeder refuses a higher taxon in the
scope, `just propose-scope` never proposes one, and a corpus test enforces it.

**Lineage is carried, not curated.** A record's `lineage` is NCBI Taxonomy's
parent chain, verbatim. TaxonMech does not reconcile NCBI with GTDB or LPSN
hierarchies, does not resolve disagreements between them, and never infers a
placement. GTDB classification and LPSN nomenclature appear as
`taxonomy_mappings` and `nomenclature` on the record they concern. GTDB genome
links on strains do not change that classification. Work that needs a
reconciled or inferred taxonomy belongs upstream (kg-microbe, NCBI, GTDB,
LPSN), not here.

## Fact-based answers only

Verify counts, statuses and identifiers with a live command (`just report`,
`grep`, `Read`) before stating them. Do not quote numbers from prose.

## Generated-file boundaries

**Never hand-edit a taxon record.** `data/taxa/` is generated from the
committed inventories plus the scope. Put harmonization changes in the
extractor or seeder and scope changes in `curation/seed_scope.tsv`.
`just verify-corpus` rejects drift.

**Never write a record except through `write_validated_taxon`.** It performs
closed-schema validation before writing. Every mutation must also append a
`CurationEvent` with `taxonmech.curate.curation_event.record_curation_event`.

**Re-emitting an unchanged record must be byte-identical.** Preserve the YAML
emission contract enforced by `tests/test_write_validated.py`.

**Edit site templates, not `pages/`.** Change `src/taxonmech/templates/`, run
`just render`, and commit the regenerated pages. `pages/` is published and
checked byte-for-byte.

**Do not edit any claw-governed vendored file here.** The governed files are
every artifact that claw's `src/kg_microbe_governance/vendored_artifacts.json`,
at the commit pinned in `scripts/.vendored_canon_ref`, lists for `taxonmech`
(`{package_path}` is `src/taxonmech`). The set grows, so it is not copied
here; print it with:

```bash
ref="$(cat "$(git rev-parse --show-toplevel)/scripts/.vendored_canon_ref")" &&
  gh api "repos/CultureBotAI/culturebotai-claw/contents/src/kg_microbe_governance/vendored_artifacts.json?ref=$ref" \
    -H "Accept: application/vnd.github.raw+json" \
    --jq '.artifacts[] | select(.consumers == "all" or any(.consumers[]?; . == "taxonmech")) | .target'
```

Without network access, assume the set includes at least: the shared schemas
`src/taxonmech/schema/mech_shared.yaml` and `history.yaml`; the record-review
contract (`schema/record_review.yaml`, `scripts/record_review.py`,
`docs/record-reviews.md`); `scripts/check_vendored_sync.{py,sh}`; the merge
workflows and scripts (`pr-shepherd.yml`, `merge-queue-admission.yaml`,
`verify-merge-integrity.yaml`, `scripts/auto_merge_ready_prs.py`,
`scripts/verify_merge_integrity.py`); and the vendored `tests/test_*` contract
files.

They are vendored byte-identically from culturebotai-claw and checked by
`just vendored-check`. Fix upstream in claw, then re-sync and bump the pin.

## Safe corpus workflow

**Canary before a bulk write.** Run `just seed`, then `just seed-canary
<IDENTIFIER>`. Inspect the written file, not only the exit code, before a full
`seed-apply`.

**Never rename a record file directly.** Change the identifier-to-slug entry in
`data/taxa/PATHS.tsv` and re-seed.

**Never guess a CURIE.** Every identifier in a record came from an inventory;
a curator-added grounding must resolve at its authority.

**An LLM-drafted change is `PROPOSED`, never `REVIEWED`.** Promotion is a
human decision.

## Git workflow

Branch before the first edit. Open a PR for every change, including docs-only
changes. Review the diff as a separate adversarial pass and file findings as
issues. Do not merge without explicit approval. Delete branches after merge.

## Agent entry points

- This file is read by Codex and Antigravity directly and by Claude Code through
  the `CLAUDE.md` symlink; keep it the only instruction file.
- Project skills live in `.claude/skills/` and are exposed at `.agents/skills/`
  so both Claude Code and `.agents/skills`-aware agents (Antigravity, Codex)
  discover the same canonical skill definitions (including
  `review-open-issues`).
- Before running record or category reviews, read
  [docs/record-reviews.md](docs/record-reviews.md).
