# Source refresh and strain/genome linking rules

Agent guidance moved verbatim from `AGENTS.md` (`CLAUDE.md`) to keep that file
under 200 lines; only this introduction and the headings were added, and links
were rewritten for this directory. Read it before an upstream refresh and before
changing, curating or reviewing strain or genome links (GOLD, AllTheBacteria,
StrainInfo, GTDB), genome counts, or how those sources appear on the site (record
pages, `sources.html` attribution).
Read [../SOURCE_COVERAGE.md](../SOURCE_COVERAGE.md) before a refresh.

## Upstream refresh

For an upstream refresh:

```bash
just extract-inventory-dry
just extract-inventory
just atb-fetch         # fetch pinned metadata if not already cached
just atb-index --apply # rebuild ATB evidence against the refreshed inventories
just straininfo-index --apply # requires a source snapshot pinned to current deposits
just seed
just seed-canary NCBITaxon:562
just seed-apply --force
just seed-apply --force --prune  # only when files that left the scope should be removed
```

Extraction requires the configured kg-microbe checkout and GOLD's public
workbook at `data/source_snapshots/goldData.xlsx`, or a `GOLD_WORKBOOK` /
`--gold-workbook` override. The workbook is an external source snapshot;
committed inventories suffice for seeding and QC. See
[docs/STRAIN_GENOMES.md](../STRAIN_GENOMES.md) for source provenance.

Both `just extract-inventory-dry` and `just extract-inventory` require
`data/raw/lpsn_gss.csv` in the configured kg-microbe checkout. Use the
same raw LPSN snapshot that produced `data/transformed/lpsn/{nodes,edges}.tsv`.
The extractor uses the original type-strain numbers to restore decimal
suffixes. A matching record number or a hash in the new manifest cannot
establish that the two inputs came from the same snapshot.

For a scoped refresh, keep the full extraction date and revision on the raw
manifest. Record the new `extracted_at` and `kg_microbe_source` on the refreshed
output, update its input pins and regenerate the source catalog. The catalog
uses the output date when present. The seed event uses the full snapshot date.

## GOLD

GOLD genome links must follow primary organism, sequencing-project and
analysis-project identifiers. Preserve that chain and the culture-deposit
match; analyses that refer to conflicting or unknown organisms do not supply
strain-genome links. GOLD's `Go`, `Gp` and `Ga` IDs are related records,
not genome identifiers.

## AllTheBacteria

AllTheBacteria uses local snapshot identifiers `atb.assembly:202505.SAM…`.
Join its whole sample accession to existing BIOSAMPLE evidence, preserving
that evidence in `atb_evidence.sample_links`. Genome crosslinks additionally
require the same explicit source chain; do not take a Cartesian product of
all genomes and samples attached to a strain. Shared BioSample does not mean
same assembly or sequence. Retain source filters, run IDs, SeqKit sums and
provided download URLs; SeqKit sum is not MD5 and AWS URLs are mutable.
The full catalog retains all statuses, but strain/genome links require an
available FASTA without NO_RUNS, RUN_REMOVED, RMMS, META_FAIL or RUN_CHANGE.
Non-HQ assemblies and available FASTAs lacking an ENA analysis remain eligible.
ATB data is published on the taxon record that classifies the strain, not on a
per-source browser page; the site has none. Upstream metadata retain
CC-BY-4.0 attribution, which `sources.html` publishes from each source's own
committed `MANIFEST.yaml`.
See [docs/ALLTHEBACTERIA.md](../ALLTHEBACTERIA.md).

## StrainInfo

StrainInfo is a separate source overlay in `data/straininfo/`. SI-ID is a
source strain record, SI-DP a deposit, and the DOI a version of the strain
record. Match only the record's own eligible deposit through the pinned CAFI
authority and full accession template. Every sequence must explicitly name
that same SI-DP; source grouping, names and BacDive cross-references cannot
transfer links. Preserve unversioned NCBI accessions without appending `.1`.
Keep strain/deposit IDs and gene, rRNA operon and patent accessions in typed
`related_records`, outside genome counts. The record and the query label other
resources as existing TaxonMech strain associations, preserving their source
evidence without attributing them to StrainInfo. Read [docs/STRAININFO.md](../STRAININFO.md).

## Culture-deposit matching (GTDB, GOLD and other cross-source joins)

For GTDB metadata, match whole culture-deposit tokens from
`ncbi_strain_identifiers` to existing
deposit IDs only when their authority is in the pinned CAFI collection
registry and the complete accession matches that authority's
`regex_id.full` template. Prefix recognition alone is insufficient. Existing
`culture_collection_ids` can contain bare aliases and do not establish a
valid collection accession by themselves. Preserve the matched ID,
verbatim source identifiers and source field. Normalize only recognized
authority-prefix case and its initial separator; preserve suffix case,
punctuation and leading zeros. Do not rewrite collection aliases to another
prefix or join unknown authorities, unsupported accession formats, species,
taxa, bare strain names or substrings. Retain excluded source values without
using them as genome-join keys. See
[docs/STRAIN_GENOMES.md](../STRAIN_GENOMES.md).
