# Harmonization

How a TaxonRecord is identified, what each source contributes, and how the
corpus is seeded and kept reproducible.

## Identity

**A taxon record's identifier is the NCBI Taxonomy CURIE.** Source-supplied
classifications and mappings attach evidence to that record. The complete
NCBI prokaryote backbone supplies the record universe; native catalogs also
retain every source entry without an NCBI mapping. Catalog inclusion itself
does not assert a taxonomic or biological identity.

A taxon that no NCBI id covers remains a native source catalog entry.
A GTDB `broad_match` is retained as the source's broader mapping, not as an
equivalence. The schema allows a minted
`taxonmech:` identifier with `grounding_status: UNGROUNDED` for that case, but
the seeder does not mint: doing so would need a rule for when two sources'
unmapped taxa are the same taxon, and that rule should be argued for on real
examples first.

## Scope and lineage

Records are species-level and below; see [CURATION.md](CURATION.md). The
consequence for harmonization is that TaxonMech never has to place a taxon:
every record's `lineage` is NCBI's parent chain as the inventory carries it,
root first. GTDB's tree and LPSN's parent names are not merged into it,
conflicts between the three are not resolved, and no placement is inferred
for a taxon a source leaves unplaced. Where the trees disagree, the record
shows NCBI's lineage and the other sources' mappings side by side and leaves
the disagreement visible.

## What each source contributes

| Source | Input | Contribution to the record |
|---|---|---|
| NCBI Taxonomy | Primary `new_taxdump.tar.gz`, pinned in `conf/ncbi_taxdump.yaml` | `label`, `rank`, `parent_taxon`, `lineage`, `synonyms`, `genetic_code`, the `NCBITAXON` attestation |
| NCBI Assembly | All current and historical GenBank/RefSeq summary catalogs | Current explicit culture-deposit assembly/sample/project assertions; historical rows remain searchable in native catalogs |
| BV-BRC / PATRIC | Complete public bacterial and archaeal genome census in `data/bvbrc/` | Exact culture-deposit genome, assembly and sample/project assertions; all native records remain searchable |
| LPSN | `lpsn/{nodes,edges}.tsv`, `lpsn_api/{nodes,edges}.tsv` | `nomenclature` (authority, status, type strain designations, publications, 16S accessions), `synonyms` from `same_as`, an `xref` to the correct name, the `LPSN` attestation |
| GTDB | `gtdb/{nodes,edges}.tsv`; `data/raw/gtdb/{bac120,ar53}_metadata.tsv.gz` | Species `taxonomy_mappings`, synonyms and attestations from KGX; strain-level NCBI assembly and GTDB genome links from explicit culture identifiers in metadata |
| BacDive | Complete current `data/bacdive/` v2 projection; legacy LPSN links from KGX | `strains` (designation, deposits, `is_type_strain`, explicit NCBI `genome_assemblies` and BV-BRC / PATRIC and IMG `genome_records`), `strain_count`, the `BACDIVE` attestation |
| MediaDive | `mediadive/edges.tsv` | `medium_count` per strain and the `MEDIADIVE` attestation counting media |
| GOLD | kg-microbe `gold/edges.tsv`; primary `data/source_snapshots/goldData.xlsx` | Taxon-level `GOLD` attestation from KGX; strain-linked NCBI/IMG identifiers and typed related records through the workbook's organism, sequencing-project and analysis-project IDs |
| AllTheBacteria | Committed `data/atb/` overlap from the 2025-05 assembly metadata snapshot | Snapshot-scoped assembly links through existing BioSample evidence; genome crosslinks retain matching source chains |
| StrainInfo | Committed `data/straininfo/` API snapshot and deposit crosswalk | Explicit own-deposit NCBI assertions, SI-ID/SI-DP related records, strain-record DOIs and nucleotide references |
| SeqCode | Complete public names and type-genome catalogs in `data/seqcode/` | Native names, statuses, classifications and type-genome identifiers; no name-based NCBI mapping |
| Madin et al., BactoTraits | `madin_etal/edges.tsv`, `bactotraits/edges.tsv` | attestations counting trait assertions |

Raw inputs restore information absent from the KGX transforms: NCBI's
complete primary dump supplies the backbone and names, BacDive v2 supplies
direct strain-to-genome assertions, and GTDB metadata supplies genome IDs
with culture-deposit identifiers. GOLD's primary workbook supplies explicit
organism and project relationships. The manifest hashes every input snapshot.
NCBI assemblies are the primary genome identifiers; GTDB, BV-BRC / PATRIC,
IMG and AllTheBacteria genome-record identifiers retain their own types and
provenance.

BacDive assertions are joined by BacDive strain ID. GTDB genome rows join
through whole semicolon-delimited culture identifiers in
`ncbi_strain_identifiers`, matched to existing `culture_collection_ids` only
when the collection authority appears in the pinned CAFI registry and the
complete accession satisfies its `regex_id.full` template. Prefix recognition
alone is insufficient. Some existing source entries are bare strain aliases,
so membership in that field alone does not make an identifier suitable for a
genome join. The matcher
normalizes only the recognized authority prefix's case and initial
separator; suffix case, leading zeros and internal punctuation remain
significant. It does not rewrite one collection prefix to another. Unknown
authorities and unsupported accession formats remain unjoined, while their
source values are retained. Each
link records the matched deposit and verbatim source identifiers. Neither
shared species membership nor a matching strain name establishes a link.
Multiple genome identifiers listed by one strain record remain separate
assertions; co-occurrence does not supply a cross-database equivalence
mapping. See [STRAIN_GENOMES.md](STRAIN_GENOMES.md).

Culture-deposit CURIEs percent-encode source whitespace and other reserved
characters. The matcher decodes that representation before validating the
full CAFI accession. Unsupported source spellings remain unjoined: for
example, `ATCC BAA 1556` must not be rewritten into `ATCC BAA-1556`.

The collection-authority register is the attributed CAFI snapshot in
`src/taxonmech/data/cafi_acronyms.json`, with its pinned commit and byte hash
in the accompanying metadata file. Recognized acronym synonyms are not
rewritten to a common prefix. This limits the matching set without deleting
the source's aliases or suppressing its direct BacDive genome assertions;
see [the authority boundary](STRAIN_GENOMES.md#culture-collection-authorities).

GOLD's organism sheet uses the same registered-authority and accession-format
boundary for whole culture identifiers. Sequencing
projects link by `ORGANISM GOLD ID`; analysis projects link through
`AP PROJECT GOLD IDS` and, when supplied, `AP ORGANISM GOLD ID`. Every
stated link must resolve to the same known organism before the analysis
supplies strain-genome identifiers. Supported genome analyses contribute
the explicit `AP IMG TAXON ID` and `AP GENBANK.assemblyAccession` fields.
The organism and project IDs remain typed related records, with the full
join chain preserved in provenance.

AllTheBacteria's whole `sample_accession` joins to existing BIOSAMPLE
assertions in `strain_related_records.tsv`. This preserves NCBI Assembly,
BV-BRC, GTDB or GOLD strain evidence without rejoining names, taxa or free-form designations.
Crosslinks to NCBI, GTDB and IMG additionally require matching provenance:
the same NCBI/BV-BRC/GTDB source row or GOLD organism/project chain must connect that genome
to that sample. They use `relationship: shares_biosample`, never `sameAs`.
The committed `data/atb/strain_links.tsv` and `genome_links.tsv` preserve
these chains as JSON evidence; the full catalog and eligibility boundary are
specified in [ALLTHEBACTERIA.md](ALLTHEBACTERIA.md).

StrainInfo rich source records supply a separate overlay, joined through
whole eligible `deposits.designation` values under the same CAFI authority
and full accession-template rule. SI-ID group membership and the source
BacDive reference never supply the join. Each sequence must explicitly name
the same matched SI-DP; no assembly transfers from another deposit in the
group. The nested evidence retains both identities, source statuses, exact
culture match, sequence deposit and record-version DOI. Alternative/archive
metadata remain source context without asserting that strain groups or
assemblies are equivalent. The record exposes existing TaxonMech genome
associations separately, preserving their earlier sources and ATB sample
chains. See [STRAININFO.md](STRAININFO.md).

## Mapping predicates

The record carries each source predicate, label and whole-cluster genome count
in `taxonomy_mappings`. kg-microbe assigns `skos:closeMatch` or
`skos:broadMatch` according to how many GTDB clusters map to the NCBI taxon.
Either predicate can occur on a cluster with more than one NCBI owner.

Only a named NCBI species can acquire a GTDB species identity. A current,
non-deprecated LPSN species name can link the NCBI taxon to one GTDB species
cluster. The bridge must identify a single cluster for this owner and a single
owner for that cluster. Without a bridge, the seeder requires a single
`skos:closeMatch` row, a single NCBI owner across the mapping inventory,
and agreement between the NCBI binomial, GTDB identifier and GTDB label.
A conflicting current bridge blocks that fallback.

The identified cluster supplies the GTDB cross-reference and, when a mapping
row exists, the taxon's GTDB genome count. A supported species spelling may
be an exact synonym. Split and provisional cluster spellings retain their
source suffixes and can appear as related synonyms. If identity is unresolved,
the GTDB attestation points readers to the qualified mapping rows for the
individual cluster counts.

LPSN's `close_match` to an NCBI taxon is kg-microbe's name-to-taxon mapping.
The record keeps every LPSN name that maps to it under `nomenclature`; the one
whose status says *correct name* supplies the `LPSN` attestation and the
`xref`. Names LPSN marks deprecated are kept with a note, because a deprecated
name is exactly what a reader searching an old paper will have.

## Which strains belong to a record

BacDive files a strain under the most specific NCBI taxon it has, and for a
type strain that is often a strain-level taxon of its own: the type strain of
*Acinetobacter baumannii* is filed under `NCBITaxon:575584` "Acinetobacter
baumannii ATCC 19606 = CIP 70.34", not under the species. A species record
that looked only at strains filed directly under its own id would miss its
type strain. So a record gathers every BacDive strain filed under its NCBI
subtree, and each gathered strain says where it came from in
`classified_as`. Because every record is species-level or below, that
subtree is small and the count is meaningful. The `BACDIVE` attestation
counts what the record gathered and notes how many strains came from
descendants.

This gathering is deliberately asymmetric: the `GOLD`, `MEDIADIVE`, `MADIN`
and `BACTOTRAITS` counts remain what each source files *directly* under the
record's taxon, and say so in their `notes`. A species record therefore counts
strains from its whole subtree but only the GOLD organisms, MediaDive media,
Madin trait assertions, or BactoTraits trait assertions filed under its own
taxon id (#8). Strains are gathered because a species record without its type
strain is wrong; whether the other counts should be summed over the subtree is a
modelling decision tracked in the issues, not something to do silently.

The pre-aggregated count tables `data/raw/gold_taxa.tsv`,
`data/raw/mediadive_taxa.tsv`, `data/raw/madin_taxa.tsv`, and
`data/raw/bactotraits_taxa.tsv` are reproducible from the upstream
`kg-microbe@30405b70ef762aa46c08278b2b3e06bffb0b34cd` KGX transforms whose exact
byte sizes and SHA-256 digests are pinned in `data/raw/MANIFEST.yaml`:

- `data/transformed/gold/edges.tsv` (`sha256: 778151f5a7de29c3a50ab3e717c83be51c0827efba774e956bdccbbafddfc3da`)
- `data/transformed/mediadive/edges.tsv` (`sha256: be37010f6792a35cf187d0462aa363d941c78fcbbbd2f8c73f5b1566033b4ca9`)
- `data/transformed/madin_etal/edges.tsv` (`sha256: d5eb180d3ffaa0e1dc4a80ab00090963f6239dfca929fa29445b79c183c92b07`)
- `data/transformed/bactotraits/edges.tsv` (`sha256: a75007da72b0f6b9704b3abdfcb0b0612d39543cbeb40044b986588479893d7a`)

For downstream causal-graph extraction, `taxonmech.extract.extract_taxon_trait_edges`
extracts the granular per-taxon `(taxon_id, predicate, object_id, relation,
source, publications, primary_knowledge_source, aggregator_knowledge_source)`
assertions from those edge tables without collapsing multiple assertions per
taxon into a single count (#78).

Read the live numbers off a record (`strain_count`, and the `notes` on the
`BACDIVE` attestation) or off `just report`. This paragraph deliberately quotes
none: prose outside the `check_docs.py` generated block is not checked against
the corpus, and the counts it used to quote had drifted from the record they
described (#67).

## Type strains

BacDive itself does not flag type strains in the transform. LPSN does list the
type strain's culture-collection numbers for each name, as `close_match` edges
to `kgmicrobe.strain:DSM-30083`-style ids, and BacDive strains `close_match`
the same ids for their deposits. A strain is `is_type_strain: true` when one of
its deposits is a designation LPSN gives for a name of the same taxon. This is
a derived flag: it is only as complete as LPSN's designations and BacDive's
deposit lists, and a type strain deposited under a number LPSN does not list
will be missed.

## The universe and the scope

Extraction includes the complete primary NCBI bacterial and archaeal backbone,
every NCBI target attested by GTDB, BacDive, LPSN, MediaDive, GOLD, Madin or
BactoTraits, and all ancestors. GTDB-only candidates are included. Full GTDB
species/mapping inventories and every LPSN name are retained even when their
source taxon cannot be attached to the pinned NCBI backbone. Complete primary
strain and genome catalogs remain independently searchable; see
[SOURCE_COVERAGE.md](SOURCE_COVERAGE.md).

The **corpus** is the subset of the universe listed in
`curation/seed_scope.tsv`. Every row carries the date and the rule or reason
that put it there. The current scope includes every attested species-or-below
taxon in the committed inventory, across domains and eligible ranks. The first
100 starter entries retain their original dates and reasons; the expansion
appends the remaining candidates under the `attested` rule.
`just propose-scope --rule attested --rank '' --all --append` proposes all
remaining eligible rows without a numeric cap. The list is reviewed before
appending and regenerating. This keeps "which taxa are records" an explicit,
reviewable diff rather than an emergent property of upstream refreshes.

`seed-apply --all` alone does not update this scope and is not a production
expansion workflow: the reproduction gate follows the committed scope file.
Updating the scope first keeps generation, verification, reporting and the site
on the same set of records. Species and descendant records can list the same
strain; corpus strain occurrences are therefore reported separately from
distinct listed strain identifiers.

## Reproducibility

`data/raw/MANIFEST.yaml` records the kg-microbe commit and the byte hash of
every input read and every inventory written, including the direct GOLD
workbook and its source URL. `scripts/check_provenance.py`
verifies the committed inventories against it. `scripts/verify_corpus.py`
rebuilds every in-scope record through the seeder's own `build_document` and
compares byte-for-byte with what is on disk, so a hand edit, a bad merge, or a
seeder change that was not re-applied all fail `just qc`.

The seed timestamp on every record is the manifest's `extracted_at`, not the
wall clock, and the extractor carries the previous `extracted_at` forward when
every input hashes the same, so neither a re-seed nor a re-extraction of
unchanged data produces a diff.

## Causal-graph overlays and protein scope slots

Curated mechanism representations live in `curation/causal_graphs/*.yaml` and
are merged into `TaxonRecord.causal_graphs` by `src/taxonmech/seed.py`
(`load_causal_graphs` / `build_document`) during `just seed-apply` and checked
by `scripts/verify_corpus.py` (#78). Each overlay file is keyed by `identifier`,
carries `causal_graphs` conforming to `CausalGraph`, `CausalNode`, and
`CausalEdge` in `src/taxonmech/schema/taxonmech.yaml`, and may record optional
`curation_history` events appended to the target record's audit log.

When a `CausalNode` has `node_type: GENE_OR_PROTEIN`, optional structured scope
slots (`organism_taxon_id`, `strain_id`, `proteome_id`, `gene_symbol`,
`locus_tag`, `sequence_length`, `sequence_crc64`, `sequence_version`, and
`entry_status` from `UniProtEntryStatusEnum`) distinguish strain-exact
reference proteome bindings from species-level exemplar projections (#78).

## Strain listings

A species like *Escherichia coli* has thousands of BacDive strains. Every
classified strain is retained: type strains first, then the strains with the
most culture-collection deposits, then BacDive ID. `strain_count` gives the
full number. The site displays strain tables in pages of 200 and preserves
all strain anchors; the YAML and compressed record shards are complete.

`data/raw/strain_assemblies.tsv` keeps every imported NCBI assembly link for
the inventoried strains; `data/raw/strain_genome_records.tsv` adds BV-BRC /
PATRIC, IMG and GTDB genome-record links. `data/atb/strain_links.tsv` adds
eligible AllTheBacteria associations through BioSample evidence. Join these
to `bacdive_strains.tsv` on `strain_id` for the complete mapping to culture-collection identifiers.
Listing caps do not truncate these inventories. Corpus reports count linked
identifiers and strain-identifier pairs per database; their sum is not a
count of unique biological genomes across resources.

`data/raw/strain_related_records.tsv` uses the same strain join for typed
BioSample, BioProject and GOLD organism/project references. These provide
source context and are excluded from genome-identifier counts.
