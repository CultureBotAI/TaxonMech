# Cycle 12 Stage 4 review of the taxon inventory and its exemplars, corrected 2 January 2027

- Review: 20270102T100131Z-cycle12-stage4-reporting-correction
- Repository: CultureBotAI/TaxonMech
- Started UTC: 2027-01-02T10:01:31.382410Z
- Finished UTC: 2027-01-02T10:01:31.634421Z
- Reviewer: Codex (not_applicable)
- Completion: partial
- Verdict: needs_curation
- Scientific review: false

## Summary

This successor preserves the November verdict of needs_curation and partial completion. It assesses the historical source revision e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c. The original reviewers reported 12 resolved and six open findings, with no new findings. The census counted 626,048 paths, with 23,883 legacy records and 602,165 structured records across 14 shards and 611 batches. There were zero gaps and zero overlaps. It checked inventory membership and shard metadata. A complete comparison of identifiers, labels, ranks, domains, parents and lineages with NCBI was not performed. The strict result covers 27 exemplar files. The separate overlay test covers 15 overlays. The full target digest comparison was not run.

## Scope And Provenance

Frozen 626,048-record TaxonMech corpus across data/taxa/bacteria/ (605,695), data/taxa/archaea/ (14,013), data/taxa/eukaryota/ (6,331), and data/taxa/other/ (9), reconciled against docs/legacy-review-inventory.tsv (23,883 records) and docs/structured-review-inventory/part-00.tsv..part-13.tsv (602,165 records) with 27 representative cross-domain, verdict-stratified, and causal-graph-enriched TaxonRecord files bound directly.

Selection: All 626,048 in-scope TaxonRecord files in curation/seed_scope.tsv and data/taxa/PATHS.tsv reconciled against the frozen review inventories, plus 27 directly bound representative records spanning Bacteria (13), Archaea (3), Eukaryota (8), and other (3) across pass, pass_with_limitations, needs_curation, blocked, and Cycle 2-12 causal-graph/UniProtKB cohorts.
Coverage: sampled; 27 reviewed / 626048 in the declared population.
Source: git_commit at Git base e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| NCBITaxon:562 | data/taxa/bacteria/escherichia_coli.yaml | generated | Escherichia coli |
| NCBITaxon:83333 | data/taxa/bacteria/escherichia_coli_k_12.yaml | generated | Escherichia coli K-12 |
| NCBITaxon:511145 | data/taxa/bacteria/escherichia_coli_str_k_12_substr_mg1655.yaml | generated | Escherichia coli str. K-12 substr. MG1655 |
| NCBITaxon:1423 | data/taxa/bacteria/bacillus_subtilis.yaml | generated | Bacillus subtilis |
| NCBITaxon:224308 | data/taxa/bacteria/bacillus_subtilis_subsp_subtilis_str_168.yaml | generated | Bacillus subtilis subsp. subtilis str. 168 |
| NCBITaxon:287 | data/taxa/bacteria/pseudomonas_aeruginosa.yaml | generated | Pseudomonas aeruginosa |
| NCBITaxon:208964 | data/taxa/bacteria/pseudomonas_aeruginosa_pao1.yaml | generated | Pseudomonas aeruginosa PAO1 |
| NCBITaxon:2940590 | data/taxa/bacteria/achromobacter_sp_jub104.yaml | generated | Achromobacter sp. JUb104 |
| NCBITaxon:3121604 | data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml | generated | Acidaminobacteraceae bacterium |
| NCBITaxon:1435036 | data/taxa/bacteria/acinetobacter_bohemicus.yaml | generated | Acinetobacter bohemicus |
| NCBITaxon:209650 | data/taxa/bacteria/acidicaldus_organivorans.yaml | generated | Acidicaldus organivorans |
| NCBITaxon:206 | data/taxa/bacteria/campylobacter_sputorum.yaml | generated | Campylobacter sputorum |
| NCBITaxon:33952 | data/taxa/bacteria/acetobacterium_woodii.yaml | generated | Acetobacterium woodii |
| NCBITaxon:2190 | data/taxa/archaea/methanocaldococcus_jannaschii.yaml | generated | Methanocaldococcus jannaschii |
| NCBITaxon:243232 | data/taxa/archaea/methanocaldococcus_jannaschii_dsm_2661.yaml | generated | Methanocaldococcus jannaschii DSM 2661 |
| NCBITaxon:2287 | data/taxa/archaea/saccharolobus_solfataricus.yaml | generated | Saccharolobus solfataricus |
| NCBITaxon:4932 | data/taxa/eukaryota/saccharomyces_cerevisiae.yaml | generated | Saccharomyces cerevisiae |
| NCBITaxon:5207 | data/taxa/eukaryota/cryptococcus_neoformans.yaml | generated | Cryptococcus neoformans |
| NCBITaxon:235443 | data/taxa/eukaryota/cryptococcus_neoformans_h99.yaml | generated | Cryptococcus neoformans H99 |
| NCBITaxon:40410 | data/taxa/eukaryota/cryptococcus_deneoformans.yaml | generated | Cryptococcus deneoformans |
| NCBITaxon:283643 | data/taxa/eukaryota/cryptococcus_deneoformans_b_3501a.yaml | generated | Cryptococcus deneoformans B-3501A |
| NCBITaxon:1859096 | data/taxa/eukaryota/cryptococcus_deuterogattii.yaml | generated | Cryptococcus deuterogattii |
| NCBITaxon:294750 | data/taxa/eukaryota/cryptococcus_deuterogattii_r265.yaml | generated | Cryptococcus deuterogattii R265 |
| NCBITaxon:5755 | data/taxa/eukaryota/acanthamoeba_castellanii.yaml | generated | Acanthamoeba castellanii |
| NCBITaxon:155900 | data/taxa/other/uncultured_organism.yaml | generated | uncultured organism |
| NCBITaxon:408170 | data/taxa/other/human_gut_metagenome.yaml | generated | human gut metagenome |
| NCBITaxon:32644 | data/taxa/other/unidentified.yaml | generated | unidentified |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed LinkML JSON Schema validation of the 27 exemplars | passed | True | NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:1435036, NCBITaxon:209650, NCBITaxon:206, NCBITaxon:33952, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:2287, NCBITaxon:4932, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750, NCBITaxon:5755, NCBITaxon:155900, NCBITaxon:408170, NCBITaxon:32644 | The recorded strict command checked 27 documents against the closed LinkML JSON Schema. The review describes inspection of the same exemplars. Their TaxIDs were 562, 83333, 511145, 1423, 224308, 287, 208964, 2940590, 3121604, 1435036, 209650, 206, 33952, 2190, 243232, 2287, 4932, 5207, 235443, 40410, 283643, 1859096, 294750, 5755, 155900, 408170, 32644. This does not certify agreement of every field with NCBI. |
| Native history validation across committed history records | passed | True | NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:1435036, NCBITaxon:209650, NCBITaxon:206, NCBITaxon:33952, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:2287, NCBITaxon:4932, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750, NCBITaxon:5755, NCBITaxon:155900, NCBITaxon:408170, NCBITaxon:32644 | scripts/validate_history.py passes on all 53 repository history records against src/taxonmech/schema/history.yaml (#83 resolved in Cycle 1 Stage 5). |
| Required historical native-unit counts | unavailable | True | NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:1435036, NCBITaxon:209650, NCBITaxon:206, NCBITaxon:33952, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:2287, NCBITaxon:4932, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750, NCBITaxon:5755, NCBITaxon:155900, NCBITaxon:408170, NCBITaxon:32644 | Manifest-pinned upstream kg-microbe raw edge tables for GOLD, MEDIADIVE, MADIN, and BACTOTRAITS are not committed locally (though SHA-256 digests are documented in docs/HARMONIZATION.md), and subtree rollups apply to BacDive strains only (#8; taxonmech-infra-0004). |
| Full-corpus review coverage and disjointness check across all 626,048 records | passed | True | NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:1435036, NCBITaxon:209650, NCBITaxon:206, NCBITaxon:33952, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:2287, NCBITaxon:4932, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750, NCBITaxon:5755, NCBITaxon:155900, NCBITaxon:408170, NCBITaxon:32644 | scripts/corpus_review_inventory.py --check verified 626,048 corpus records (23,883 legacy + 602,165 structured across 14 shards and 611 batches) with 0 unreviewed records and 0 overlaps. |
| Structured review inventory and post-curation target SHA-256 reconciliation regression suite | passed | True | NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:1435036, NCBITaxon:209650, NCBITaxon:206, NCBITaxon:33952, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:2287, NCBITaxon:4932, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750, NCBITaxon:5755, NCBITaxon:155900, NCBITaxon:408170, NCBITaxon:32644 | Nine regression tests passed. These check reconciliation logic on fixtures. The real-corpus test disabled target SHA-256 verification. |
| Committed causal-graph and UniProtKB overlay regression suite | passed | True | NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750 | The separate overlay suite reported 20 passing tests. Its committed-overlay test loaded 15 overlays for TaxIDs 1423, 1859096, 208964, 2190, 224308, 235443, 243232, 283643, 287, 294750, 40410, 511145, 5207, 562, 83333. The loader checks graph structure, event chronology and protein data, using the local UniProt table when present. The other 12 schema examples have no semantic result from this test. |
| post_curation_shard_target_sha256_mismatches | skipped | False | NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:1435036, NCBITaxon:209650, NCBITaxon:206, NCBITaxon:33952, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:2287, NCBITaxon:4932, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750, NCBITaxon:5755, NCBITaxon:155900, NCBITaxon:408170, NCBITaxon:32644 | Unmeasured. No full target SHA-256 comparison was run. |

## Scientific And Domain Assessments

### Full-corpus review coverage (626,048 records), NCBI taxonomy alignment, and post-curation SHA-256 inventory state

identity: supported. Targets: NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:1435036, NCBITaxon:209650, NCBITaxon:206, NCBITaxon:33952, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:2287, NCBITaxon:4932, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750, NCBITaxon:5755, NCBITaxon:155900, NCBITaxon:408170, NCBITaxon:32644.

The census counted 626,048 paths, with 23,883 legacy records and 602,165 structured records across 14 shards and 611 batches. There were zero gaps and zero overlaps. It checked inventory membership and shard metadata. A complete comparison of identifiers, labels, ranks, domains, parents and lineages with NCBI was not performed. The recorded strict command checked 27 documents against the closed LinkML JSON Schema. The review describes inspection of the same exemplars. Their TaxIDs were 562, 83333, 511145, 1423, 224308, 287, 208964, 2940590, 3121604, 1435036, 209650, 206, 33952, 2190, 243232, 2287, 4932, 5207, 235443, 40410, 283643, 1859096, 294750, 5755, 155900, 408170, 32644. This does not certify agreement of every field with NCBI.

### GTDB closeMatch synonym/xref promotion, polyphyly suffix mangling, and pooled broadMatch genome/note semantics

nomenclature: concern. Targets: NCBITaxon:562, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:206, NCBITaxon:33952.

GTDB closeMatch fan-out affected 74,325 of 626,048 records across the legacy and structured inventories. Across all causes, 95,766 of 602,165 structured records had the needs_curation verdict. The two groups share 73,369 records. These counts do not measure all promotions under #63 or #124. The reviewed seeder promoted GTDB mappings at lines 1314–1335, altered split suffixes at 1332–1333, stated pooling at 1326–1327 and assigned the primary genome count at 1439–1452. The suffix finding covered 15,704 rows and the pooling finding covered 8,587 records.

### Cycle 12 causal_graphs and UniProtKB GENE_OR_PROTEIN coverage (15 records, 141 protein nodes across 64 unique UniProtKB accessions, 518 edges across 129 PMIDs), STAGE2_STAGE3_EXEMPLAR_OVERLAYS test fixture host-TAXON expresses edge and curation_history alignment, and remaining corpus-wide prerequisites

completeness: concern. Targets: NCBITaxon:562, NCBITaxon:83333, NCBITaxon:511145, NCBITaxon:1423, NCBITaxon:224308, NCBITaxon:287, NCBITaxon:208964, NCBITaxon:2940590, NCBITaxon:3121604, NCBITaxon:1435036, NCBITaxon:209650, NCBITaxon:206, NCBITaxon:33952, NCBITaxon:2190, NCBITaxon:243232, NCBITaxon:2287, NCBITaxon:4932, NCBITaxon:5207, NCBITaxon:235443, NCBITaxon:40410, NCBITaxon:283643, NCBITaxon:1859096, NCBITaxon:294750, NCBITaxon:5755, NCBITaxon:155900, NCBITaxon:408170, NCBITaxon:32644.

The separate overlay suite reported 20 passing tests. Its committed-overlay test loaded 15 overlays for TaxIDs 1423, 1859096, 208964, 2190, 224308, 235443, 243232, 283643, 287, 294750, 40410, 511145, 5207, 562, 83333. The loader checks graph structure, event chronology and protein data, using the local UniProt table when present. The other 12 schema examples have no semantic result from this test. The review counted 518 edges, 129 distinct PMIDs, 141 gene or protein nodes and 64 accessions. Bulk mechanism and protein coverage remained open under #78.

## Findings

### causal-node-type-enum-and-mech-family-nav-drift: CausalNodeTypeEnum parity with TraitMech (RNA, GENETIC_ELEMENT, ORGANELLE) and NaturalProductMech family navigation remain resolved

minor / resolved / confirmed; issue key: cycle3-stage4-causal-node-type-enum-and-mech-family-nav-drift.

Verified in Cycle 11 Stage 4 that src/taxonmech/schema/taxonmech.yaml retains the 18-value CausalNodeTypeEnum superset (including RNA, GENETIC_ELEMENT, and ORGANELLE) and that README.md, AGENTS.md (and CLAUDE.md symlink), src/taxonmech/templates/{base,index}.html, and rendered pages include NaturalProductMech (#76, resolved in Cycle 1 Stage 5 PR #151).

Disposition: Resolved in Cycle 1 Stage 5 (PR #151) under #76 and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### validate-history-bare-linkml-validate-path: scripts/validate_history.py resolves linkml-validate beside sys.executable for the committed history corpus

minor / resolved / confirmed; issue key: cycle3-stage4-validate-history-bare-linkml-validate-path.

Verified in Cycle 11 Stage 4 that scripts/validate_history.py resolves linkml-validate beside sys.executable and validates all 50 committed history records in history/ against src/taxonmech/schema/history.yaml (#83, resolved in Cycle 1 Stage 5 PR #151).

Disposition: Resolved in Cycle 1 Stage 5 (PR #151) under #83 and verified intact across all 50 committed history records in Cycle 11 Stages 4-5 and all 53 history records in Cycle 12 Stage 4.

### gtdb-closematch-exact-promotion: The seeder promotes GTDB closeMatch mappings without establishing identity

major / open / confirmed; issue key: cycle3-stage4-gtdb-closematch-exact-promotion.

GTDB closeMatch fan-out affected 74,325 of 626,048 records across the legacy and structured inventories. Across all causes, 95,766 of 602,165 structured records had the needs_curation verdict. The two groups share 73,369 records. These counts do not measure all promotions under #63 or #124. In build_document the identity branch can give a taxon an exact synonym and a top-level cross-reference on a closeMatch alone. The examples include NCBITaxon:2940590, NCBITaxon:206 and legacy-reviewed NCBITaxon:33952. See https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1314-L1335.

### gtdb-polyphyly-suffix-synonym-mangling: GTDB polyphyly suffixes are mangled by underscore-to-space replacement into fake trinomials published as EXACT_SYNONYM

major / open / confirmed; issue key: cycle3-stage4-gtdb-polyphyly-suffix-synonym-mangling.

In src/taxonmech/seed.py lines 1332–1333, GTDB species labels are converted via m['gtdb_label'].split('__', 1)[-1].replace('_', ' '), turning GTDB polyphyly partition suffixes (e.g., s__Campylobacter_F_sputorum on NCBITaxon:206 data/taxa/bacteria/campylobacter_sputorum.yaml -&gt; 'Campylobacter F sputorum', and s__Acetobacterium_woodii_A on NCBITaxon:33952 data/taxa/bacteria/acetobacterium_woodii.yaml -&gt; 'Acetobacterium woodii A') into fake trinomials published as EXACT_SYNONYM across 15,704 rows in data/raw/gtdb_mappings.tsv (tracked in https://github.com/CultureBotAI/TaxonMech/issues/65).

### gtdb-pooled-broadmatch-attestation-and-note: Pooled GTDB broadMatch mappings emit the largest pooled cluster's genome total and an inverted mapping-direction note

major / open / confirmed; issue key: cycle3-stage4-gtdb-pooled-broadmatch-attestation-and-note.

On 6,335 pooled-only GTDB records (e.g., NCBITaxon:3121604 data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml, which has 5 pooled skos:broadMatch GTDB mappings led by GTDB:s__JAUMXJ01_sp041781135 with genome_count: 97), src/taxonmech/seed.py (lines 1439–1452) emits the largest pooled GTDB species cluster's genome count as the taxon's GTDB GENOME attestation (#118), and across 8,587 pooled GTDB records (209,540 rows, including NCBITaxon:562 data/taxa/bacteria/escherichia_coli.yaml and NCBITaxon:3121604 data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml) seed.py lines 1326–1327 emit a note stating the reverse of kg-microbe's skos:broadMatch direction (#119).

### curation-history-stale-scope-strain-count: SEEDED_FROM_SOURCES curation_history embeds stale static strain counts from curation/seed_scope.tsv reason strings

minor / open / confirmed; issue key: cycle3-stage4-curation-history-stale-scope-strain-count.

In src/taxonmech/seed.py lines 1494–1505, the SEEDED_FROM_SOURCES curation_history note copies the static reason string from curation/seed_scope.tsv (e.g., '1861 BacDive strains' on NCBITaxon:562 data/taxa/bacteria/escherichia_coli.yaml) even when subtree strain aggregation yields a higher seeded strain_count (1975 on NCBITaxon:562; tracked in https://github.com/CultureBotAI/TaxonMech/issues/69).

### upstream-edge-multiplicity-and-subtree-count-scope: Upstream kg-microbe edge tables for GOLD/MEDIADIVE/MADIN/BACTOTRAITS are not committed locally and direct-only attestation notes require corpus-wide re-seeding

minor / open / confirmed; issue key: cycle3-stage4-upstream-edge-multiplicity-and-subtree-count-scope.

Across docs/structured-review-inventory/part-00.tsv..part-13.tsv, 27,118 pass_with_limitations and 30 blocked records still reflect uncommitted upstream kg-microbe raw edge tables for GOLD/MEDIADIVE/MADIN/BACTOTRAITS and direct-only count aggregation for non-BacDive sources at src/taxonmech/seed.py lines 1473–1492 (#8; INFRA_TASKS.md taxonmech-infra-0004). Cycle 11 Stage 6 hardened causal-graph validation locally without resolving this upstream extraction and full-corpus regeneration task.

Disposition: Deferred under #8 via INFRA_TASKS.md taxonmech-infra-0004 pending reproducible upstream kg-microbe edge-multiplicity provenance and a dedicated 626,048-record YAML plus pages regeneration pass.

### mechanism-and-protein-representation-prerequisites: Corpus-wide causal_graphs and UniProtKB protein scaling beyond the 15 curated model records (518 edges across 129 PMIDs, 141 GENE_OR_PROTEIN nodes across 64 UniProtKB accessions) remains gated on upstream kg-microbe trait-edge extraction and a corpus-wide UniProtKB snapshot

major / open / confirmed; issue key: cycle3-stage4-mechanism-and-protein-representation-prerequisites.

Following Cycle 11 Stage 6 (#259, PR #260), Cycle 12 Stage 2 (#263), and Cycle 12 Stage 3 (#264), all 15 maintained curation/causal_graphs/*.yaml overlays pass stricter local validation and carry 518 evidence-backed causal edges across 129 unique PMIDs and 141 GENE_OR_PROTEIN nodes grounded to 64 unique live-verified UniProtKB accessions (62 SWISS_PROT and 2 TREMBL) in curation/uniprot_proteins.tsv. The remaining 626,033 of 626,048 records remain without causal_graphs pending bulk kg-microbe trait-edge extraction (taxonmech-infra-0002) and a corpus-wide release-pinned data/raw/ UniProtKB reference proteome table (taxonmech-infra-0003; INFRA_TASKS.md; #78).

Disposition: Deferred under #78 via INFRA_TASKS.md taxonmech-infra-0002 and taxonmech-infra-0003 pending corpus-wide raw trait extraction, bulk overlay expansion, and a pinned UniProtKB / Reference Proteomes source snapshot.

### structured-inventory-verify-target-sha256-post-curation-drift: scripts/corpus_review_inventory.py --check --verify-target-sha256 reconciles post-curation target SHA-256 digests against newer scientific review bundles without mutating historical shard rows

major / resolved / confirmed; issue key: cycle3-stage4-structured-inventory-verify-target-sha256-post-curation-drift.

Verified in Cycle 11 Stage 4 that scripts/corpus_review_inventory.py (load_latest_target_reviews()) reconciles structured shard target_sha256 digests against later single-record and batch structured review bundles in reviews/structured/ (including 20261110T112500Z-cycle11-stage2-causal-graphs-curation and 20261110T144500Z-cycle11-stage3-uniprot-protein-curation across all 15 causal-graph-enriched TaxonRecord files) and handles in-repository symlinked inputs such as CLAUDE.md -&gt; AGENTS.md (#158, #185; resolved in PRs #159, #186).

Disposition: Resolved in Cycle 2 Stage 5 (PR #159) and Cycle 4 Stage 1 (PR #186) under #158/#185 and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### corpus-review-coverage-doc-stale-bundle-inventory-counts: docs/corpus-review-coverage.md documents multi-stage workflow review bundles in reviews/structured/ and the post-curation target_sha256 reconciliation contract (#158)

minor / resolved / confirmed; issue key: cycle3-stage4-corpus-review-coverage-doc-stale-bundle-inventory-counts.

Verified in Cycle 11 Stage 4 at 5decb2cf578c14ad5322029e4af6a7c8964cb91e that docs/corpus-review-coverage.md (Sections 'Shard Architecture And Canonical Bundles' and 'Verification') documents multi-stage workflow scientific review bundles in reviews/structured/ and the load_latest_target_reviews() post-curation target_sha256 reconciliation contract, and that test_corpus_review_coverage_doc_describes_reconciliation_contract() in tests/test_corpus_review_inventory.py passes (resolved in Cycle 3 Stage 5 PR #165 under https://github.com/CultureBotAI/TaxonMech/issues/158).

Disposition: Resolved in Cycle 3 Stage 5 (PR #165) under #158 and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### schema-guide-missing-causal-node-uniprot-protein-slots: docs/SCHEMA.md Mechanism section documents all 9 CausalNode GENE_OR_PROTEIN UniProtKB protein-grounding slots, UniProtEntryStatusEnum, and maintained curation overlay inputs (#187, #78)

minor / resolved / confirmed; issue key: cycle4-stage4-schema-guide-missing-causal-node-uniprot-protein-slots.

Verified in Cycle 11 Stage 4 at 5decb2cf578c14ad5322029e4af6a7c8964cb91e that docs/SCHEMA.md (lines 20 and 88) documents all 9 GENE_OR_PROTEIN UniProtKB protein-grounding slots (organism_taxon_id, strain_id, proteome_id, gene_symbol, locus_tag, sequence_length, sequence_crc64, sequence_version, entry_status), UniProtEntryStatusEnum (SWISS_PROT, TREMBL), and maintained curation/causal_graphs/*.yaml and curation/uniprot_proteins.tsv inputs, enforced by test_schema_guide_documents_causal_node_protein_slots() in tests/test_schema.py (resolved in Cycle 4 Stage 5 PR #188 under https://github.com/CultureBotAI/TaxonMech/issues/187 and https://github.com/CultureBotAI/TaxonMech/issues/78).

Disposition: Resolved in Cycle 4 Stage 5 (PR #188) under #187/#78 and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract: docs/CURATION.md and curation/causal_graphs/README.md document the live curation/causal_graphs/*.yaml overlay contract and 14-column curation/uniprot_proteins.tsv schema table

minor / resolved / confirmed; issue key: cycle5-stage4-curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract.

Resolved in Cycle 5 Stage 5 (PR #198, main merge e0cc7c86ac2107242ab499db610737f5fcad1c9b) under #197/#78 and verified in Cycle 11 Stage 4: docs/CURATION.md (lines 60-101) documents the live curation/causal_graphs/&lt;NCBITaxon_ID&gt;.yaml and curation/uniprot_proteins.tsv overlay pipeline and validation gates while distinguishing unimplemented definition/evidence/mapping_status overlays, and curation/causal_graphs/README.md (lines 85-150) documents all 14 columns of UNIPROT_PROTEIN_FIELDS and species-vs-strain strain_id binding rules, enforced by test_curation_guide_and_overlay_readme_document_causal_graphs_and_uniprot_fields() in tests/test_causal_graph_overlays.py.

Disposition: Resolved in Cycle 5 Stage 5 (PR #198) under #197/#78 and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants: docs/SCHEMA.md and curation/causal_graphs/README.md document Cycle 5 Stage 6 provenance/connected-graph invariants and the 4-part EC_NUMBER_PATTERN regex (#206, #199, #78)

minor / resolved / confirmed; issue key: cycle6-stage4-schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants.

Resolved in Cycle 6 Stage 5 (PR #207) under #206 (#199, #78) and verified in Cycle 11 Stage 4: docs/SCHEMA.md (line 88) documents scripts/check_provenance.py (causal_graph_provenance_problems()), the connected-graph invariant, identifier regex gates (EDGE_ID_PATTERN, NCBITAXON_ID_PATTERN, PROTEOME_ID_PATTERN, UNIPROT_ID_PATTERN), species-or-below scope, and curation/seed_scope.tsv membership, and curation/causal_graphs/README.md (line 210) specifies the exact 4-part Enzyme Commission regex (^EC:[1-7]\.(?:[0-9]+&#124;-)\.(?:[0-9]+&#124;-)\.(?:n?[0-9]+&#124;-)$), enforced by test_schema_guide_and_overlay_readme_document_cycle5_provenance_and_ec_pattern_invariants() in tests/test_causal_graph_overlays.py.

Disposition: Resolved in Cycle 6 Stage 5 (PR #207) under #206 (#199, #78) and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract: curation/causal_graphs/README.md and docs/CURATION.md document required non-empty curation_history on every overlay and scripts/check_provenance.py provenance gates (#214, #208, #78)

minor / resolved / confirmed; issue key: cycle7-stage4-curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract.

Resolved in Cycle 7 Stage 5 (PR #215) under #214 (#208, #78) and verified in Cycle 11 Stage 4: curation/causal_graphs/README.md (lines 4 and 12-83) documents required non-empty curation_history on every causal-graph overlay and includes curation_history in the '## Overlay File Contract' YAML example, and docs/CURATION.md (lines 74-98) documents scripts/check_provenance.py (causal_graph_provenance_problems()) and its provenance gates, enforced by test_curation_guide_and_overlay_readme_document_required_curation_history_and_provenance() in tests/test_causal_graph_overlays.py.

Disposition: Resolved in Cycle 7 Stage 5 (PR #215) under #214 (#208, #78) and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract: curation/causal_graphs/README.md cites current src/taxonmech/seed.py line ranges (339-484 and 803-808, 903-920) and documents the reciprocal full 4-part EC: xref completeness rule in the UNIPROT_PROTEIN_FIELDS table (#222, #216, #78)

minor / resolved / confirmed; issue key: cycle8-stage4-overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract.

Resolved under #222. The pinned guide at lines 89–91 and 112–115 identifies the protein loader at 341–501 and strain checks at 861–866 and 961–978. The ec_numbers row describes the reciprocal EC rule. See the range test in tests/test_causal_graph_overlays.py starting at line 2433.

Disposition: Resolved in Cycle 8 Stage 5 (PR #223) under #222 (#216, #78) and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### overlay-readme-example-missing-required-taxon-expresses-protein-edge: curation/causal_graphs/README.md '## Overlay File Contract' YAML example (lines 14-83) includes the required host-TAXON RO:0002292 (expresses) edge to GENE_OR_PROTEIN node lacZ enforced by scripts/check_provenance.py (#234, #224, #78)

minor / resolved / confirmed; issue key: cycle9-stage4-overlay-readme-example-missing-required-taxon-expresses-protein-edge.

Resolved in Cycle 9 Stage 5 (PR #235, commit f99b34604c) under #234 (#224, #78) and verified in Cycle 11 Stage 4: curation/causal_graphs/README.md lines 57-66 include the required taxon-expresses-lacz (taxon -&gt; lacZ, RO:0002292 expresses) edge in the '## Overlay File Contract' YAML example so the example passes causal_graph_provenance_problems() in scripts/check_provenance.py, enforced by test_overlay_readme_example_passes_structure_events_proteins_and_provenance_gates() in tests/test_causal_graph_overlays.py.

Disposition: Resolved in Cycle 9 Stage 5 (PR #235) under #234 (#224, #78) and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding: curation/causal_graphs/README.md '## Overlay File Contract' example for NCBITaxon:562 (lines 27-41) and STAGE2_STAGE3_EXEMPLAR_OVERLAYS for NCBITaxon:562, NCBITaxon:1423, NCBITaxon:287, and NCBITaxon:2190 in tests/test_causal_graph_overlays.py bind species-level BacDive strain_id (#246, #236, #78)

minor / resolved / confirmed; issue key: cycle10-stage4-overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding.

Resolved in Cycle 10 Stage 5 (PR #247, main merge 6a86624b7ba126a5982b758431b9804cf0ffb395) under #246 (#236, #78) and verified in Cycle 11 Stage 4: curation/causal_graphs/README.md (lines 27-41, strain_id at line 34, and lines 195, 239) includes strain_id: kgmicrobe.strain:bacdive_155687 on node_id: lacZ in the '## Overlay File Contract' YAML example, and STAGE2_STAGE3_EXEMPLAR_OVERLAYS in tests/test_causal_graph_overlays.py populates strain_id on all 4 prokaryotic species exemplars (NCBITaxon:562, NCBITaxon:1423, NCBITaxon:287, NCBITaxon:2190), enforced by test_five_exemplar_causal_graph_overlays_roundtrip_and_render() and test_overlay_readme_example_passes_structure_events_proteins_and_provenance_gates() in tests/test_causal_graph_overlays.py.

Disposition: Resolved in Cycle 10 Stage 5 (PR #247) under #246 (#236, #78) and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.

### exemplar-overlay-test-fixtures-missing-host-taxon-expresses-edge-and-curation-history: STAGE2_STAGE3_EXEMPLAR_OVERLAYS in tests/test_causal_graph_overlays.py (lines 61-502) includes host TAXON nodes, incoming RO:0002292 (expresses) edges, and non-empty curation_history (with llm_assisted: True) passing causal_graph_provenance_problems() (#256, #249, #78)

minor / resolved / confirmed; issue key: cycle11-stage4-exemplar-overlay-test-fixtures-missing-host-taxon-expresses-edge-and-curation-history.

Resolved in Cycle 11 Stage 5 under #256 (#249, #78): updated STAGE2_STAGE3_EXEMPLAR_OVERLAYS in tests/test_causal_graph_overlays.py (lines 61-502) so all 5 exemplar overlays (NCBITaxon:562 lines 62-153, NCBITaxon:1423 lines 154-240, NCBITaxon:287 lines 241-328, NCBITaxon:2190 lines 329-416, and NCBITaxon:1859096 lines 417-501) declare a host TAXON node (node_id: taxon, grounding == tid, label matching ncbitaxon_taxa.tsv), an incoming RO:0002292 (expresses) edge (taxon-expresses-lacz, taxon-expresses-spo0a, taxon-expresses-phzm, taxon-expresses-mcra, taxon-expresses-cnbg1207) to each fixture's GENE_OR_PROTEIN node, and a non-empty curation_history list with llm_assisted: True (and removed the spurious gene_symbol on NCBITaxon:1859096 CNBG_1207 to match curation/uniprot_proteins.tsv row UniProtKB:A0A095C6P1), and updated test_five_exemplar_causal_graph_overlays_roundtrip_and_render() (lines 571-819) to verify validate_causal_graph_structure(), validate_causal_graph_events(), validate_causal_graph_proteins(), and causal_graph_provenance_problems() == [] across all 5 exemplar overlays.

Disposition: Resolved in Cycle 11 Stage 5 under #256 (#249, #78) in tests/test_causal_graph_overlays.py and verified by pytest (20 passed).

## Recommended Actions And Acceptance Checks

### remediate-seeder-gtdb-and-scope-provenance-cohorts

Gate skos:closeMatch GTDB promotion to EXACT_SYNONYM and xrefs (#124, #63), fix GTDB polyphyly suffix mangling (#65), align pooled GTDB broadMatch genome totals and notes (#118, #119), reconcile seed_scope reason strain counts (#69), and complete direct vs subtree source attestation count notes (#8) across src/taxonmech/seed.py and full-corpus regeneration.

- src/taxonmech/seed.py gates skos:closeMatch exact promotion and preserves GTDB polyphyly suffixes
- Pooled GTDB broadMatch notes and genome counts accurately reflect mapping direction and cluster scope
- Full corpus regenerates cleanly and passes scripts/verify_corpus.py, scripts/validate_strict.py, and scripts/render_pages.py --check

### implement-remaining-mechanism-and-protein-infrastructure-tasks

Execute remaining INFRA_TASKS.md tasks taxonmech-infra-0002 and taxonmech-infra-0003 to generate data/raw/taxon_trait_edges.tsv from upstream kg-microbe, expand the release-pinned UniProtKB / Reference Proteomes snapshot beyond curation/uniprot_proteins.tsv (#78), and enable bulk causal-graph coverage beyond the 15 currently maintained overlays.

- Pinned UniProtKB reference proteome inventory validates every GENE_OR_PROTEIN node offline
- Granular trait-edge extraction supports reproducible causal_graphs expansion across trait-attested taxa

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| corpus-review-inventories | docs/legacy-review-inventory.tsv; docs/structured-review-inventory/part-00.tsv..part-13.tsv; docs/structured-review-batches.tsv; docs/corpus-review-coverage.md; 23,883 rows in docs/legacy-review-inventory.tsv and 602,165 rows across docs/structured-review-inventory/part-00.tsv..part-13.tsv Group digest over 17 paths. For each evidence reference, take its literal paths, expand part-00.tsv through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs. Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation with SHA-256, including the last LF and no header. | supports | The census counted 626,048 paths, with 23,883 legacy records and 602,165 structured records across 14 shards and 611 batches. There were zero gaps and zero overlaps. It checked inventory membership and shard metadata. A complete comparison of identifiers, labels, ranks, domains, parents and lineages with NCBI was not performed. The 602,165 structured verdicts comprise 479,251 pass, 27,118 pass_with_limitations, 95,766 needs_curation and 30 blocked. |
| exemplar-target-records | data/taxa/bacteria/escherichia_coli.yaml; data/taxa/bacteria/escherichia_coli_k_12.yaml; data/taxa/bacteria/escherichia_coli_str_k_12_substr_mg1655.yaml; data/taxa/bacteria/bacillus_subtilis.yaml; data/taxa/bacteria/bacillus_subtilis_subsp_subtilis_str_168.yaml; data/taxa/bacteria/pseudomonas_aeruginosa.yaml; data/taxa/bacteria/pseudomonas_aeruginosa_pao1.yaml; data/taxa/bacteria/achromobacter_sp_jub104.yaml; data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml; data/taxa/bacteria/acinetobacter_bohemicus.yaml; data/taxa/bacteria/acidicaldus_organivorans.yaml; data/taxa/bacteria/campylobacter_sputorum.yaml; data/taxa/bacteria/acetobacterium_woodii.yaml; data/taxa/archaea/methanocaldococcus_jannaschii.yaml; data/taxa/archaea/methanocaldococcus_jannaschii_dsm_2661.yaml; data/taxa/archaea/saccharolobus_solfataricus.yaml; data/taxa/eukaryota/saccharomyces_cerevisiae.yaml; data/taxa/eukaryota/cryptococcus_neoformans.yaml; data/taxa/eukaryota/cryptococcus_neoformans_h99.yaml; data/taxa/eukaryota/cryptococcus_deneoformans.yaml; data/taxa/eukaryota/cryptococcus_deneoformans_b_3501a.yaml; data/taxa/eukaryota/cryptococcus_deuterogattii.yaml; data/taxa/eukaryota/cryptococcus_deuterogattii_r265.yaml; data/taxa/eukaryota/acanthamoeba_castellanii.yaml; data/taxa/other/uncultured_organism.yaml; data/taxa/other/human_gut_metagenome.yaml; data/taxa/other/unidentified.yaml; Complete YAML content of 27 directly bound cross-domain, verdict-stratified, and causal-graph-enriched TaxonRecord files Group digest over 27 paths. For each evidence reference, take its literal paths, expand part-00.tsv through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs. Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation with SHA-256, including the last LF and no header. | supports | Verified taxon identity, lineage, nomenclature, synonyms, xrefs, taxonomy_mappings, source_attestations, strains, causal_graphs, and curation_history across 27 exemplar records spanning Bacteria (13), Archaea (3), Eukaryota (8), and other (3). |
| cycle12-causal-graph-and-uniprot-overlays | curation/causal_graphs/README.md; curation/causal_graphs/NCBITaxon_*.yaml; curation/uniprot_proteins.tsv; reviews/structured/20261111T082500Z-cycle12-stage2-causal-graphs-curation/review.yaml; reviews/structured/20261111T121500Z-cycle12-stage3-uniprot-protein-curation/review.yaml; 15 maintained curation/causal_graphs/NCBITaxon_*.yaml overlays, curation/uniprot_proteins.tsv (64 rows), and Cycle 12 Stages 2-3 structured review bundles Group digest over 19 paths. For each evidence reference, take its literal paths, expand part-00.tsv through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs. Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation with SHA-256, including the last LF and no header. | supports | Verified 15 maintained causal-graph overlays seeded into 7 species and 8 strain TaxonRecord files (518 evidence-backed edges across 129 PMIDs; 141 GENE_OR_PROTEIN nodes grounded to 64 unique live-verified UniProtKB accessions, 62 SWISS_PROT and 2 TREMBL, in curation/uniprot_proteins.tsv). |
| raw-source-inventories | curation/seed_scope.tsv; data/raw/MANIFEST.yaml; data/raw/ncbitaxon_taxa.tsv; data/raw/gtdb_mappings.tsv; data/raw/gtdb_species.tsv; data/raw/bacdive_strains.tsv; data/raw/lpsn_names.tsv; curation/seed_scope.tsv (626,048 rows) and data/raw/*.tsv Group digest over 7 paths. For each evidence reference, take its literal paths, expand part-00.tsv through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs. Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation with SHA-256, including the last LF and no header. | supports | The tables supply source identifiers, labels and mappings for the exemplar review. GTDB closeMatch fan-out affected 74,325 of 626,048 records across the legacy and structured inventories. Across all causes, 95,766 of 602,165 structured records had the needs_curation verdict. The two groups share 73,369 records. These counts do not measure all promotions under #63 or #124. |
| schema-seeder-validator-code | src/taxonmech/schema/taxonmech.yaml; src/taxonmech/seed.py; src/taxonmech/extract.py; scripts/validate_strict.py; scripts/check_provenance.py; scripts/corpus_review_inventory.py; scripts/validate_history.py; docs/SCHEMA.md; docs/CURATION.md; curation/causal_graphs/README.md; docs/HARMONIZATION.md; docs/corpus-review-coverage.md; INFRA_TASKS.md; src/taxonmech/seed.py lines 62–77, 91, 341–501, 533–1090 and 1314–1505. scripts/validate_strict.py lines 42–100. scripts/corpus_review_inventory.py lines 481–578. See the linked seeder correction for precise anchors. Group digest over 13 paths. For each evidence reference, take its literal paths, expand part-00.tsv through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs. Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation with SHA-256, including the last LF and no header. | supports | Inspection of schema, seeder, strict/UniProt/provenance validators, inventory checker, tests, and documentation confirms the 12 previously resolved review findings remain covered; Cycle 11 Stage 6 added strict uniprot_id ordering, uniform UniProtKB release pinning, CHEBI/GO grounding patterns, non-empty optional descriptions/snippets/notes, host-taxon TAXON node exclusivity, and within-graph GENE_OR_PROTEIN organism/strain homogeneity before Cycle 12 Stages 2-3 expanded the 15 maintained overlays to 518 evidence-backed edges and 141 protein nodes. |

## Limits And Additional Notes

- The post_curation_shard_target_sha256_mismatches metric is unmeasured. The census omitted --verify-target-sha256, so there is no observed value for the 602,165 structured records. The inventory gap and overlap counts were measured separately.
- Four src/taxonmech/seed.py findings (#124/#63, #65, #118/#119, #69) remain open for Stage 5 disposition because scripts/verify_corpus.py enforces zero byte-for-byte drift between src/taxonmech/seed.py and all 626,048 committed YAML files in data/taxa/, requiring a dedicated full-corpus YAML and pages/taxon-details/*.json.gz regeneration pass.
- Two findings (#8, #78) remain gated on upstream infrastructure tasks in INFRA_TASKS.md (taxonmech-infra-0001..0004) pending bulk kg-microbe trait-edge extraction, a corpus-wide release-pinned UniProtKB snapshot, and direct-vs-subtree attestation count alignment.
- Literature support was not reassessed. No whole-corpus comparison with NCBI or new corpus-wide digest sweep was made.
- Historical commands, dates, scientific judgments, recommended actions and dispositions below belong to the November review. The attached January observations correct how the evidence was described. The earlier source files remain identified by path and digest in the correction index.
- Six findings (#124/#63, #65, #118/#119, #69, #8, #78) are carried forward with existing open GitHub issues; no new Stage 4 finding was created.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T100131Z-cycle12-stage4-reporting-correction
kind: batch
repository: CultureBotAI/TaxonMech
title: Cycle 12 Stage 4 review of the taxon inventory and its exemplars, corrected
  2 January 2027
started_at: '2027-01-02T10:01:31.382410Z'
finished_at: '2027-01-02T10:01:31.634421Z'
reviewer:
  identity: Codex
  kind: agent
  independence: not_applicable
  independence_basis: This is a reporting correction to the independent review of
    15 November 2026. It carries forward that review’s findings. No new scientific
    assessment was performed.
skill: Dated correction under docs/record-reviews.md
completion: partial
verdict: needs_curation
scientific_review: false
summary: This successor preserves the November verdict of needs_curation and partial
  completion. It assesses the historical source revision e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c.
  The original reviewers reported 12 resolved and six open findings, with no new findings.
  The census counted 626,048 paths, with 23,883 legacy records and 602,165 structured
  records across 14 shards and 611 batches. There were zero gaps and zero overlaps.
  It checked inventory membership and shard metadata. A complete comparison of identifiers,
  labels, ranks, domains, parents and lineages with NCBI was not performed. The strict
  result covers 27 exemplar files. The separate overlay test covers 15 overlays. The
  full target digest comparison was not run.
source:
  git_revision: e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 7c9d6d5270e4f7568e4df2efec4169d70af499fa33db5e529e9879e14fb82764
    role: context
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 2fa7e2978ba4af89df44c366b29bf445805ab1a891645774d3d58a6a2524664d
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 21b59314460383702d1f850d3747f9dbaec5b7fe67c77391b19c9c490c289cca
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 8e8fd97c64fbff27e023c7a768b4c806c98f56cd6571e7102217a2c833284df6
    role: context
  - path: .claude/skills/review-yaml-category/SKILL.md
    sha256: b914ed8c6aff170e57bea1b02f94b67f058778019ff3000d44db6ec578ba9684
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: 4c7090b9d7fd0c6f7f2b4e47b48cbf64835e8d27b44944649e1ccd9038ce462d
    role: context
  - path: .claude/skills/taxonmech-evolve-workflow/SKILL.md
    sha256: 387b5369e45fe51a1c97a01297fd21133ac354d1561c734d97d5837c8b23afc8
    role: context
  - path: AGENTS.md
    sha256: f47526b17cdb04305ce32cb1da1488b684b8f50a65458116e5013fc0b4b2a248
    role: context
  - path: INFRA_TASKS.md
    sha256: aec0a01c2246f43785e30e14ad3a5a941f36adaeda3f47cb9cbb9e701edea4c2
    role: context
  - path: README.md
    sha256: 44bdc25cfd73c30d3d3c5e69d1e3714418f571151c204054fdcd05d299f5d87e
    role: context
  - path: conf/id_label_targets.yaml
    sha256: efed4c6d9cc218c9d89ba4468e361761ac02ff535e2669de33af6606202e544c
    role: context
  - path: conf/ncbi_taxdump.yaml
    sha256: 1d734bbb3ebf9d36e304d8030c5852fa4f0f306fca2849be5dec8f3dff86f887
    role: context
  - path: conf/record_review.yaml
    sha256: 366312506b771fc18fc5bfc30d5ec942b2c96212e1f4f95c463cfa1707fbebaa
    role: context
  - path: conf/sources.yaml
    sha256: 464f895ed81d2fee7dff68906bf609c86bf13fc43a5b806ee6f413b4cd02d9ca
    role: context
  - path: curation/causal_graphs/NCBITaxon_1423.yaml
    sha256: e6f90d38bef5b6854ebf72c0e3de61a26f08034b0d8f54b8526a9f45d1b97afd
    role: context
  - path: curation/causal_graphs/NCBITaxon_1859096.yaml
    sha256: 0f29a0916110b21224537ec5e337a9e8fa5a61c3a9c3f04885f421e7974d8746
    role: context
  - path: curation/causal_graphs/NCBITaxon_208964.yaml
    sha256: 31465adb30b4a92afa0d135f4422533e97275fbe7728ef514f44958574e28ec7
    role: context
  - path: curation/causal_graphs/NCBITaxon_2190.yaml
    sha256: 2e29a9a765c3a135c206af38d8629d266236633d291f98f69501dfc9d660d7a5
    role: context
  - path: curation/causal_graphs/NCBITaxon_224308.yaml
    sha256: 8beb95f12ef1126ce8273f8b76c3739725eb25752171760b0db2247797ecd306
    role: context
  - path: curation/causal_graphs/NCBITaxon_235443.yaml
    sha256: e6c1cb13e35b3a78576a6679289dc09ef9e2fa0af153dd98123c9e034e1128c4
    role: context
  - path: curation/causal_graphs/NCBITaxon_243232.yaml
    sha256: 4d220c3e6dead77114983b1d8c1d8dc1a361a05eefdea9f9f113d012a93c909d
    role: context
  - path: curation/causal_graphs/NCBITaxon_283643.yaml
    sha256: 3098281e6de9a4dccdcf51f3c7a8db7f47c4c3dfadb333682957c4e331f35caf
    role: context
  - path: curation/causal_graphs/NCBITaxon_287.yaml
    sha256: eed942b2904f699e103507ae4f632fb62b8e1b3da2c7d6b3a7722d54138c67e7
    role: context
  - path: curation/causal_graphs/NCBITaxon_294750.yaml
    sha256: 3ec5ba3c0784bbda20a3df13863c7faf96fb21562e01394fa0e69ec9f3f2215e
    role: context
  - path: curation/causal_graphs/NCBITaxon_40410.yaml
    sha256: 425d1eece60fd72e9c552eee49e2af7543b9b278b2555f0c0b991c537d85c3cc
    role: context
  - path: curation/causal_graphs/NCBITaxon_511145.yaml
    sha256: 930b7d28a2c3c1afa5e9cbfa876de24e7cc18c5df84f6b83bb93e50a0573c8ba
    role: context
  - path: curation/causal_graphs/NCBITaxon_5207.yaml
    sha256: 2bf92216212a4809f668fac7af14d8ca20e79d88f31fe0598b8df76e1b5a38b2
    role: context
  - path: curation/causal_graphs/NCBITaxon_562.yaml
    sha256: a7faa8642a83b3a1747ce68a0221245f01e08fc49c1a1a83e6f8fdd38c936ba9
    role: context
  - path: curation/causal_graphs/NCBITaxon_83333.yaml
    sha256: 89efd811ca0ade11126696bbc7558129098b47d3c4cb454066f545c44b42d87f
    role: context
  - path: curation/causal_graphs/README.md
    sha256: 7f4da60fa56d7153278244fcf18f3a93ea58208ca8d89e3079af71d6142243a9
    role: context
  - path: curation/seed_scope.tsv
    sha256: 95589ac7f548dcd27951c6afe432895c7409717df5f6e789a93dcb9229535963
    role: context
  - path: curation/uniprot_proteins.tsv
    sha256: 9d5d16a068ff410a5e7f5f598614aef3728bd16ac33bbbd32402bb7334688248
    role: context
  - path: data/atb/MANIFEST.yaml
    sha256: 1358809b2af7e8d4a6c8bb4c122781f48ae40b2c4f0f1c7ad3f37ad8907d7315
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: ee76711683b1b579d1561dcf40187e10e4f0027ae1b89f108eb18e865e7e7d38
    role: context
  - path: data/raw/bacdive_strains.tsv
    sha256: 029fd6d1f53ef7f90684130bf0d644ed3edd1d8fbeb065a511ae928f160b1eea
    role: context
  - path: data/raw/bactotraits_taxa.tsv
    sha256: 976d109cef832d8bf27cc105f67a42efbe900b6946736298602ef6d11158b197
    role: context
  - path: data/raw/culture_collection_strains.tsv
    sha256: 810fdcb16abd6330fb15bb03d4c74b18db86be36a7c599df7c6b2498d9735c95
    role: context
  - path: data/raw/dropped.tsv
    sha256: b0d5dfe91ebaf762249beceef51c5136291f9bfcb08ffa5098bd6510bb1a7401
    role: context
  - path: data/raw/gold_organisms.tsv
    sha256: 0680971a156eef0b79de46c71a1f2138eaee5212ad8193eec943bd8e6257e473
    role: context
  - path: data/raw/gtdb_mappings.tsv
    sha256: bf62441b1b76abb16dd92e795c020ff30fc24e37e195b862fb9beda567277225
    role: context
  - path: data/raw/gtdb_species.tsv
    sha256: 24eddf08fe8fdd1fed534a1b7fd411561eec612c58c3709a36032998fdab8f21
    role: context
  - path: data/raw/lpsn_names.tsv
    sha256: 097f8f4ba3fd077d02e48f2c298a0af88fe02db79cc862f9af1c05141b0baa57
    role: context
  - path: data/raw/madin_taxa.tsv
    sha256: 7620448834f1b86daa83f2e338160ec3291a2ec3900ea4cec449418b1dc8b148
    role: context
  - path: data/raw/mediadive_taxa.tsv
    sha256: 3f74b78cadfcdb6aeae953e09fdb39e34fd9c5d5ed0be65a04a5d7fb02355905
    role: context
  - path: data/raw/ncbi_merged_ids.tsv
    sha256: 316bd4830713573cc6fe931a21a4c78f4c5159575550e71b5fd843c82a9211d9
    role: context
  - path: data/raw/ncbi_type_material.tsv
    sha256: 38f1de7d1ae173620b54849b0ab81d7219763a4395984e9a1057cce47f574f69
    role: context
  - path: data/raw/ncbitaxon_taxa.tsv
    sha256: 97ff340e1eebf62ea541a299e5c798cdcc24ef935c636fb059df48ab45d6f2f6
    role: context
  - path: data/raw/strain_assemblies.tsv
    sha256: 71344b934db3081bfcac9562a0bd1fd8fddcfdabb8af60e208ca09035e818315
    role: context
  - path: data/raw/strain_genome_records.tsv
    sha256: 47ed80be55660aad4bd82d37d889ea60f8686cec1aeeccf72e5af22bf43728ab
    role: context
  - path: data/raw/strain_related_records.tsv
    sha256: c33a9bf4c6b94dc6971f1c0d46565092c37ba7c2d462a6bc9c20ccbf58fb9c56
    role: context
  - path: data/straininfo/MANIFEST.yaml
    sha256: 25dd601c8cf6d4d84e5cc756d1e642ebef89f565bd31967152bf0026fa072847
    role: context
  - path: data/taxa/PATHS.tsv
    sha256: f8f2e0721cb6839b30530b44be0d3004b9f0e6e2d4be8736f235b10117a8bd99
    role: context
  - path: data/taxa/archaea/methanocaldococcus_jannaschii.yaml
    sha256: 86c66fe58f0c5d7505c3286c13e7fc5c1b21af40cbf0a1f7c722642aa6728149
    role: target
  - path: data/taxa/archaea/methanocaldococcus_jannaschii_dsm_2661.yaml
    sha256: df8dbfe5d80d6bd59745915fe3e11ed8522c525028047e9d26562d43dcbabda4
    role: target
  - path: data/taxa/archaea/saccharolobus_solfataricus.yaml
    sha256: 0666c680a892bb6a4d694c13afe53db1b56545e9dc8a0d81e27a028a95f1d6fb
    role: target
  - path: data/taxa/bacteria/acetobacterium_woodii.yaml
    sha256: 5230db65344dd60acf05b122b63bfe2f83f478d039f221bf4d7968b7db1ebd39
    role: target
  - path: data/taxa/bacteria/achromobacter_sp_jub104.yaml
    sha256: 26b632ebff370ddd07acf50d8cd595d08963dccd08fa5951ec8f2a7c3f93977d
    role: target
  - path: data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml
    sha256: 596bbf35eaf448bccd4dd1042ee2212994a723371c01ac7c93dc0a629c45a307
    role: target
  - path: data/taxa/bacteria/acidicaldus_organivorans.yaml
    sha256: 3d8f207bb388f7fd41ae1e2315d6ebbf3f938f99a209705a34722d8d31c49977
    role: target
  - path: data/taxa/bacteria/acinetobacter_bohemicus.yaml
    sha256: ce1aed420886f258c1a6277f3cac55271171b96bf235e9630642d6f377168a0b
    role: target
  - path: data/taxa/bacteria/bacillus_subtilis.yaml
    sha256: c18a94f3f985be593e7996361963113de427f9aa452be06836045ade160858c5
    role: target
  - path: data/taxa/bacteria/bacillus_subtilis_subsp_subtilis_str_168.yaml
    sha256: 03fe311caf2b5ba40ec9e0dfa267e99f594621fb6977b2dae4beb0a4e2f8215a
    role: target
  - path: data/taxa/bacteria/campylobacter_sputorum.yaml
    sha256: d36195dc394fa4c68dd65292205411c4cd1fbc710f6e4e6e0bd4379c39e53847
    role: target
  - path: data/taxa/bacteria/escherichia_coli.yaml
    sha256: a05ad9777729258374684d392aa8c82c8acd4cc8f5e9d0782e0944c0d83df435
    role: target
  - path: data/taxa/bacteria/escherichia_coli_k_12.yaml
    sha256: d18e823be5f1107219c8b69018517972ebbee0adf066e100cd01eabf0dfa3428
    role: target
  - path: data/taxa/bacteria/escherichia_coli_str_k_12_substr_mg1655.yaml
    sha256: 476768d084ffadd4e0d1dc3fc4c40605d27c3b08ba0eb05e7fb7b8460f584f7b
    role: target
  - path: data/taxa/bacteria/pseudomonas_aeruginosa.yaml
    sha256: 0e957c8b22ef46ddc68f9d68090a74030961e6c088ecab7be83cf8200346a4c1
    role: target
  - path: data/taxa/bacteria/pseudomonas_aeruginosa_pao1.yaml
    sha256: 653117b4e2cf65bb33f8eae86b62fe751d1f23f269a513333d3be8dcebf9124a
    role: target
  - path: data/taxa/eukaryota/acanthamoeba_castellanii.yaml
    sha256: 969e4e46219d0635b36eca944bc6fe814538743b17ae1923a2b7eed1b6870144
    role: target
  - path: data/taxa/eukaryota/cryptococcus_deneoformans.yaml
    sha256: 90ed37316d8ea747fdcf3ee3c208e7f34cfa96b9d9a504b5ff6f346fe21fefa5
    role: target
  - path: data/taxa/eukaryota/cryptococcus_deneoformans_b_3501a.yaml
    sha256: 28846cf07c1deb3acf5a63cf5470004db24b7eaf227dabb959aa7a24c12a68ce
    role: target
  - path: data/taxa/eukaryota/cryptococcus_deuterogattii.yaml
    sha256: 361df09d787a4889a5a8753f90adf661283f8f555fba9547d4ece43aa4cd8f24
    role: target
  - path: data/taxa/eukaryota/cryptococcus_deuterogattii_r265.yaml
    sha256: c0a7978eae1b0f1abeba6c77112ecbb1831baecafe2ef3cd95f1c7e09c35a955
    role: target
  - path: data/taxa/eukaryota/cryptococcus_neoformans.yaml
    sha256: aa39d31f6c99383160190706b492b75611291fd08c5aa1e5376986cc4b802767
    role: target
  - path: data/taxa/eukaryota/cryptococcus_neoformans_h99.yaml
    sha256: 0c8601083669700ac81d724d4935bdb5a0114690fa88c05e74da5c5167e648ba
    role: target
  - path: data/taxa/eukaryota/saccharomyces_cerevisiae.yaml
    sha256: 891830d3ddc3ab0ac0dcbf6242cee26677c6a18642c2d604f66ad1e52e2d5121
    role: target
  - path: data/taxa/other/human_gut_metagenome.yaml
    sha256: 1cdc36b868637c79dff9dcbc8c6e55cb337eebb40a8d5cad04eaf6cccdae7667
    role: target
  - path: data/taxa/other/uncultured_organism.yaml
    sha256: b781c4f60613c01b9e030395c28add69d1d84baf5073b68ae7c1bfaf25e57a67
    role: target
  - path: data/taxa/other/unidentified.yaml
    sha256: a4118112c10a22dcac04995abb8f2d161a3ff51c0a67816ac0188ed610b7e1b6
    role: target
  - path: docs/ALLTHEBACTERIA.md
    sha256: a1b0c298988782ad4b7dbb80c661c483a67cd0e478366eddbea7d1ba7595e7cd
    role: context
  - path: docs/CURATION.md
    sha256: 14e4fca4a744e8ba139b4028bdeb92cdcf1a1f920be3b38268b00de7aeb4db2f
    role: context
  - path: docs/HARMONIZATION.md
    sha256: d18209d892f4b0e04cac422d626dd4fe0e48f44ca6d1b6a973fae8d2704ee3ec
    role: context
  - path: docs/SCHEMA.md
    sha256: b59bb8331e816999cb214cc5ca6cdb10afe5e008b94a736245310cfdf644729a
    role: context
  - path: docs/SOURCE_COVERAGE.md
    sha256: 43f17c3c80815d395136aab53f310be3190a8d614a45fc2f4a3942faeb0bc9e9
    role: context
  - path: docs/STRAININFO.md
    sha256: 65d274e7126fcf7810da746366b0e60c1957f05df9016fb0900600932b278241
    role: context
  - path: docs/STRAIN_GENOMES.md
    sha256: 7cfdbc8a600173d6569f885b409b1543098bb6022e8764324d91879eaed2b597
    role: context
  - path: docs/corpus-review-coverage.md
    sha256: bca3a0ed8315abff8ec9f61f4258d3398b64b3941e9f61ea5b236d77122f8a1f
    role: context
  - path: docs/legacy-review-inventory.tsv
    sha256: 275df7f9fdbef59d1e53428f4a211079bb443a32b30d23accbd67111c82d2404
    role: context
  - path: docs/record-review-profile.md
    sha256: bc2074242edcf09f510aae8d9cf40961ea0c1155ca497808765bdabfb35ee721
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: docs/structured-review-batches.tsv
    sha256: 023ac83c94ea72c7822acb3b111e5dddb41b1df8304f5b7ec4146883557ebce4
    role: context
  - path: docs/structured-review-inventory/part-00.tsv
    sha256: 8f949dcf5099669bba825f91d035731ffeead061c26c85066a94a07cad629c7c
    role: context
  - path: docs/structured-review-inventory/part-01.tsv
    sha256: 4178baeacc58f185d684eb52f80dfdfc149e96b4b0b4f6cefbc321153cf93787
    role: context
  - path: docs/structured-review-inventory/part-02.tsv
    sha256: 4255d240d3a26e7ad5f988b9ec81596073be5b6712f72f4cf58618cf1eef2135
    role: context
  - path: docs/structured-review-inventory/part-03.tsv
    sha256: 08ba38cb926c3c393f59ab3d48bf3d5b9baf5d7c4aa6ceebd959fb0c3d83e4b3
    role: context
  - path: docs/structured-review-inventory/part-04.tsv
    sha256: 979e1b6195108545e859c29e7c98484ccb1a84c64fc9527dbf282651077125ac
    role: context
  - path: docs/structured-review-inventory/part-05.tsv
    sha256: 67aeb11f448d913d1e2e3886c4bbdda62626fe5724afe162f9c130c3dd7076d7
    role: context
  - path: docs/structured-review-inventory/part-06.tsv
    sha256: 29e0020e9c24681e701335d57b90dc4bc1783e6d4b10dceea1736d493efbe3dc
    role: context
  - path: docs/structured-review-inventory/part-07.tsv
    sha256: 31684cf3703b4093bc4ab048c5fb16190b75ff1fa322f792e034a9340d0977e7
    role: context
  - path: docs/structured-review-inventory/part-08.tsv
    sha256: b258608d4118fc5f9a446060599f22bcc2308622b2da755d4e3da5b3f79974f1
    role: context
  - path: docs/structured-review-inventory/part-09.tsv
    sha256: 16dabe1cbb6af3e5d33bda083e2e6767fa477818dc6316927d15ba7f910d408e
    role: context
  - path: docs/structured-review-inventory/part-10.tsv
    sha256: 2a9bfec777a396f85c01de48fc2bf2ba542eb7fe56fd2bfb27e483e3597cdbb2
    role: context
  - path: docs/structured-review-inventory/part-11.tsv
    sha256: 9667b45e5fa9a6c0cde0a8ffbfbd6856b2d101aff2aeda7d70a13601e923125a
    role: context
  - path: docs/structured-review-inventory/part-12.tsv
    sha256: 135d2cc3ad778d73a67aea9eb1d4a696a195589ea721cc815b9151c8935742f0
    role: context
  - path: docs/structured-review-inventory/part-13.tsv
    sha256: 944a7bd4e7809a8bd71c8e0d9aa1b46f2625c267b7d922bf06d2a5dee8c275de
    role: context
  - path: history/infrastructure/cycle12-stage2-causal-graphs-curation/2026-11-11T081500Z-Antigravity-c12s201.yaml
    sha256: 01470423c0a98f7ddd794f9191ab49f7b9bb640e257042dec7baea98f114ab28
    role: context
  - path: history/infrastructure/cycle12-stage3-uniprot-protein-curation/2026-11-11T121500Z-Antigravity-c12s3p.yaml
    sha256: 31b0ef66ec28ce0824697f7c9bdefa167e759d615b5d0f9a965815dd4af65d4f
    role: context
  - path: history/other/cycle12-stage1-bounded-frontier-audit/2026-11-11T052400Z-Antigravity-c12s101.yaml
    sha256: 27d429dba2fa0f957fa91356f963d9390b86258c9c69174eac14b4846563a599
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-00/review.yaml
    sha256: b0955608fbc45a75a6b27ace8714647ea12978fda24673b30b417a3811dcf10d
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-01/review.yaml
    sha256: c6a4f1841d17e7b85c47514a31d9f9a144c761f64c5d1f4d5259981b7af01a4f
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-02/review.yaml
    sha256: 447013dc9934b823bd8ddffa4e84c7e35a36427685fcf0f2497aa573f56d9a5b
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-03/review.yaml
    sha256: ae62f7bd7318dc6e189cd7ba1b5aab0a080f0c26358d40e6743e25a90d7e0890
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-04/review.yaml
    sha256: c314ee94ecfdcb4798ffb38bd9e1e733d14fa2f6585d291469b6ae168f183a8a
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-05/review.yaml
    sha256: c58d03d92aaaa2fd1409471243525f1894bc4bffa12c7db7effd283be048aa7e
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-06/review.yaml
    sha256: 690cff513e6f21df1327e25db6e46ae0bf1a7e97988000465b074edba0136cbc
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-07/review.yaml
    sha256: b4a87e3f831e816f031c1623de6fcf62b2f4ad2321a633926cb5a7144fd028a6
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-08/review.yaml
    sha256: f84c74e6a5f49ec4392b45870f02e801a2f8d80ecc64057c8058cfde32f084a6
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-09/review.yaml
    sha256: 5fa7926db598d6922b9daf75f5ea87c2ced9cf671686873660346a6a02f6d0af
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-10/review.yaml
    sha256: 422cde8afeebf4b840b817c7fdf2788e322f1a80591591b17e703cf4109ea993
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-11/review.yaml
    sha256: 548610609ee6427b8b3043b2bd9225603ec50d473f56824ee6392f52d15d1b15
    role: context
  - path: reviews/structured/20261018T080549Z-structured-review-shard-part-12/review.yaml
    sha256: b998eba7f0a743540ae0777a3def845d1ac36a2812f9b1752d5e6e852d3b47e4
    role: context
  - path: reviews/structured/20261019T052200Z-structured-review-shard-part-13/review.yaml
    sha256: 79fc333f064e7f46742d1b186c3f1f04b69aa5199181fac72f430998f6e2a16c
    role: context
  - path: reviews/structured/20261021T043201Z-stage2-causal-graphs-assessment/review.yaml
    sha256: e64b410aa540af8c73bba692ef466f86da130efb697789382da6a88756b9d2d1
    role: context
  - path: reviews/structured/20261021T094500Z-stage3-protein-examples-assessment/review.yaml
    sha256: 8e34dc97dcbc49098890e69e4b270e44d80eac4cc562820fb5f4035c33c94552
    role: context
  - path: reviews/structured/20261021T163800Z-stage4-corpus-record-review/review.yaml
    sha256: dffeef8bb90f373e6f5e07eeb00eb004db9959bb363afe50a0dabf641a6e1c73
    role: context
  - path: reviews/structured/20261022T012228Z-stage5-remediation-review/review.yaml
    sha256: 03b115f58a186b6a5d8c66d4b8674ef98c08c33060973bb6f0e9f6ca31f46297
    role: context
  - path: reviews/structured/20261022T141500Z-cycle2-stage2-causal-graphs-curation/review.yaml
    sha256: 2ce928e84e482b2157d142b4a8b5705c27d44614ba847ef3a2f93bd6495920df
    role: context
  - path: reviews/structured/20261022T190800Z-cycle2-stage3-uniprot-protein-examples/review.yaml
    sha256: 59953c982d1e92acf785dd8372a7dc46e83520cf71c1cce53dd205847f54b9df
    role: context
  - path: reviews/structured/20261023T073200Z-cycle2-stage4-corpus-record-review/review.yaml
    sha256: 9e2dca9e61630c11ba99a43b54e3b880bc86db36e7a523d828beea5f2a01669a
    role: context
  - path: reviews/structured/20261023T110500Z-cycle2-stage5-remediation-review/review.yaml
    sha256: 0a85994963f42e44008c492ae5125554794372bbfd3699f18f65292f84f20035
    role: context
  - path: reviews/structured/20261023T193500Z-cycle3-stage2-causal-graphs-curation/review.yaml
    sha256: 73d78daf5e719b3e0a611165675a32c33d4d61379590086b34d1485cbe499c15
    role: context
  - path: reviews/structured/20261023T224500Z-cycle3-stage3-protein-examples/review.yaml
    sha256: 7390287e69e64500a83482da9739f503fc1c96fb21e8e47c0419218125646959
    role: context
  - path: reviews/structured/20261024T021500Z-cycle3-stage4-corpus-record-review/review.yaml
    sha256: cb1ccb504a32420345b96eda530e18340047254b3ceba85bf62ca79a92f21013
    role: context
  - path: reviews/structured/20261024T055500Z-cycle3-stage5-remediation-review/review.yaml
    sha256: 3d224b63630b1563c0eea81f48c5dfead6ead47f6a635b093ee945e689be58a2
    role: context
  - path: reviews/structured/20261025T062915Z-historical-review-metadata-batches-0014-0051/review.yaml
    sha256: 54b705c7ed643dcd45c61f9764cedef56e0b81e9dc28f2be70d07982deb8ec41
    role: context
  - path: reviews/structured/20261025T232500Z-cycle4-stage2-causal-graphs-curation/review.yaml
    sha256: 68414fafffa12b3064a7d83b959664981ec27eafac3110db83e81f69f6145596
    role: context
  - path: reviews/structured/20261026T034000Z-cycle4-stage3-protein-examples/review.yaml
    sha256: 5a2aad69ea22951b0bfc248d995ba2bc9713fc06e5bba0d6a1fb4b6db71e8dbe
    role: context
  - path: reviews/structured/20261031T075300Z-cycle4-stage4-corpus-record-review/review.yaml
    sha256: 1b11b25b12ca19622713a3bc8af86799267ab8170dfdf5ffe0e9a0c934befd7d
    role: context
  - path: reviews/structured/20261031T113500Z-cycle4-stage5-remediation-review/review.yaml
    sha256: e4a17937b3e48df28d6daf0a89affa306584a021ecd8a7e0d5751eda9cff77c8
    role: context
  - path: reviews/structured/20261031T231000Z-cycle5-stage2-causal-graphs-curation/review.yaml
    sha256: 9708380f5b3f7103997c17d7dc7ac5270c8bceb53cd1bf41d206e4aae2279451
    role: context
  - path: reviews/structured/20261101T040500Z-cycle5-stage3-protein-examples/review.yaml
    sha256: 1d72225f759ec2450999f1fcbfcdfe501aca8abdc6c4253908a4060791d17b4d
    role: context
  - path: reviews/structured/20261101T091500Z-cycle5-stage4-corpus-record-review/review.yaml
    sha256: a84818960048b71aea3272e2e89996f65858479f71df0de79a708fda1111ade0
    role: context
  - path: reviews/structured/20261104T083000Z-cycle5-stage5-remediation-review/review.yaml
    sha256: 284733c80df8c06df370d65a69a2f6d75e50be08a0e2a30bb549c5a8419d1609
    role: context
  - path: reviews/structured/20261104T185500Z-cycle6-stage2-causal-graphs-curation/review.yaml
    sha256: 55af9ca5c908df8baf888c0102a5e5ece1aab969f507fbe8b77bcd7b6137e4b4
    role: context
  - path: reviews/structured/20261105T015451Z-cycle6-stage3-protein-examples/review.yaml
    sha256: 86148f8a8c907acab46528dc2f5c9303fa7a798d1fb10735127711e67cd97dc2
    role: context
  - path: reviews/structured/20261105T042500Z-cycle6-stage4-corpus-record-review/review.yaml
    sha256: 674779ade77420228644f8c27a9318e3a85d71452f78c5624c89e6d749282a25
    role: context
  - path: reviews/structured/20261105T082500Z-cycle6-stage5-remediation-review/review.yaml
    sha256: 3dbe8f98910ee1e64af301b05d9dd278579d3435c137ebca832d59e72aa580ff
    role: context
  - path: reviews/structured/20261105T173500Z-cycle7-stage2-causal-graphs-curation/review.yaml
    sha256: d106d19b877ca382e38197e4bb4f1d42d381cb354a669a39d65aca3cdafc217d
    role: context
  - path: reviews/structured/20261105T212000Z-cycle7-stage3-protein-examples/review.yaml
    sha256: d30c5427cf37928e0763958663d0a7a325a12d175651cffba1dc9555778def6e
    role: context
  - path: reviews/structured/20261106T002500Z-cycle7-stage4-corpus-record-review/review.yaml
    sha256: a4f425da561fec8d9b1df320c11d015be6814d5928a5684c1fbf72231088187c
    role: context
  - path: reviews/structured/20261106T030000Z-cycle7-stage5-remediation-review/review.yaml
    sha256: 65edc5729c6a28cd363b586a571e7a9342e13705dfc5b98cbbbe58220716acd4
    role: context
  - path: reviews/structured/20261106T212000Z-cycle8-stage2-causal-graphs-curation/review.yaml
    sha256: 303cdcf3057b7b4f0ba1382fcc1a6e33d1844c549c5b3859aae6634a00d155d4
    role: context
  - path: reviews/structured/20261107T085000Z-cycle8-stage3-protein-examples/review.yaml
    sha256: 838ab732bd2341089786833dbd1d1a8b1eabaa7abe03e807c750784f31bac158
    role: context
  - path: reviews/structured/20261107T134500Z-cycle8-stage4-corpus-record-review/review.yaml
    sha256: c942d28fe1cb5d1ff1e9c20e758a306e0e637354beb9e573ade52b8e36dc4b8d
    role: context
  - path: reviews/structured/20261107T163000Z-cycle8-stage5-remediation-review/review.yaml
    sha256: 3fa0e0d95c00867d3869bfe96e03712217961adfc6cae772f974c4c4dcaa4279
    role: context
  - path: reviews/structured/20261108T022500Z-cycle9-stage2-causal-graphs-curation/review.yaml
    sha256: 77f9ba12a50e07925cbe1a472d38de422090e5cc63454a0ca64ab116e80cf882
    role: context
  - path: reviews/structured/20261108T070600Z-cycle9-stage3-protein-examples/review.yaml
    sha256: 4b4330bf3c991ede719cd95f2a055f1faa8bfb8c15cb73cace087c571e231e56
    role: context
  - path: reviews/structured/20261108T101500Z-cycle9-stage4-corpus-record-review/review.yaml
    sha256: 5ee1f2c838c336564f57db9dc11570d42ebbc6bc9f3b9138963256aa2d33e4e9
    role: context
  - path: reviews/structured/20261108T134500Z-cycle9-stage5-remediation-review/review.yaml
    sha256: 68ac028eedde0f52081f0f859877c29cc86c2dc1031f1bea35cd6e3af10dce09
    role: context
  - path: reviews/structured/20261108T233000Z-cycle10-stage2-causal-graphs-curation/review.yaml
    sha256: 5226013fcfa19d699595beb82e05f4d9a2383c9d602db6de9e69a1ee7cfcb9f7
    role: context
  - path: reviews/structured/20261109T025500Z-cycle10-stage3-protein-examples/review.yaml
    sha256: 3afa6e4f874ab8bf70b6e10c7d04aec983d217823a6edebd6a8e3ba26d363f17
    role: context
  - path: reviews/structured/20261109T085000Z-cycle10-stage4-corpus-record-review/review.yaml
    sha256: 3d472752355eb9d81edaf0450fdbe6dce88cc5d9670a0b4fa57dde79e1acc8d2
    role: context
  - path: reviews/structured/20261109T173000Z-cycle10-stage5-remediation-review/review.yaml
    sha256: 93fe4ec109541f63ea0b9d0795b2acaf297b303f8ae63750decf262ea52fe993
    role: context
  - path: reviews/structured/20261110T112500Z-cycle11-stage2-causal-graphs-curation/review.yaml
    sha256: b91895bf535ddc5d185955e9aa6c91082d114cc0b6fb80b86241cba73544e1cd
    role: context
  - path: reviews/structured/20261110T144500Z-cycle11-stage3-uniprot-protein-curation/review.yaml
    sha256: 66967d26cc4ad0b2dea2f2fbaa14d47ca8cb64729fa93e83cb8f7ec7ae98ee03
    role: context
  - path: reviews/structured/20261110T193500Z-cycle11-stage4-corpus-record-review/review.yaml
    sha256: f9d33288c03e83f160a360995b11f775a0b33210045be68464d8390dd3a5535c
    role: context
  - path: reviews/structured/20261110T224800Z-cycle11-stage5-remediation-review/review.yaml
    sha256: d56be122edf4db7946abb05da3728aad603c32185f311e4a2853fa4c3b52112f
    role: context
  - path: reviews/structured/20261111T082500Z-cycle12-stage2-causal-graphs-curation/review.yaml
    sha256: 0c643eed5f1f787aaa058cb890dba9d66c1e54a5c23601a11542efd038da1687
    role: context
  - path: reviews/structured/20261111T121500Z-cycle12-stage3-uniprot-protein-curation/review.yaml
    sha256: 601fbf76b19523608f52b65745f6432537c488807742fe77a15ea60f28a1c323
    role: context
  - path: reviews/workflow/latest.yaml
    sha256: 5aa7f0305fce37f942f0c6fc882525da4af2c6f80d550b40fc57850737c0eb43
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000001/stage-04/revision-0001/evidence.yaml
    sha256: 4d5428357f5317ef1faad82e61541ba4496e5ba417423473094a2da677ba062b
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000001/stage-05/revision-0001/evidence.yaml
    sha256: 9cb21f3aea37f71bef99929badad120b34a52356b30d0821b6330c29e4b0ed95
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000001/stage-06/revision-0002/evidence.yaml
    sha256: 9de2199c1200db86b7ba82a2d1f3221370b32daef98a009d8871918bad7e9494
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000002/stage-04/revision-0001/evidence.yaml
    sha256: 8caefcb86991394e4afaccf9a2eab3da631814df4309f4b68b8b0dffcb4400a3
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000002/stage-05/revision-0001/evidence.yaml
    sha256: d433bc519d9f52a03cc317c0629e341142e0ce1be71b7a36a44b3baa78103b77
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000002/stage-06/revision-0001/evidence.yaml
    sha256: 4e40659113e0e1e16e11e1ea97a4b0f3ae5ac886947b9909adf6483cfa239b1d
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000003/stage-04/revision-0001/evidence.yaml
    sha256: 61289baeabe1ab7d9479903ef6fad54c27bd820d4ddfbacd06e2599fcda9cce9
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000003/stage-05/revision-0001/evidence.yaml
    sha256: 120eb31292da8f565ec0a049c53ec40ddb27e49e92c2d07cb746c9cae1dffbcc
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000003/stage-06/revision-0001/evidence.yaml
    sha256: 6b1bd2dde1e7edfc11f6eb19fe0708a6e016529cd49c6ffb1bc3d728e90adb87
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000004/stage-04/revision-0001/evidence.yaml
    sha256: 4672aced36cd0627bc138dd1f4304d284c7e694ff8d11e47d004438d494813e6
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000004/stage-05/revision-0001/evidence.yaml
    sha256: 152b44b038340f5b98f2bc9f7648e7d90ab9877fcd586fe65d9f3663ab3d8654
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000004/stage-06/revision-0001/evidence.yaml
    sha256: 95af53a709f41725a9976d768fa43a206f62d77a0a43b5f08bfc7acd484e4e00
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000005/stage-04/revision-0001/evidence.yaml
    sha256: becdd1ca384a104cfe671c3830a598047631698520d326edbdc60767a75470ea
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000005/stage-05/revision-0001/evidence.yaml
    sha256: e3ece75c55ce377f8013a63c46ea48362d88b37f4a6d8cd70a1655151457410c
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000005/stage-06/revision-0001/evidence.yaml
    sha256: 714c0866aa7ec74fcf11cc1b7364679069dda2dae66a09035da2ca73e0863bed
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000006/stage-04/revision-0001/evidence.yaml
    sha256: 3011efd6f4e9da3067d2bb3691a3b6de1ff32ef670583f0b3b63f5242ba9e343
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000006/stage-05/revision-0001/evidence.yaml
    sha256: 2ba5d07685b44e46f38c0c5007a445a576e315f91285d54f81043b4ddc9a04f7
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000006/stage-06/revision-0001/evidence.yaml
    sha256: e217160eee2ca4e5499ac8a2b74ef63a1cf518059bcd8046b4c10c31f4caa5c4
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000007/stage-04/revision-0001/evidence.yaml
    sha256: a73e1ca2c37dc0ee64580392a3b7a0483a88bd6d3180f43d7a8b0bdc04fc1579
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000007/stage-05/revision-0001/evidence.yaml
    sha256: 2e33c8bcdf8b5de4dd73ae5bfc7c606f777ebde51e6d79a0c98aa839fa030d03
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000007/stage-06/revision-0001/evidence.yaml
    sha256: 3bc6f9a25d21b83c541ec5be4c1771e1663acf818a3e82c2e15185b6ae7d6efc
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000008/stage-04/revision-0001/evidence.yaml
    sha256: faa4c0e49a384bfa0416ba743916c946a0cbda69911ab26c146f75cfe2d7705f
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000008/stage-05/revision-0001/evidence.yaml
    sha256: 28c1756bc3846e03a7235efc35c4546abf5153d92fc2e933ae89510b557a306d
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000008/stage-06/revision-0001/evidence.yaml
    sha256: 890f632507224f09ec39ccbe960bcf8931182eb50db5818dd9f2ca20e50db9d1
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000009/stage-04/revision-0001/evidence.yaml
    sha256: 4535eb3140cea59cad9fab0ba54be1f0155f9d58f462397053333a5bab7acd15
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000009/stage-05/revision-0001/evidence.yaml
    sha256: eb6668bce90446014d5f4e814a3234c4bb1fa6c0e7004bb83b6aafc5668819e8
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000009/stage-06/revision-0001/evidence.yaml
    sha256: 0eb250289d7e9be72f56814bb0b729456829f583a0c285b5a952c0a415dddfc1
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000010/stage-04/revision-0001/evidence.yaml
    sha256: 999ec0f299a721ffc1412a9c5b708b31566adc99b284014582cd93a756c5e1d3
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000010/stage-05/revision-0001/evidence.yaml
    sha256: c1bedafa8f5f8e7b9a2a7f0da2025b506811853c82aa937f6476b53d4fbadbe5
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000010/stage-06/revision-0001/evidence.yaml
    sha256: e02d885e9801d864a434c28b208dc415c4a38a1c558f4db7cf60b180c4a11391
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000011/stage-04/revision-0001/evidence.yaml
    sha256: 746533072d675a21fafd48552417e1f19721f595fbdd21edd2c6642c0cbb6898
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000011/stage-05/revision-0001/evidence.yaml
    sha256: 3698ed2ef6e22c2f0b049fd91e8cce2a3de8aa71e3de67a7413a70fd75dfc6ed
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000011/stage-06/revision-0001/evidence.yaml
    sha256: a63565768febf80ecd5220d86c3053eec37724faf49e67b5c65941714979defa
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000011/stage-06/revision-0001/implementation_plan.md
    sha256: 6f54cffb7077399a863a7891694ef899aef6e0da807c751937d60040bffc3367
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000011/stage-06/revision-0001/infra_snapshot.md
    sha256: f273690c4b45f4e8a64754d6728450b18583598290fcecf58e0a35e000c85299
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000011/stage-06/revision-0001/validation.md
    sha256: 42780c2a9363ae9f5698e4d4b6a8f4ed256d22f1f87412594cc169c5d521904e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/check_provenance.py
    sha256: a2d6a4ace878c9e5d7e140278873fdcb44ba17b371c3adaff135f00922da5b2a
    role: context
  - path: scripts/corpus_review_inventory.py
    sha256: 1985bbaccb1c451e1f9adc6f74479f15e968e9524914189cbc118d02ebf8fe9d
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_pages.py
    sha256: de2984d4c5479778e83f9d1a6fb9ba67f8fbd27d42537fbe2b5151f60f1c0342
    role: context
  - path: scripts/run_qc.py
    sha256: d3a8e398b0484fef1ce4ae13e639a03dd41467c1d597d753132e4dba04df9da3
    role: context
  - path: scripts/validate_history.py
    sha256: 4c66a472e4540d107a36cd0665ff8c2d140edab65935f0ea30735a6e2204b945
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: scripts/validate_strict.py
    sha256: d0d75cc805cc746053076b5f75f5e6c817ab15c75a9362f8ce3be53bd4ec7382
    role: context
  - path: scripts/verify_corpus.py
    sha256: faa673e0dbb0388b851c8d8b128aa26e312c2d297ca3686acf029a90cc004537
    role: context
  - path: src/taxonmech/extract.py
    sha256: 15349b9935d9c28cc4a0e037928161cf57f9bf145523cd99ec02bac32a00657b
    role: context
  - path: src/taxonmech/ncbi_taxdump.py
    sha256: 83e3bfd53721a1f85291022511de6504d84caa58e899c0fd8d1797e9f00f67cf
    role: context
  - path: src/taxonmech/report.py
    sha256: 18475a2415154589e79fa9153bd5f97801d300a2abe77f0186d41c058f9979ee
    role: context
  - path: src/taxonmech/schema/history.yaml
    sha256: b01b06f1b9a37db205c26c31ec0fd910690848507c7e1bfb73b424ac0829c52d
    role: context
  - path: src/taxonmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/taxonmech/schema/taxonmech.yaml
    sha256: 60747327658d0e2560ac9e58fb6e9a19cf711266300f1eff8b5c64e2917020ad
    role: context
  - path: src/taxonmech/seed.py
    sha256: e8f11824141f8414943fea60e1d1b088f947e65f912aef36ec4ec698c7f6694e
    role: context
  - path: src/taxonmech/templates/base.html
    sha256: 91405ee9a3d8534c95253812be5f1ad8716a335d1a8795f2527f1b076cca0f35
    role: context
  - path: src/taxonmech/templates/index.html
    sha256: ba9e387ebe4953ce9ae1064336bd2dd7c89ce4fe41ac490f077f48ba982b6687
    role: context
  - path: src/taxonmech/templates/taxon-content.html
    sha256: 9562204e103755b648b32234cf001253e855a64bb46f5de1eb372b5fcf7ad3a2
    role: context
  - path: src/taxonmech/templates/taxon.html
    sha256: 7df5b22500adefcb89363c23a6b74ccd0da4fa34a1f73f2997758099cf3253df
    role: context
  - path: tests/test_causal_graph_overlays.py
    sha256: 9f4435e559c5157eaa3028da7f21b80c83b33390b3c6ec8631bac06a83a0231c
    role: context
  - path: tests/test_corpus_review_inventory.py
    sha256: fc566c84005c7b56719ab3d7ec4e127f0fc902d0a3dba8f3d44f06e2c382da11
    role: context
  - path: tests/test_schema.py
    sha256: b517063dea4bccf4f1b8d4b57b6983b5d6ec094005669ed139339199340a1a51
    role: context
  - path: workflow/mech-workflow.yaml
    sha256: d1d4a9dc05f4d048381106ef4f463cdda0a0666d1021f273aa948b2fc8c5773b
    role: context
  - path: workflow/parent/workflow.yaml
    sha256: 66194b3aba4540e9ee7adf91bc1fd7fb597aede130ef1603031a92002152e1d8
    role: context
scope:
  description: Frozen 626,048-record TaxonMech corpus across data/taxa/bacteria/ (605,695),
    data/taxa/archaea/ (14,013), data/taxa/eukaryota/ (6,331), and data/taxa/other/
    (9), reconciled against docs/legacy-review-inventory.tsv (23,883 records) and
    docs/structured-review-inventory/part-00.tsv..part-13.tsv (602,165 records) with
    27 representative cross-domain, verdict-stratified, and causal-graph-enriched
    TaxonRecord files bound directly.
  selection: All 626,048 in-scope TaxonRecord files in curation/seed_scope.tsv and
    data/taxa/PATHS.tsv reconciled against the frozen review inventories, plus 27
    directly bound representative records spanning Bacteria (13), Archaea (3), Eukaryota
    (8), and other (3) across pass, pass_with_limitations, needs_curation, blocked,
    and Cycle 2-12 causal-graph/UniProtKB cohorts.
  coverage: sampled
  population_size: 626048
  sampling_method: Complete historical inventory census with a separate selection
    of 27 exemplars spanning domains, verdicts and overlay coverage. The strict check
    tested only schema conformance. The overlay test used its own set of 15 targets.
  reviewed_target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
targets:
- target_id: NCBITaxon:562
  path: data/taxa/bacteria/escherichia_coli.yaml
  label: Escherichia coli
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_562.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:83333
  path: data/taxa/bacteria/escherichia_coli_k_12.yaml
  label: Escherichia coli K-12
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_83333.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:511145
  path: data/taxa/bacteria/escherichia_coli_str_k_12_substr_mg1655.yaml
  label: Escherichia coli str. K-12 substr. MG1655
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_511145.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:1423
  path: data/taxa/bacteria/bacillus_subtilis.yaml
  label: Bacillus subtilis
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_1423.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:224308
  path: data/taxa/bacteria/bacillus_subtilis_subsp_subtilis_str_168.yaml
  label: Bacillus subtilis subsp. subtilis str. 168
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_224308.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:287
  path: data/taxa/bacteria/pseudomonas_aeruginosa.yaml
  label: Pseudomonas aeruginosa
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_287.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:208964
  path: data/taxa/bacteria/pseudomonas_aeruginosa_pao1.yaml
  label: Pseudomonas aeruginosa PAO1
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_208964.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:2940590
  path: data/taxa/bacteria/achromobacter_sp_jub104.yaml
  label: Achromobacter sp. JUb104
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:3121604
  path: data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml
  label: Acidaminobacteraceae bacterium
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:1435036
  path: data/taxa/bacteria/acinetobacter_bohemicus.yaml
  label: Acinetobacter bohemicus
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:209650
  path: data/taxa/bacteria/acidicaldus_organivorans.yaml
  label: Acidicaldus organivorans
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:206
  path: data/taxa/bacteria/campylobacter_sputorum.yaml
  label: Campylobacter sputorum
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:33952
  path: data/taxa/bacteria/acetobacterium_woodii.yaml
  label: Acetobacterium woodii
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:2190
  path: data/taxa/archaea/methanocaldococcus_jannaschii.yaml
  label: Methanocaldococcus jannaschii
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_2190.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:243232
  path: data/taxa/archaea/methanocaldococcus_jannaschii_dsm_2661.yaml
  label: Methanocaldococcus jannaschii DSM 2661
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_243232.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:2287
  path: data/taxa/archaea/saccharolobus_solfataricus.yaml
  label: Saccharolobus solfataricus
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:4932
  path: data/taxa/eukaryota/saccharomyces_cerevisiae.yaml
  label: Saccharomyces cerevisiae
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:5207
  path: data/taxa/eukaryota/cryptococcus_neoformans.yaml
  label: Cryptococcus neoformans
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_5207.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:235443
  path: data/taxa/eukaryota/cryptococcus_neoformans_h99.yaml
  label: Cryptococcus neoformans H99
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_235443.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:40410
  path: data/taxa/eukaryota/cryptococcus_deneoformans.yaml
  label: Cryptococcus deneoformans
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_40410.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:283643
  path: data/taxa/eukaryota/cryptococcus_deneoformans_b_3501a.yaml
  label: Cryptococcus deneoformans B-3501A
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_283643.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:1859096
  path: data/taxa/eukaryota/cryptococcus_deuterogattii.yaml
  label: Cryptococcus deuterogattii
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_1859096.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:294750
  path: data/taxa/eukaryota/cryptococcus_deuterogattii_r265.yaml
  label: Cryptococcus deuterogattii R265
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/NCBITaxon_294750.yaml
    role: Maintained causal-graph and UniProtKB protein-example overlay
  - repository: CultureBotAI/TaxonMech
    path: curation/uniprot_proteins.tsv
    role: Pinned offline UniProtKB reference protein inventory
- target_id: NCBITaxon:5755
  path: data/taxa/eukaryota/acanthamoeba_castellanii.yaml
  label: Acanthamoeba castellanii
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:155900
  path: data/taxa/other/uncultured_organism.yaml
  label: uncultured organism
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:408170
  path: data/taxa/other/human_gut_metagenome.yaml
  label: human gut metagenome
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
- target_id: NCBITaxon:32644
  path: data/taxa/other/unidentified.yaml
  label: unidentified
  record_class: TaxonRecord
  kind: generated
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  - repository: CultureBotAI/TaxonMech
    path: data/raw/ncbitaxon_taxa.tsv
    role: Pinned taxonomy and lineage inventory
checks:
- check_id: validate-strict
  name: Closed LinkML JSON Schema validation of the 27 exemplars
  status: passed
  required: true
  summary: The recorded strict command checked 27 documents against the closed LinkML
    JSON Schema. The review describes inspection of the same exemplars. Their TaxIDs
    were 562, 83333, 511145, 1423, 224308, 287, 208964, 2940590, 3121604, 1435036,
    209650, 206, 33952, 2190, 243232, 2287, 4932, 5207, 235443, 40410, 283643, 1859096,
    294750, 5755, 155900, 408170, 32644. This does not certify agreement of every
    field with NCBI.
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
  command: .venv/bin/python scripts/validate_strict.py --out /dev/null data/taxa/archaea/methanocaldococcus_jannaschii.yaml
    data/taxa/archaea/methanocaldococcus_jannaschii_dsm_2661.yaml data/taxa/archaea/saccharolobus_solfataricus.yaml
    data/taxa/bacteria/acetobacterium_woodii.yaml data/taxa/bacteria/achromobacter_sp_jub104.yaml
    data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml data/taxa/bacteria/acidicaldus_organivorans.yaml
    data/taxa/bacteria/acinetobacter_bohemicus.yaml data/taxa/bacteria/bacillus_subtilis.yaml
    data/taxa/bacteria/bacillus_subtilis_subsp_subtilis_str_168.yaml data/taxa/bacteria/campylobacter_sputorum.yaml
    data/taxa/bacteria/escherichia_coli.yaml data/taxa/bacteria/escherichia_coli_k_12.yaml
    data/taxa/bacteria/escherichia_coli_str_k_12_substr_mg1655.yaml data/taxa/bacteria/pseudomonas_aeruginosa.yaml
    data/taxa/bacteria/pseudomonas_aeruginosa_pao1.yaml data/taxa/eukaryota/acanthamoeba_castellanii.yaml
    data/taxa/eukaryota/cryptococcus_deneoformans.yaml data/taxa/eukaryota/cryptococcus_deneoformans_b_3501a.yaml
    data/taxa/eukaryota/cryptococcus_deuterogattii.yaml data/taxa/eukaryota/cryptococcus_deuterogattii_r265.yaml
    data/taxa/eukaryota/cryptococcus_neoformans.yaml data/taxa/eukaryota/cryptococcus_neoformans_h99.yaml
    data/taxa/eukaryota/saccharomyces_cerevisiae.yaml data/taxa/other/human_gut_metagenome.yaml
    data/taxa/other/uncultured_organism.yaml data/taxa/other/unidentified.yaml
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - exemplar-target-records
  - schema-seeder-validator-code
  scope_note: 'Historical result reported by the November review. '
- check_id: history
  name: Native history validation across committed history records
  status: passed
  required: true
  summary: scripts/validate_history.py passes on all 53 repository history records
    against src/taxonmech/schema/history.yaml (#83 resolved in Cycle 1 Stage 5).
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
  command: .venv/bin/python scripts/validate_history.py history
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - schema-seeder-validator-code
  scope_note: 'Historical result reported by the November review. '
- check_id: historical-counts
  name: Required historical native-unit counts
  status: unavailable
  required: true
  summary: Manifest-pinned upstream kg-microbe raw edge tables for GOLD, MEDIADIVE,
    MADIN, and BACTOTRAITS are not committed locally (though SHA-256 digests are documented
    in docs/HARMONIZATION.md), and subtree rollups apply to BacDive strains only (#8;
    taxonmech-infra-0004).
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
  evidence_ids:
  - corpus-review-inventories
  - raw-source-inventories
  scope_note: 'Historical result reported by the November review. '
- check_id: corpus-review-inventory-coverage
  name: Full-corpus review coverage and disjointness check across all 626,048 records
  status: passed
  required: true
  summary: scripts/corpus_review_inventory.py --check verified 626,048 corpus records
    (23,883 legacy + 602,165 structured across 14 shards and 611 batches) with 0 unreviewed
    records and 0 overlaps.
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
  command: .venv/bin/python scripts/corpus_review_inventory.py --check
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - corpus-review-inventories
  scope_note: 'Historical result reported by the November review. '
- check_id: corpus-review-inventory-reconciliation-tests
  name: Structured review inventory and post-curation target SHA-256 reconciliation
    regression suite
  status: passed
  required: true
  summary: Nine regression tests passed. These check reconciliation logic on fixtures.
    The real-corpus test disabled target SHA-256 verification.
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
  command: .venv/bin/pytest tests/test_corpus_review_inventory.py -k "not verify_target_sha256"
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - corpus-review-inventories
  - cycle12-causal-graph-and-uniprot-overlays
  scope_note: 'Historical result reported by the November review. '
- check_id: causal-graph-overlay-roundtrip-tests
  name: Committed causal-graph and UniProtKB overlay regression suite
  status: passed
  required: true
  summary: The separate overlay suite reported 20 passing tests. Its committed-overlay
    test loaded 15 overlays for TaxIDs 1423, 1859096, 208964, 2190, 224308, 235443,
    243232, 283643, 287, 294750, 40410, 511145, 5207, 562, 83333. The loader checks
    graph structure, event chronology and protein data, using the local UniProt table
    when present. The other 12 schema examples have no semantic result from this test.
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  command: .venv/bin/pytest tests/test_causal_graph_overlays.py
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  scope_note: 'Historical result reported by the November review. '
- check_id: target-digest-sweep
  name: post_curation_shard_target_sha256_mismatches
  required: false
  status: skipped
  summary: Unmeasured. No full target SHA-256 comparison was run.
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
  evidence_ids:
  - corpus-review-inventories
  scope_note: The number of structured records is an inventory count only.
evidence:
- evidence_id: corpus-review-inventories
  kind: record_content
  reference: docs/legacy-review-inventory.tsv; docs/structured-review-inventory/part-00.tsv..part-13.tsv;
    docs/structured-review-batches.tsv; docs/corpus-review-coverage.md
  locator: 23,883 rows in docs/legacy-review-inventory.tsv and 602,165 rows across
    docs/structured-review-inventory/part-00.tsv..part-13.tsv Group digest over 17
    paths. For each evidence reference, take its literal paths, expand part-00.tsv
    through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs.
    Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs
    SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation
    with SHA-256, including the last LF and no header.
  summary: The census counted 626,048 paths, with 23,883 legacy records and 602,165
    structured records across 14 shards and 611 batches. There were zero gaps and
    zero overlaps. It checked inventory membership and shard metadata. A complete
    comparison of identifiers, labels, ranks, domains, parents and lineages with NCBI
    was not performed. The 602,165 structured verdicts comprise 479,251 pass, 27,118
    pass_with_limitations, 95,766 needs_curation and 30 blocked.
  accessed_at: '2026-11-15T04:17:00Z'
  support: supports
  snapshot_sha256: 337cbc79a3cee8eac7ce3d1a0ec5b0d36e69a057e95db3f6f3853f57fa9d811b
- evidence_id: exemplar-target-records
  kind: record_content
  reference: data/taxa/bacteria/escherichia_coli.yaml; data/taxa/bacteria/escherichia_coli_k_12.yaml;
    data/taxa/bacteria/escherichia_coli_str_k_12_substr_mg1655.yaml; data/taxa/bacteria/bacillus_subtilis.yaml;
    data/taxa/bacteria/bacillus_subtilis_subsp_subtilis_str_168.yaml; data/taxa/bacteria/pseudomonas_aeruginosa.yaml;
    data/taxa/bacteria/pseudomonas_aeruginosa_pao1.yaml; data/taxa/bacteria/achromobacter_sp_jub104.yaml;
    data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml; data/taxa/bacteria/acinetobacter_bohemicus.yaml;
    data/taxa/bacteria/acidicaldus_organivorans.yaml; data/taxa/bacteria/campylobacter_sputorum.yaml;
    data/taxa/bacteria/acetobacterium_woodii.yaml; data/taxa/archaea/methanocaldococcus_jannaschii.yaml;
    data/taxa/archaea/methanocaldococcus_jannaschii_dsm_2661.yaml; data/taxa/archaea/saccharolobus_solfataricus.yaml;
    data/taxa/eukaryota/saccharomyces_cerevisiae.yaml; data/taxa/eukaryota/cryptococcus_neoformans.yaml;
    data/taxa/eukaryota/cryptococcus_neoformans_h99.yaml; data/taxa/eukaryota/cryptococcus_deneoformans.yaml;
    data/taxa/eukaryota/cryptococcus_deneoformans_b_3501a.yaml; data/taxa/eukaryota/cryptococcus_deuterogattii.yaml;
    data/taxa/eukaryota/cryptococcus_deuterogattii_r265.yaml; data/taxa/eukaryota/acanthamoeba_castellanii.yaml;
    data/taxa/other/uncultured_organism.yaml; data/taxa/other/human_gut_metagenome.yaml;
    data/taxa/other/unidentified.yaml
  locator: Complete YAML content of 27 directly bound cross-domain, verdict-stratified,
    and causal-graph-enriched TaxonRecord files Group digest over 27 paths. For each
    evidence reference, take its literal paths, expand part-00.tsv through part-13.tsv
    inclusive and expand NCBITaxon_*.yaml against source.inputs. Sort unique paths
    by UTF-8 bytes. For each append the lowercase source.inputs SHA-256, two ASCII
    spaces, the repository-relative path and LF. Hash the concatenation with SHA-256,
    including the last LF and no header.
  summary: Verified taxon identity, lineage, nomenclature, synonyms, xrefs, taxonomy_mappings,
    source_attestations, strains, causal_graphs, and curation_history across 27 exemplar
    records spanning Bacteria (13), Archaea (3), Eukaryota (8), and other (3).
  accessed_at: '2026-11-15T04:17:00Z'
  support: supports
  snapshot_sha256: 6fc44fa3c0a8a2d18a38c142336d8ec332e7adcb9e20f080f486e9fe78e613b7
- evidence_id: cycle12-causal-graph-and-uniprot-overlays
  kind: record_content
  reference: curation/causal_graphs/README.md; curation/causal_graphs/NCBITaxon_*.yaml;
    curation/uniprot_proteins.tsv; reviews/structured/20261111T082500Z-cycle12-stage2-causal-graphs-curation/review.yaml;
    reviews/structured/20261111T121500Z-cycle12-stage3-uniprot-protein-curation/review.yaml
  locator: 15 maintained curation/causal_graphs/NCBITaxon_*.yaml overlays, curation/uniprot_proteins.tsv
    (64 rows), and Cycle 12 Stages 2-3 structured review bundles Group digest over
    19 paths. For each evidence reference, take its literal paths, expand part-00.tsv
    through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs.
    Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs
    SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation
    with SHA-256, including the last LF and no header.
  summary: Verified 15 maintained causal-graph overlays seeded into 7 species and
    8 strain TaxonRecord files (518 evidence-backed edges across 129 PMIDs; 141 GENE_OR_PROTEIN
    nodes grounded to 64 unique live-verified UniProtKB accessions, 62 SWISS_PROT
    and 2 TREMBL, in curation/uniprot_proteins.tsv).
  accessed_at: '2026-11-15T04:17:00Z'
  support: supports
  snapshot_sha256: f266045a94650fd602f1f0a561df8da3be907ea246dd2c40bbd2d9133976ec00
- evidence_id: raw-source-inventories
  kind: record_content
  reference: curation/seed_scope.tsv; data/raw/MANIFEST.yaml; data/raw/ncbitaxon_taxa.tsv;
    data/raw/gtdb_mappings.tsv; data/raw/gtdb_species.tsv; data/raw/bacdive_strains.tsv;
    data/raw/lpsn_names.tsv
  locator: curation/seed_scope.tsv (626,048 rows) and data/raw/*.tsv Group digest
    over 7 paths. For each evidence reference, take its literal paths, expand part-00.tsv
    through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs.
    Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs
    SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation
    with SHA-256, including the last LF and no header.
  summary: 'The tables supply source identifiers, labels and mappings for the exemplar
    review. GTDB closeMatch fan-out affected 74,325 of 626,048 records across the
    legacy and structured inventories. Across all causes, 95,766 of 602,165 structured
    records had the needs_curation verdict. The two groups share 73,369 records. These
    counts do not measure all promotions under #63 or #124.'
  accessed_at: '2026-11-15T04:17:00Z'
  support: supports
  snapshot_sha256: 6830fd6888980cb792ae1ddddc33bc2e21b8e1c846e9fbe91cc82d93b2638701
- evidence_id: schema-seeder-validator-code
  kind: record_content
  reference: src/taxonmech/schema/taxonmech.yaml; src/taxonmech/seed.py; src/taxonmech/extract.py;
    scripts/validate_strict.py; scripts/check_provenance.py; scripts/corpus_review_inventory.py;
    scripts/validate_history.py; docs/SCHEMA.md; docs/CURATION.md; curation/causal_graphs/README.md;
    docs/HARMONIZATION.md; docs/corpus-review-coverage.md; INFRA_TASKS.md
  locator: src/taxonmech/seed.py lines 62–77, 91, 341–501, 533–1090 and 1314–1505.
    scripts/validate_strict.py lines 42–100. scripts/corpus_review_inventory.py lines
    481–578. See the linked seeder correction for precise anchors. Group digest over
    13 paths. For each evidence reference, take its literal paths, expand part-00.tsv
    through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs.
    Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs
    SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation
    with SHA-256, including the last LF and no header.
  summary: Inspection of schema, seeder, strict/UniProt/provenance validators, inventory
    checker, tests, and documentation confirms the 12 previously resolved review findings
    remain covered; Cycle 11 Stage 6 added strict uniprot_id ordering, uniform UniProtKB
    release pinning, CHEBI/GO grounding patterns, non-empty optional descriptions/snippets/notes,
    host-taxon TAXON node exclusivity, and within-graph GENE_OR_PROTEIN organism/strain
    homogeneity before Cycle 12 Stages 2-3 expanded the 15 maintained overlays to
    518 evidence-backed edges and 141 protein nodes.
  accessed_at: '2026-11-15T04:17:00Z'
  support: supports
  snapshot_sha256: d4219f67005d0382e835a3e3d864dcb7c07b54f5168ecc5cbffc11496a908f55
assessments:
- assessment_id: corpus-review-coverage-and-identity
  area: identity
  topic: Full-corpus review coverage (626,048 records), NCBI taxonomy alignment, and
    post-curation SHA-256 inventory state
  outcome: supported
  summary: The census counted 626,048 paths, with 23,883 legacy records and 602,165
    structured records across 14 shards and 611 batches. There were zero gaps and
    zero overlaps. It checked inventory membership and shard metadata. A complete
    comparison of identifiers, labels, ranks, domains, parents and lineages with NCBI
    was not performed. The recorded strict command checked 27 documents against the
    closed LinkML JSON Schema. The review describes inspection of the same exemplars.
    Their TaxIDs were 562, 83333, 511145, 1423, 224308, 287, 208964, 2940590, 3121604,
    1435036, 209650, 206, 33952, 2190, 243232, 2287, 4932, 5207, 235443, 40410, 283643,
    1859096, 294750, 5755, 155900, 408170, 32644. This does not certify agreement
    of every field with NCBI.
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
  evidence_ids:
  - corpus-review-inventories
  - exemplar-target-records
  - cycle12-causal-graph-and-uniprot-overlays
  - raw-source-inventories
  - schema-seeder-validator-code
  metrics:
  - name: total_corpus_records
    value: 626048.0
    unit: records
    definition: Total generated TaxonRecord YAML files in data/taxa/ and data/taxa/PATHS.tsv.
    denominator: 626048
    minimum: 626048.0
    maximum: 626048.0
  - name: legacy_reviewed_records
    value: 23883.0
    unit: records
    definition: TaxonRecord files covered by docs/legacy-review-inventory.tsv.
    denominator: 626048
    minimum: 0.0
    maximum: 626048.0
  - name: structured_reviewed_records
    value: 602165.0
    unit: records
    definition: TaxonRecord files covered by docs/structured-review-inventory/part-00.tsv..part-13.tsv.
    denominator: 626048
    minimum: 0.0
    maximum: 626048.0
  - name: unreviewed_or_overlapping_records
    value: 0.0
    unit: records
    definition: Count of unreviewed or duplicate-inventory TaxonRecord files across
      the 626,048-record corpus.
    denominator: 626048
    minimum: 0.0
    maximum: 0.0
- assessment_id: gtdb-harmonization-and-nomenclature
  area: nomenclature
  topic: GTDB closeMatch synonym/xref promotion, polyphyly suffix mangling, and pooled
    broadMatch genome/note semantics
  outcome: concern
  summary: 'GTDB closeMatch fan-out affected 74,325 of 626,048 records across the
    legacy and structured inventories. Across all causes, 95,766 of 602,165 structured
    records had the needs_curation verdict. The two groups share 73,369 records. These
    counts do not measure all promotions under #63 or #124. The reviewed seeder promoted
    GTDB mappings at lines 1314–1335, altered split suffixes at 1332–1333, stated
    pooling at 1326–1327 and assigned the primary genome count at 1439–1452. The suffix
    finding covered 15,704 rows and the pooling finding covered 8,587 records.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:206
  - NCBITaxon:33952
  evidence_ids:
  - corpus-review-inventories
  - exemplar-target-records
  - raw-source-inventories
  - schema-seeder-validator-code
  metrics:
  - name: structured_needs_curation_records
    value: 95766
    unit: records
    definition: All structured records with the needs_curation verdict regardless
      of cause.
    denominator: 602165
  - name: gtdb_closematch_fan_out_records
    value: 74325
    unit: records
    definition: Distinct records in either inventory with a closeMatch to a GTDB cluster
      shared by multiple NCBI taxa, excluding pairs also linked by LPSN.
    denominator: 626048
  - name: gtdb_fan_out_with_structured_needs_curation_records
    value: 73369
    unit: records
    definition: Fan-out records that also have a structured needs_curation verdict,
      regardless of cause.
    denominator: 74325
  - name: structured_pass_records
    value: 479251.0
    unit: records
    definition: Structured-review records carrying verdict pass.
    denominator: 602165
    minimum: 0.0
    maximum: 602165.0
  - name: structured_pass_with_limitations_records
    value: 27118.0
    unit: records
    definition: Structured-review records carrying verdict pass_with_limitations.
    denominator: 602165
    minimum: 0.0
    maximum: 602165.0
  - name: structured_blocked_records
    value: 30.0
    unit: records
    definition: Structured-review records carrying verdict blocked.
    denominator: 602165
    minimum: 0.0
    maximum: 602165.0
- assessment_id: causal-graphs-uniprot-and-mechanism-completeness
  area: completeness
  topic: Cycle 12 causal_graphs and UniProtKB GENE_OR_PROTEIN coverage (15 records,
    141 protein nodes across 64 unique UniProtKB accessions, 518 edges across 129
    PMIDs), STAGE2_STAGE3_EXEMPLAR_OVERLAYS test fixture host-TAXON expresses edge
    and curation_history alignment, and remaining corpus-wide prerequisites
  outcome: concern
  summary: 'The separate overlay suite reported 20 passing tests. Its committed-overlay
    test loaded 15 overlays for TaxIDs 1423, 1859096, 208964, 2190, 224308, 235443,
    243232, 283643, 287, 294750, 40410, 511145, 5207, 562, 83333. The loader checks
    graph structure, event chronology and protein data, using the local UniProt table
    when present. The other 12 schema examples have no semantic result from this test.
    The review counted 518 edges, 129 distinct PMIDs, 141 gene or protein nodes and
    64 accessions. Bulk mechanism and protein coverage remained open under #78.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:2287
  - NCBITaxon:4932
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  - NCBITaxon:5755
  - NCBITaxon:155900
  - NCBITaxon:408170
  - NCBITaxon:32644
  evidence_ids:
  - exemplar-target-records
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  metrics:
  - name: causal_graph_enriched_records
    value: 15.0
    unit: records
    definition: TaxonRecord files populated with maintained curation/causal_graphs/*.yaml
      overlays through Cycle 12 Stage 3.
    denominator: 626048
    minimum: 0.0
    maximum: 626048.0
  - name: verified_uniprot_gene_or_protein_nodes
    value: 141.0
    unit: nodes
    definition: GENE_OR_PROTEIN CausalNode instances grounded to live-verified and
      offline-validated UniProtKB accessions across the 15 causal-graph records.
    denominator: 141
    minimum: 0.0
    maximum: 141.0
  - name: verified_causal_edges
    value: 518.0
    unit: edges
    definition: Evidence-backed CausalEdge instances with primary PMID citations across
      the 15 causal-graph records.
    denominator: 518
    minimum: 0.0
    maximum: 518.0
findings:
- finding_id: causal-node-type-enum-and-mech-family-nav-drift
  issue_key: cycle3-stage4-causal-node-type-enum-and-mech-family-nav-drift
  category: schema
  severity: minor
  status: resolved
  certainty: confirmed
  title: CausalNodeTypeEnum parity with TraitMech (RNA, GENETIC_ELEMENT, ORGANELLE)
    and NaturalProductMech family navigation remain resolved
  description: 'Verified in Cycle 11 Stage 4 that src/taxonmech/schema/taxonmech.yaml
    retains the 18-value CausalNodeTypeEnum superset (including RNA, GENETIC_ELEMENT,
    and ORGANELLE) and that README.md, AGENTS.md (and CLAUDE.md symlink), src/taxonmech/templates/{base,index}.html,
    and rendered pages include NaturalProductMech (#76, resolved in Cycle 1 Stage
    5 PR #151).'
  disposition_reason: 'Resolved in Cycle 1 Stage 5 (PR #151) under #76 and verified
    intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261021T163800Z-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261022T012228Z-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: causal-node-type-enum-and-mech-family-nav-drift
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:4932
  - NCBITaxon:5207
  field_paths:
  - causal_graphs[].nodes[].node_type
  evidence_ids:
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/schema/taxonmech.yaml
    role: LinkML schema definition for CausalNodeTypeEnum
  - repository: CultureBotAI/TaxonMech
    path: README.md
    role: Repository overview and Mech suite table
  - repository: CultureBotAI/TaxonMech
    path: AGENTS.md
    role: Agent architecture and Mech suite documentation
  rule_id: src/taxonmech/schema/taxonmech.yaml:CausalNodeTypeEnum
  normalization_reason: Retain verified resolution from Cycle 1 Stage 5 (#76).
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/76
- finding_id: validate-history-bare-linkml-validate-path
  issue_key: cycle3-stage4-validate-history-bare-linkml-validate-path
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: scripts/validate_history.py resolves linkml-validate beside sys.executable
    for the committed history corpus
  description: 'Verified in Cycle 11 Stage 4 that scripts/validate_history.py resolves
    linkml-validate beside sys.executable and validates all 50 committed history records
    in history/ against src/taxonmech/schema/history.yaml (#83, resolved in Cycle
    1 Stage 5 PR #151).'
  disposition_reason: 'Resolved in Cycle 1 Stage 5 (PR #151) under #83 and verified
    intact across all 50 committed history records in Cycle 11 Stages 4-5 and all
    53 history records in Cycle 12 Stage 4.'
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261021T163800Z-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261022T012228Z-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: validate-history-bare-linkml-validate-path
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: validate-history-bare-linkml-validate-path
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:2940590
  field_paths:
  - curation_history
  evidence_ids:
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: scripts/validate_history.py
    role: History YAML LinkML validator script
  rule_id: docs/record-review-profile.md:history
  normalization_reason: Retain verified resolution from Cycle 1 Stage 5 (#83).
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/83
- finding_id: gtdb-closematch-exact-promotion
  issue_key: cycle3-stage4-gtdb-closematch-exact-promotion
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: The seeder promotes GTDB closeMatch mappings without establishing identity
  description: 'GTDB closeMatch fan-out affected 74,325 of 626,048 records across
    the legacy and structured inventories. Across all causes, 95,766 of 602,165 structured
    records had the needs_curation verdict. The two groups share 73,369 records. These
    counts do not measure all promotions under #63 or #124. In build_document the
    identity branch can give a taxon an exact synonym and a top-level cross-reference
    on a closeMatch alone. The examples include NCBITaxon:2940590, NCBITaxon:206 and
    legacy-reviewed NCBITaxon:33952. See https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1314-L1335.'
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261021T163800Z-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261022T012228Z-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: gtdb-closematch-exact-promotion
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: gtdb-closematch-exact-promotion
  target_ids:
  - NCBITaxon:2940590
  - NCBITaxon:206
  - NCBITaxon:33952
  field_paths:
  - synonyms
  - xrefs
  - taxonomy_mappings
  - source_attestations
  evidence_ids:
  - corpus-review-inventories
  - exemplar-target-records
  - raw-source-inventories
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder and GTDB mapping promoter
  - repository: CultureBotAI/TaxonMech
    path: data/raw/gtdb_mappings.tsv
    role: Pinned GTDB species-cluster mapping inventory
  rule_id: src/taxonmech/schema/taxonmech.yaml:xrefs; docs/record-review-profile.md
  normalization_reason: 'Gate EXACT_SYNONYM and top-level xref promotion on 1:1 taxon-identity
    or nomenclatural equivalence (#124, #63).'
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/124
  - https://github.com/CultureBotAI/TaxonMech/issues/63
- finding_id: gtdb-polyphyly-suffix-synonym-mangling
  issue_key: cycle3-stage4-gtdb-polyphyly-suffix-synonym-mangling
  category: nomenclature
  severity: major
  status: open
  certainty: confirmed
  title: GTDB polyphyly suffixes are mangled by underscore-to-space replacement into
    fake trinomials published as EXACT_SYNONYM
  description: In src/taxonmech/seed.py lines 1332–1333, GTDB species labels are converted
    via m['gtdb_label'].split('__', 1)[-1].replace('_', ' '), turning GTDB polyphyly
    partition suffixes (e.g., s__Campylobacter_F_sputorum on NCBITaxon:206 data/taxa/bacteria/campylobacter_sputorum.yaml
    -> 'Campylobacter F sputorum', and s__Acetobacterium_woodii_A on NCBITaxon:33952
    data/taxa/bacteria/acetobacterium_woodii.yaml -> 'Acetobacterium woodii A') into
    fake trinomials published as EXACT_SYNONYM across 15,704 rows in data/raw/gtdb_mappings.tsv
    (tracked in https://github.com/CultureBotAI/TaxonMech/issues/65).
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261021T163800Z-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261022T012228Z-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: gtdb-polyphyly-suffix-synonym-mangling
  target_ids:
  - NCBITaxon:206
  - NCBITaxon:33952
  field_paths:
  - synonyms
  evidence_ids:
  - exemplar-target-records
  - raw-source-inventories
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: GTDB synonym formatter in build_document
  rule_id: docs/HARMONIZATION.md; src/taxonmech/schema/taxonmech.yaml:TaxonSynonym
  normalization_reason: Preserve GTDB polyphyly suffix syntax or classify GTDB cluster
    names appropriately (#65).
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/65
- finding_id: gtdb-pooled-broadmatch-attestation-and-note
  issue_key: cycle3-stage4-gtdb-pooled-broadmatch-attestation-and-note
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Pooled GTDB broadMatch mappings emit the largest pooled cluster's genome
    total and an inverted mapping-direction note
  description: 'On 6,335 pooled-only GTDB records (e.g., NCBITaxon:3121604 data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml,
    which has 5 pooled skos:broadMatch GTDB mappings led by GTDB:s__JAUMXJ01_sp041781135
    with genome_count: 97), src/taxonmech/seed.py (lines 1439–1452) emits the largest
    pooled GTDB species cluster''s genome count as the taxon''s GTDB GENOME attestation
    (#118), and across 8,587 pooled GTDB records (209,540 rows, including NCBITaxon:562
    data/taxa/bacteria/escherichia_coli.yaml and NCBITaxon:3121604 data/taxa/bacteria/acidaminobacteraceae_bacterium.yaml)
    seed.py lines 1326–1327 emit a note stating the reverse of kg-microbe''s skos:broadMatch
    direction (#119).'
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261021T163800Z-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261022T012228Z-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: gtdb-pooled-broadmatch-attestation-and-note
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:3121604
  field_paths:
  - taxonomy_mappings
  - source_attestations
  evidence_ids:
  - exemplar-target-records
  - raw-source-inventories
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: GTDB taxonomy_mappings and source_attestations builder
  rule_id: docs/HARMONIZATION.md
  normalization_reason: 'Align pooled GTDB broadMatch notes and genome-count attestations
    with exact mapping semantics (#118, #119).'
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/118
  - https://github.com/CultureBotAI/TaxonMech/issues/119
- finding_id: curation-history-stale-scope-strain-count
  issue_key: cycle3-stage4-curation-history-stale-scope-strain-count
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: SEEDED_FROM_SOURCES curation_history embeds stale static strain counts from
    curation/seed_scope.tsv reason strings
  description: In src/taxonmech/seed.py lines 1494–1505, the SEEDED_FROM_SOURCES curation_history
    note copies the static reason string from curation/seed_scope.tsv (e.g., '1861
    BacDive strains' on NCBITaxon:562 data/taxa/bacteria/escherichia_coli.yaml) even
    when subtree strain aggregation yields a higher seeded strain_count (1975 on NCBITaxon:562;
    tracked in https://github.com/CultureBotAI/TaxonMech/issues/69).
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261021T163800Z-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261022T012228Z-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: curation-history-stale-scope-strain-count
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: curation-history-stale-scope-strain-count
  target_ids:
  - NCBITaxon:562
  field_paths:
  - curation_history
  - strain_count
  evidence_ids:
  - exemplar-target-records
  - raw-source-inventories
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: curation_history SEEDED_FROM_SOURCES note builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Seed scope reason table
  rule_id: docs/CURATION.md
  normalization_reason: Keep curation_history strain count descriptions consistent
    with seeded strain_count (#69).
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/69
- finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  issue_key: cycle3-stage4-upstream-edge-multiplicity-and-subtree-count-scope
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Upstream kg-microbe edge tables for GOLD/MEDIADIVE/MADIN/BACTOTRAITS are
    not committed locally and direct-only attestation notes require corpus-wide re-seeding
  description: Across docs/structured-review-inventory/part-00.tsv..part-13.tsv, 27,118
    pass_with_limitations and 30 blocked records still reflect uncommitted upstream
    kg-microbe raw edge tables for GOLD/MEDIADIVE/MADIN/BACTOTRAITS and direct-only
    count aggregation for non-BacDive sources at src/taxonmech/seed.py lines 1473–1492
    (#8; INFRA_TASKS.md taxonmech-infra-0004). Cycle 11 Stage 6 hardened causal-graph
    validation locally without resolving this upstream extraction and full-corpus
    regeneration task.
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261021T163800Z-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261022T012228Z-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: upstream-edge-multiplicity-and-subtree-count-scope
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:1423
  - NCBITaxon:287
  - NCBITaxon:1435036
  - NCBITaxon:209650
  field_paths:
  - source_attestations
  evidence_ids:
  - corpus-review-inventories
  - exemplar-target-records
  - raw-source-inventories
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/extract.py
    role: Upstream kg-microbe raw inventory extractor
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Source attestation builder
  rule_id: docs/record-review-profile.md:historical-counts
  normalization_reason: Complete upstream edge-table provenance and direct vs subtree
    attestation count alignment (#8; taxonmech-infra-0004).
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/8
  disposition_reason: 'Deferred under #8 via INFRA_TASKS.md taxonmech-infra-0004 pending
    reproducible upstream kg-microbe edge-multiplicity provenance and a dedicated
    626,048-record YAML plus pages regeneration pass.'
- finding_id: mechanism-and-protein-representation-prerequisites
  issue_key: cycle3-stage4-mechanism-and-protein-representation-prerequisites
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Corpus-wide causal_graphs and UniProtKB protein scaling beyond the 15 curated
    model records (518 edges across 129 PMIDs, 141 GENE_OR_PROTEIN nodes across 64
    UniProtKB accessions) remains gated on upstream kg-microbe trait-edge extraction
    and a corpus-wide UniProtKB snapshot
  description: 'Following Cycle 11 Stage 6 (#259, PR #260), Cycle 12 Stage 2 (#263),
    and Cycle 12 Stage 3 (#264), all 15 maintained curation/causal_graphs/*.yaml overlays
    pass stricter local validation and carry 518 evidence-backed causal edges across
    129 unique PMIDs and 141 GENE_OR_PROTEIN nodes grounded to 64 unique live-verified
    UniProtKB accessions (62 SWISS_PROT and 2 TREMBL) in curation/uniprot_proteins.tsv.
    The remaining 626,033 of 626,048 records remain without causal_graphs pending
    bulk kg-microbe trait-edge extraction (taxonmech-infra-0002) and a corpus-wide
    release-pinned data/raw/ UniProtKB reference proteome table (taxonmech-infra-0003;
    INFRA_TASKS.md; #78).'
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261021T163800Z-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261022T012228Z-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: mechanism-and-protein-representation-prerequisites
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: mechanism-and-protein-representation-prerequisites
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - causal_graphs[].nodes[].grounding
  evidence_ids:
  - exemplar-target-records
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/extract.py
    role: Upstream kg-microbe trait-edge extractor
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Seeder record builder and causal_graphs overlay merger
  - repository: CultureBotAI/TaxonMech
    path: conf/sources.yaml
    role: Pinned upstream data source registry
  - repository: CultureBotAI/TaxonMech
    path: data/raw/MANIFEST.yaml
    role: Raw source file manifest
  rule_id: INFRA_TASKS.md:taxonmech-infra-0001..0003
  normalization_reason: Complete bulk trait-edge extraction and pinned UniProtKB snapshot/validator
    in Stage 6 (#78).
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  disposition_reason: 'Deferred under #78 via INFRA_TASKS.md taxonmech-infra-0002
    and taxonmech-infra-0003 pending corpus-wide raw trait extraction, bulk overlay
    expansion, and a pinned UniProtKB / Reference Proteomes source snapshot.'
- finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  issue_key: cycle3-stage4-structured-inventory-verify-target-sha256-post-curation-drift
  category: provenance
  severity: major
  status: resolved
  certainty: confirmed
  title: scripts/corpus_review_inventory.py --check --verify-target-sha256 reconciles
    post-curation target SHA-256 digests against newer scientific review bundles without
    mutating historical shard rows
  description: 'Verified in Cycle 11 Stage 4 that scripts/corpus_review_inventory.py
    (load_latest_target_reviews()) reconciles structured shard target_sha256 digests
    against later single-record and batch structured review bundles in reviews/structured/
    (including 20261110T112500Z-cycle11-stage2-causal-graphs-curation and 20261110T144500Z-cycle11-stage3-uniprot-protein-curation
    across all 15 causal-graph-enriched TaxonRecord files) and handles in-repository
    symlinked inputs such as CLAUDE.md -> AGENTS.md (#158, #185; resolved in PRs #159,
    #186).'
  target_ids:
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:1859096
  field_paths:
  - causal_graphs
  - curation_history
  evidence_ids:
  - corpus-review-inventories
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: scripts/corpus_review_inventory.py
    role: Corpus review inventory and target SHA-256 verifier
  - repository: CultureBotAI/TaxonMech
    path: docs/structured-review-inventory/part-02.tsv
    role: Structured review shard part-02
  - repository: CultureBotAI/TaxonMech
    path: docs/structured-review-inventory/part-05.tsv
    role: Structured review shard part-05
  - repository: CultureBotAI/TaxonMech
    path: docs/structured-review-inventory/part-08.tsv
    role: Structured review shard part-08
  - repository: CultureBotAI/TaxonMech
    path: docs/structured-review-inventory/part-12.tsv
    role: Structured review shard part-12
  - repository: CultureBotAI/TaxonMech
    path: docs/structured-review-inventory/part-13.tsv
    role: Structured review shard part-13
  rule_id: scripts/corpus_review_inventory.py:verify_shard_bundles
  normalization_reason: Retain verified resolution from Cycle 2 Stage 5 (#158).
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261023T110500Z-cycle2-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: structured-inventory-verify-target-sha256-post-curation-drift
  disposition_reason: 'Resolved in Cycle 2 Stage 5 (PR #159) and Cycle 4 Stage 1 (PR
    #186) under #158/#185 and verified intact in Cycle 11 Stages 4-5 and Cycle 12
    Stage 4.'
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/158
  - https://github.com/CultureBotAI/TaxonMech/issues/78
- finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  issue_key: cycle3-stage4-corpus-review-coverage-doc-stale-bundle-inventory-counts
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: docs/corpus-review-coverage.md documents multi-stage workflow review bundles
    in reviews/structured/ and the post-curation target_sha256 reconciliation contract
    (#158)
  description: 'Verified in Cycle 11 Stage 4 at 5decb2cf578c14ad5322029e4af6a7c8964cb91e
    that docs/corpus-review-coverage.md (Sections ''Shard Architecture And Canonical
    Bundles'' and ''Verification'') documents multi-stage workflow scientific review
    bundles in reviews/structured/ and the load_latest_target_reviews() post-curation
    target_sha256 reconciliation contract, and that test_corpus_review_coverage_doc_describes_reconciliation_contract()
    in tests/test_corpus_review_inventory.py passes (resolved in Cycle 3 Stage 5 PR
    #165 under https://github.com/CultureBotAI/TaxonMech/issues/158).'
  target_ids:
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:1859096
  field_paths:
  - causal_graphs
  - curation_history
  evidence_ids:
  - corpus-review-inventories
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: docs/corpus-review-coverage.md
    role: Full-corpus review coverage architecture and verification documentation
  - repository: CultureBotAI/TaxonMech
    path: scripts/corpus_review_inventory.py
    role: Corpus review inventory and post-curation target SHA-256 verifier
  - repository: CultureBotAI/TaxonMech
    path: tests/test_corpus_review_inventory.py
    role: Corpus review inventory regression test suite
  rule_id: docs/corpus-review-coverage.md:Shard Architecture And Canonical Bundles
  normalization_reason: Synchronize docs/corpus-review-coverage.md and tests/test_corpus_review_inventory.py
    with the post-curation target_sha256 reconciliation contract and multi-stage structured
    review bundles (#158).
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261024T055500Z-cycle3-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: corpus-review-coverage-doc-stale-bundle-inventory-counts
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/158
  disposition_reason: 'Resolved in Cycle 3 Stage 5 (PR #165) under #158 and verified
    intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
- finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  issue_key: cycle4-stage4-schema-guide-missing-causal-node-uniprot-protein-slots
  category: schema
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'docs/SCHEMA.md Mechanism section documents all 9 CausalNode GENE_OR_PROTEIN
    UniProtKB protein-grounding slots, UniProtEntryStatusEnum, and maintained curation
    overlay inputs (#187, #78)'
  description: 'Verified in Cycle 11 Stage 4 at 5decb2cf578c14ad5322029e4af6a7c8964cb91e
    that docs/SCHEMA.md (lines 20 and 88) documents all 9 GENE_OR_PROTEIN UniProtKB
    protein-grounding slots (organism_taxon_id, strain_id, proteome_id, gene_symbol,
    locus_tag, sequence_length, sequence_crc64, sequence_version, entry_status), UniProtEntryStatusEnum
    (SWISS_PROT, TREMBL), and maintained curation/causal_graphs/*.yaml and curation/uniprot_proteins.tsv
    inputs, enforced by test_schema_guide_documents_causal_node_protein_slots() in
    tests/test_schema.py (resolved in Cycle 4 Stage 5 PR #188 under https://github.com/CultureBotAI/TaxonMech/issues/187
    and https://github.com/CultureBotAI/TaxonMech/issues/78).'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - causal_graphs[].nodes[].organism_taxon_id
  - causal_graphs[].nodes[].strain_id
  - causal_graphs[].nodes[].proteome_id
  - causal_graphs[].nodes[].gene_symbol
  - causal_graphs[].nodes[].locus_tag
  - causal_graphs[].nodes[].sequence_length
  - causal_graphs[].nodes[].sequence_crc64
  - causal_graphs[].nodes[].sequence_version
  - causal_graphs[].nodes[].entry_status
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: docs/SCHEMA.md
    role: Repository LinkML schema field guide
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/schema/taxonmech.yaml
    role: LinkML schema definition for CausalNode and UniProtEntryStatusEnum
  rule_id: src/taxonmech/schema/taxonmech.yaml:CausalNode
  normalization_reason: Document CausalNode GENE_OR_PROTEIN UniProtKB protein-grounding
    slots, UniProtEntryStatusEnum, and maintained curation overlay inputs in docs/SCHEMA.md
    (#78).
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/187
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261031T113500Z-cycle4-stage5-remediation-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: schema-guide-missing-causal-node-uniprot-protein-slots
  disposition_reason: 'Resolved in Cycle 4 Stage 5 (PR #188) under #187/#78 and verified
    intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
- finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  issue_key: cycle5-stage4-curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: docs/CURATION.md and curation/causal_graphs/README.md document the live curation/causal_graphs/*.yaml
    overlay contract and 14-column curation/uniprot_proteins.tsv schema table
  description: 'Resolved in Cycle 5 Stage 5 (PR #198, main merge e0cc7c86ac2107242ab499db610737f5fcad1c9b)
    under #197/#78 and verified in Cycle 11 Stage 4: docs/CURATION.md (lines 60-101)
    documents the live curation/causal_graphs/<NCBITaxon_ID>.yaml and curation/uniprot_proteins.tsv
    overlay pipeline and validation gates while distinguishing unimplemented definition/evidence/mapping_status
    overlays, and curation/causal_graphs/README.md (lines 85-150) documents all 14
    columns of UNIPROT_PROTEIN_FIELDS and species-vs-strain strain_id binding rules,
    enforced by test_curation_guide_and_overlay_readme_document_causal_graphs_and_uniprot_fields()
    in tests/test_causal_graph_overlays.py.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - causal_graphs[].nodes[].strain_id
  - curation_history
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: docs/CURATION.md
    role: Repository curation rules and overlay guidance
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/README.md
    role: Curated causal-graph overlay and UniProtKB validation guide
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Causal-graph overlay and UniProtKB reference loader
  rule_id: docs/CURATION.md:Seeded fields are read-only; src/taxonmech/seed.py:UNIPROT_PROTEIN_FIELDS
  normalization_reason: Synchronize docs/CURATION.md and curation/causal_graphs/README.md
    with the implemented curation/causal_graphs/*.yaml and curation/uniprot_proteins.tsv
    overlay and validator contract (#78).
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/197
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261104T083000Z-cycle5-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-stale-causal-graph-overlay-contract
  disposition_reason: 'Resolved in Cycle 5 Stage 5 (PR #198) under #197/#78 and verified
    intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
- finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  issue_key: cycle6-stage4-schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  category: schema
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'docs/SCHEMA.md and curation/causal_graphs/README.md document Cycle 5 Stage
    6 provenance/connected-graph invariants and the 4-part EC_NUMBER_PATTERN regex
    (#206, #199, #78)'
  description: 'Resolved in Cycle 6 Stage 5 (PR #207) under #206 (#199, #78) and verified
    in Cycle 11 Stage 4: docs/SCHEMA.md (line 88) documents scripts/check_provenance.py
    (causal_graph_provenance_problems()), the connected-graph invariant, identifier
    regex gates (EDGE_ID_PATTERN, NCBITAXON_ID_PATTERN, PROTEOME_ID_PATTERN, UNIPROT_ID_PATTERN),
    species-or-below scope, and curation/seed_scope.tsv membership, and curation/causal_graphs/README.md
    (line 210) specifies the exact 4-part Enzyme Commission regex (^EC:[1-7]\.(?:[0-9]+|-)\.(?:[0-9]+|-)\.(?:n?[0-9]+|-)$),
    enforced by test_schema_guide_and_overlay_readme_document_cycle5_provenance_and_ec_pattern_invariants()
    in tests/test_causal_graph_overlays.py.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - causal_graphs[].nodes[].ec_numbers
  - causal_graphs[].nodes[].organism_taxon_id
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: docs/SCHEMA.md
    role: Repository LinkML schema field guide
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/README.md
    role: Curated causal-graph overlay and UniProtKB validation guide
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Causal-graph overlay and UniProtKB reference loader and validator
  - repository: CultureBotAI/TaxonMech
    path: scripts/check_provenance.py
    role: Provenance and causal-graph overlay scope checker
  rule_id: src/taxonmech/seed.py:EC_NUMBER_PATTERN,validate_causal_graph_structure;
    scripts/check_provenance.py:causal_graph_provenance_problems
  normalization_reason: 'Synchronize docs/SCHEMA.md line 88 and curation/causal_graphs/README.md
    line 155 with the Cycle 5 Stage 6 (#199, PR #200) connected-graph, identifier-pattern,
    4-part EC_NUMBER_PATTERN (seed.py line 91), and scripts/check_provenance.py invariants
    (#199, #78).'
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/206
  - https://github.com/CultureBotAI/TaxonMech/issues/199
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261105T082500Z-cycle6-stage5-remediation-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: schema-guide-and-overlay-readme-missing-cycle5-provenance-and-ec-pattern-invariants
  disposition_reason: 'Resolved in Cycle 6 Stage 5 (PR #207) under #206 (#199, #78)
    and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
- finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  issue_key: cycle7-stage4-curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'curation/causal_graphs/README.md and docs/CURATION.md document required
    non-empty curation_history on every overlay and scripts/check_provenance.py provenance
    gates (#214, #208, #78)'
  description: 'Resolved in Cycle 7 Stage 5 (PR #215) under #214 (#208, #78) and verified
    in Cycle 11 Stage 4: curation/causal_graphs/README.md (lines 4 and 12-83) documents
    required non-empty curation_history on every causal-graph overlay and includes
    curation_history in the ''## Overlay File Contract'' YAML example, and docs/CURATION.md
    (lines 74-98) documents scripts/check_provenance.py (causal_graph_provenance_problems())
    and its provenance gates, enforced by test_curation_guide_and_overlay_readme_document_required_curation_history_and_provenance()
    in tests/test_causal_graph_overlays.py.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - curation_history
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/README.md
    role: Curated causal-graph overlay and UniProtKB validation guide
  - repository: CultureBotAI/TaxonMech
    path: docs/CURATION.md
    role: Repository curation rules and overlay guidance
  - repository: CultureBotAI/TaxonMech
    path: scripts/check_provenance.py
    role: Provenance and causal-graph overlay scope/history checker
  rule_id: scripts/check_provenance.py:causal_graph_provenance_problems; docs/CURATION.md:Seeded
    fields are read-only
  normalization_reason: 'Synchronize curation/causal_graphs/README.md lines 4 and
    12-52 and docs/CURATION.md lines 74-78 with the Cycle 6 Stage 6 (#208, PR #209)
    required curation_history and scripts/check_provenance.py (causal_graph_provenance_problems())
    invariants (#208, #78).'
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/214
  - https://github.com/CultureBotAI/TaxonMech/issues/208
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261106T030000Z-cycle7-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: curation-guide-and-overlay-readme-missing-cycle6-curation-history-and-provenance-contract
  disposition_reason: 'Resolved in Cycle 7 Stage 5 (PR #215) under #214 (#208, #78)
    and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
- finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  issue_key: cycle8-stage4-overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'curation/causal_graphs/README.md cites current src/taxonmech/seed.py line
    ranges (339-484 and 803-808, 903-920) and documents the reciprocal full 4-part
    EC: xref completeness rule in the UNIPROT_PROTEIN_FIELDS table (#222, #216, #78)'
  description: 'Resolved under #222. The pinned guide at lines 89–91 and 112–115 identifies
    the protein loader at 341–501 and strain checks at 861–866 and 961–978. The ec_numbers
    row describes the reciprocal EC rule. See the range test in tests/test_causal_graph_overlays.py
    starting at line 2433.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - causal_graphs[].nodes[].xrefs
  - causal_graphs[].nodes[].strain_id
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/README.md
    role: Curated causal-graph overlay and UniProtKB validation guide
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Causal-graph overlay and UniProtKB reference loader and validator
  - repository: CultureBotAI/TaxonMech
    path: scripts/check_provenance.py
    role: Provenance and causal-graph overlay EC xref completeness checker
  rule_id: src/taxonmech/seed.py:load_uniprot_proteins,validate_causal_graph_proteins;
    scripts/check_provenance.py:causal_graph_provenance_problems
  normalization_reason: The guide points to the loader, strain checks and reciprocal
    full EC-number requirement. Check the links against the pinned source.
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/222
  - https://github.com/CultureBotAI/TaxonMech/issues/216
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261107T163000Z-cycle8-stage5-remediation-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: overlay-readme-stale-seed-line-numbers-and-ec-numbers-table-contract
  disposition_reason: 'Resolved in Cycle 8 Stage 5 (PR #223) under #222 (#216, #78)
    and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
- finding_id: overlay-readme-example-missing-required-taxon-expresses-protein-edge
  issue_key: cycle9-stage4-overlay-readme-example-missing-required-taxon-expresses-protein-edge
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'curation/causal_graphs/README.md ''## Overlay File Contract'' YAML example
    (lines 14-83) includes the required host-TAXON RO:0002292 (expresses) edge to
    GENE_OR_PROTEIN node lacZ enforced by scripts/check_provenance.py (#234, #224,
    #78)'
  description: 'Resolved in Cycle 9 Stage 5 (PR #235, commit f99b34604c) under #234
    (#224, #78) and verified in Cycle 11 Stage 4: curation/causal_graphs/README.md
    lines 57-66 include the required taxon-expresses-lacz (taxon -> lacZ, RO:0002292
    expresses) edge in the ''## Overlay File Contract'' YAML example so the example
    passes causal_graph_provenance_problems() in scripts/check_provenance.py, enforced
    by test_overlay_readme_example_passes_structure_events_proteins_and_provenance_gates()
    in tests/test_causal_graph_overlays.py.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - causal_graphs[].edges[]
  - causal_graphs[].edges[].predicate_id
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/README.md
    role: Curated causal-graph overlay and UniProtKB validation guide
  - repository: CultureBotAI/TaxonMech
    path: scripts/check_provenance.py
    role: Provenance and causal-graph GENE_OR_PROTEIN edge topology checker
  - repository: CultureBotAI/TaxonMech
    path: tests/test_causal_graph_overlays.py
    role: Causal-graph overlay regression test suite
  rule_id: scripts/check_provenance.py:causal_graph_provenance_problems; curation/causal_graphs/README.md:Overlay
    File Contract
  normalization_reason: 'Add the required host-TAXON RO:0002292 (expresses) edge to
    GENE_OR_PROTEIN node lacZ in the curation/causal_graphs/README.md ''## Overlay
    File Contract'' YAML example (lines 14-72) and verify in tests/test_causal_graph_overlays.py
    (#224, #78).'
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/234
  - https://github.com/CultureBotAI/TaxonMech/issues/224
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
    finding_id: overlay-readme-example-missing-required-taxon-expresses-protein-edge
  - repository: CultureBotAI/TaxonMech
    review_id: 20261108T134500Z-cycle9-stage5-remediation-review
    finding_id: overlay-readme-example-missing-required-taxon-expresses-protein-edge
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: overlay-readme-example-missing-required-taxon-expresses-protein-edge
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: overlay-readme-example-missing-required-taxon-expresses-protein-edge
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: overlay-readme-example-missing-required-taxon-expresses-protein-edge
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: overlay-readme-example-missing-required-taxon-expresses-protein-edge
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: overlay-readme-example-missing-required-taxon-expresses-protein-edge
  disposition_reason: 'Resolved in Cycle 9 Stage 5 (PR #235) under #234 (#224, #78)
    and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
- finding_id: overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding
  issue_key: cycle10-stage4-overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'curation/causal_graphs/README.md ''## Overlay File Contract'' example for
    NCBITaxon:562 (lines 27-41) and STAGE2_STAGE3_EXEMPLAR_OVERLAYS for NCBITaxon:562,
    NCBITaxon:1423, NCBITaxon:287, and NCBITaxon:2190 in tests/test_causal_graph_overlays.py
    bind species-level BacDive strain_id (#246, #236, #78)'
  description: 'Resolved in Cycle 10 Stage 5 (PR #247, main merge 6a86624b7ba126a5982b758431b9804cf0ffb395)
    under #246 (#236, #78) and verified in Cycle 11 Stage 4: curation/causal_graphs/README.md
    (lines 27-41, strain_id at line 34, and lines 195, 239) includes strain_id: kgmicrobe.strain:bacdive_155687
    on node_id: lacZ in the ''## Overlay File Contract'' YAML example, and STAGE2_STAGE3_EXEMPLAR_OVERLAYS
    in tests/test_causal_graph_overlays.py populates strain_id on all 4 prokaryotic
    species exemplars (NCBITaxon:562, NCBITaxon:1423, NCBITaxon:287, NCBITaxon:2190),
    enforced by test_five_exemplar_causal_graph_overlays_roundtrip_and_render() and
    test_overlay_readme_example_passes_structure_events_proteins_and_provenance_gates()
    in tests/test_causal_graph_overlays.py.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - causal_graphs[].nodes[].strain_id
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: curation/causal_graphs/README.md
    role: Curated causal-graph overlay and UniProtKB validation guide
  - repository: CultureBotAI/TaxonMech
    path: tests/test_causal_graph_overlays.py
    role: Causal-graph overlay regression test suite
  rule_id: curation/causal_graphs/README.md:Overlay File Contract,Species vs. Strain
    strain_id Binding Rule; src/taxonmech/seed.py:validate_causal_graph_proteins
  normalization_reason: 'Add strain_id: kgmicrobe.strain:bacdive_155687 to node_id:
    lacZ in the curation/causal_graphs/README.md ''## Overlay File Contract'' YAML
    example for NCBITaxon:562 (lines 27-40) and add the species-level BacDive strain_id
    bindings to NCBITaxon:562, NCBITaxon:287, and NCBITaxon:2190 in STAGE2_STAGE3_EXEMPLAR_OVERLAYS
    (and corresponding _make_minimal_inventory / provenance fixture tables) in tests/test_causal_graph_overlays.py
    (#236, #78).'
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/246
  - https://github.com/CultureBotAI/TaxonMech/issues/236
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
    finding_id: overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding
  - repository: CultureBotAI/TaxonMech
    review_id: 20261109T173000Z-cycle10-stage5-remediation-review
    finding_id: overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: overlay-readme-example-and-test-fixtures-missing-species-strain-id-binding
  disposition_reason: 'Resolved in Cycle 10 Stage 5 (PR #247) under #246 (#236, #78)
    and verified intact in Cycle 11 Stages 4-5 and Cycle 12 Stage 4.'
- finding_id: exemplar-overlay-test-fixtures-missing-host-taxon-expresses-edge-and-curation-history
  issue_key: cycle11-stage4-exemplar-overlay-test-fixtures-missing-host-taxon-expresses-edge-and-curation-history
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'STAGE2_STAGE3_EXEMPLAR_OVERLAYS in tests/test_causal_graph_overlays.py (lines
    61-502) includes host TAXON nodes, incoming RO:0002292 (expresses) edges, and
    non-empty curation_history (with llm_assisted: True) passing causal_graph_provenance_problems()
    (#256, #249, #78)'
  description: 'Resolved in Cycle 11 Stage 5 under #256 (#249, #78): updated STAGE2_STAGE3_EXEMPLAR_OVERLAYS
    in tests/test_causal_graph_overlays.py (lines 61-502) so all 5 exemplar overlays
    (NCBITaxon:562 lines 62-153, NCBITaxon:1423 lines 154-240, NCBITaxon:287 lines
    241-328, NCBITaxon:2190 lines 329-416, and NCBITaxon:1859096 lines 417-501) declare
    a host TAXON node (node_id: taxon, grounding == tid, label matching ncbitaxon_taxa.tsv),
    an incoming RO:0002292 (expresses) edge (taxon-expresses-lacz, taxon-expresses-spo0a,
    taxon-expresses-phzm, taxon-expresses-mcra, taxon-expresses-cnbg1207) to each
    fixture''s GENE_OR_PROTEIN node, and a non-empty curation_history list with llm_assisted:
    True (and removed the spurious gene_symbol on NCBITaxon:1859096 CNBG_1207 to match
    curation/uniprot_proteins.tsv row UniProtKB:A0A095C6P1), and updated test_five_exemplar_causal_graph_overlays_roundtrip_and_render()
    (lines 571-819) to verify validate_causal_graph_structure(), validate_causal_graph_events(),
    validate_causal_graph_proteins(), and causal_graph_provenance_problems() == []
    across all 5 exemplar overlays.'
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  field_paths:
  - causal_graphs
  - causal_graphs[].nodes[]
  - causal_graphs[].edges[]
  - curation_history
  evidence_ids:
  - cycle12-causal-graph-and-uniprot-overlays
  - schema-seeder-validator-code
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: tests/test_causal_graph_overlays.py
    role: Causal-graph overlay exemplar fixtures and regression test suite
  - repository: CultureBotAI/TaxonMech
    path: scripts/check_provenance.py
    role: Provenance and causal-graph overlay topology/history checker
  rule_id: scripts/check_provenance.py:causal_graph_provenance_problems; curation/causal_graphs/README.md:Overlay
    File Contract
  normalization_reason: 'Add the required host TAXON node (node_id: taxon, grounding
    == tid), incoming host-TAXON RO:0002292 (expresses) edge to each GENE_OR_PROTEIN
    node, and non-empty schema-valid curation_history (with boolean llm_assisted)
    to all 5 overlays in STAGE2_STAGE3_EXEMPLAR_OVERLAYS in tests/test_causal_graph_overlays.py
    and verify that STAGE2_STAGE3_EXEMPLAR_OVERLAYS passes causal_graph_provenance_problems()
    (#249, #78).'
  external_issues:
  - https://github.com/CultureBotAI/TaxonMech/issues/256
  - https://github.com/CultureBotAI/TaxonMech/issues/249
  - https://github.com/CultureBotAI/TaxonMech/issues/78
  previous_occurrences:
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
    finding_id: exemplar-overlay-test-fixtures-missing-host-taxon-expresses-edge-and-curation-history
  - repository: CultureBotAI/TaxonMech
    review_id: 20261110T224800Z-cycle11-stage5-remediation-review
    finding_id: exemplar-overlay-test-fixtures-missing-host-taxon-expresses-edge-and-curation-history
  - repository: CultureBotAI/TaxonMech
    review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
    finding_id: exemplar-overlay-test-fixtures-missing-host-taxon-expresses-edge-and-curation-history
  disposition_reason: 'Resolved in Cycle 11 Stage 5 under #256 (#249, #78) in tests/test_causal_graph_overlays.py
    and verified by pytest (20 passed).'
actions:
- action_id: remediate-seeder-gtdb-and-scope-provenance-cohorts
  description: 'Gate skos:closeMatch GTDB promotion to EXACT_SYNONYM and xrefs (#124,
    #63), fix GTDB polyphyly suffix mangling (#65), align pooled GTDB broadMatch genome
    totals and notes (#118, #119), reconcile seed_scope reason strain counts (#69),
    and complete direct vs subtree source attestation count notes (#8) across src/taxonmech/seed.py
    and full-corpus regeneration.'
  finding_ids:
  - gtdb-closematch-exact-promotion
  - gtdb-polyphyly-suffix-synonym-mangling
  - gtdb-pooled-broadmatch-attestation-and-note
  - curation-history-stale-scope-strain-count
  - upstream-edge-multiplicity-and-subtree-count-scope
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:1423
  - NCBITaxon:287
  - NCBITaxon:2940590
  - NCBITaxon:3121604
  - NCBITaxon:1435036
  - NCBITaxon:209650
  - NCBITaxon:206
  - NCBITaxon:33952
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Generated record builder
  - repository: CultureBotAI/TaxonMech
    path: curation/seed_scope.tsv
    role: Explicit taxon seed scope
  generator: src/taxonmech/seed.py
  acceptance_checks:
  - src/taxonmech/seed.py gates skos:closeMatch exact promotion and preserves GTDB
    polyphyly suffixes
  - Pooled GTDB broadMatch notes and genome counts accurately reflect mapping direction
    and cluster scope
  - Full corpus regenerates cleanly and passes scripts/verify_corpus.py, scripts/validate_strict.py,
    and scripts/render_pages.py --check
- action_id: implement-remaining-mechanism-and-protein-infrastructure-tasks
  description: Execute remaining INFRA_TASKS.md tasks taxonmech-infra-0002 and taxonmech-infra-0003
    to generate data/raw/taxon_trait_edges.tsv from upstream kg-microbe, expand the
    release-pinned UniProtKB / Reference Proteomes snapshot beyond curation/uniprot_proteins.tsv
    (#78), and enable bulk causal-graph coverage beyond the 15 currently maintained
    overlays.
  finding_ids:
  - mechanism-and-protein-representation-prerequisites
  target_ids:
  - NCBITaxon:562
  - NCBITaxon:83333
  - NCBITaxon:511145
  - NCBITaxon:1423
  - NCBITaxon:224308
  - NCBITaxon:287
  - NCBITaxon:208964
  - NCBITaxon:2190
  - NCBITaxon:243232
  - NCBITaxon:5207
  - NCBITaxon:235443
  - NCBITaxon:40410
  - NCBITaxon:283643
  - NCBITaxon:1859096
  - NCBITaxon:294750
  owner_paths:
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/extract.py
    role: Upstream kg-microbe extractor
  - repository: CultureBotAI/TaxonMech
    path: src/taxonmech/seed.py
    role: Seeder record builder
  - repository: CultureBotAI/TaxonMech
    path: conf/sources.yaml
    role: Pinned upstream data source registry
  - repository: CultureBotAI/TaxonMech
    path: data/raw/MANIFEST.yaml
    role: Raw source file manifest
  acceptance_checks:
  - Pinned UniProtKB reference proteome inventory validates every GENE_OR_PROTEIN
    node offline
  - Granular trait-edge extraction supports reproducible causal_graphs expansion across
    trait-attested taxa
limitations:
- The post_curation_shard_target_sha256_mismatches metric is unmeasured. The census
  omitted --verify-target-sha256, so there is no observed value for the 602,165 structured
  records. The inventory gap and overlap counts were measured separately.
- 'Four src/taxonmech/seed.py findings (#124/#63, #65, #118/#119, #69) remain open
  for Stage 5 disposition because scripts/verify_corpus.py enforces zero byte-for-byte
  drift between src/taxonmech/seed.py and all 626,048 committed YAML files in data/taxa/,
  requiring a dedicated full-corpus YAML and pages/taxon-details/*.json.gz regeneration
  pass.'
- 'Two findings (#8, #78) remain gated on upstream infrastructure tasks in INFRA_TASKS.md
  (taxonmech-infra-0001..0004) pending bulk kg-microbe trait-edge extraction, a corpus-wide
  release-pinned UniProtKB snapshot, and direct-vs-subtree attestation count alignment.'
- Literature support was not reassessed. No whole-corpus comparison with NCBI or new
  corpus-wide digest sweep was made.
related_reviews:
- repository: CultureBotAI/TaxonMech
  review_id: 20261110T224800Z-cycle11-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261111T082500Z-cycle12-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261111T121500Z-cycle12-stage3-uniprot-protein-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261110T193500Z-cycle11-stage4-corpus-record-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261109T085000Z-cycle10-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261109T173000Z-cycle10-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261110T112500Z-cycle11-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261110T144500Z-cycle11-stage3-uniprot-protein-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261108T101500Z-cycle9-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261108T134500Z-cycle9-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261108T233000Z-cycle10-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261109T025500Z-cycle10-stage3-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261107T134500Z-cycle8-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261107T163000Z-cycle8-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261108T022500Z-cycle9-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261108T070600Z-cycle9-stage3-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261106T002500Z-cycle7-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261106T030000Z-cycle7-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261106T212000Z-cycle8-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261107T085000Z-cycle8-stage3-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261105T042500Z-cycle6-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261105T082500Z-cycle6-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261105T173500Z-cycle7-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261105T212000Z-cycle7-stage3-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261101T091500Z-cycle5-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261104T083000Z-cycle5-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261104T185500Z-cycle6-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261105T015451Z-cycle6-stage3-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261031T075300Z-cycle4-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261031T113500Z-cycle4-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261031T231000Z-cycle5-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261101T040500Z-cycle5-stage3-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261024T021500Z-cycle3-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261024T055500Z-cycle3-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261025T062915Z-historical-review-metadata-batches-0014-0051
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261025T232500Z-cycle4-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261026T034000Z-cycle4-stage3-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-00
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-01
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-02
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-03
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-04
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-05
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-06
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-07
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-08
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-09
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-10
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-11
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261018T080549Z-structured-review-shard-part-12
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261019T052200Z-structured-review-shard-part-13
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261022T012228Z-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261022T141500Z-cycle2-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261022T190800Z-cycle2-stage3-uniprot-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261021T163800Z-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261023T073200Z-cycle2-stage4-corpus-record-review
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261023T110500Z-cycle2-stage5-remediation-review
  relationship: follows_up
- repository: CultureBotAI/TaxonMech
  review_id: 20261023T193500Z-cycle3-stage2-causal-graphs-curation
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261023T224500Z-cycle3-stage3-protein-examples
  relationship: consolidates
- repository: CultureBotAI/TaxonMech
  review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
  relationship: 'Dated reporting successor to the archived review in PR #266. Preserves
    the historical scientific verdict and dispositions.'
- repository: CultureBotAI/TaxonMech
  review_id: 20270102T095916Z-stage4-coverage-and-validation
  relationship: Applies the linked correction to the historical report and workflow
    export.
- repository: CultureBotAI/TaxonMech
  review_id: 20270102T095916Z-stage4-snapshot-bindings
  relationship: Applies the linked correction to the historical report and workflow
    export.
- repository: CultureBotAI/TaxonMech
  review_id: 20270102T095916Z-stage4-unmeasured-digests
  relationship: Applies the linked correction to the historical report and workflow
    export.
- repository: CultureBotAI/TaxonMech
  review_id: 20270102T095916Z-stage4-seeder-locations
  relationship: Applies the linked correction to the historical report and workflow
    export.
- repository: CultureBotAI/TaxonMech
  review_id: 20270102T095916Z-stage4-verdict-and-fan-out
  relationship: Applies the linked correction to the historical report and workflow
    export.
notes:
- Historical commands, dates, scientific judgments, recommended actions and dispositions
  below belong to the November review. The attached January observations correct how
  the evidence was described. The earlier source files remain identified by path and
  digest in the correction index.
- 'Six findings (#124/#63, #65, #118/#119, #69, #8, #78) are carried forward with
  existing open GitHub issues; no new Stage 4 finding was created.'
tags:
- cycle12-stage4-corpus-record-review
- record-review
- full-corpus-review
links:
- https://github.com/CultureBotAI/TaxonMech/pull/266
- https://github.com/CultureBotAI/TaxonMech/issues/291
- https://github.com/CultureBotAI/TaxonMech/issues/292
- https://github.com/CultureBotAI/TaxonMech/issues/293
- https://github.com/CultureBotAI/TaxonMech/issues/294
- https://github.com/CultureBotAI/TaxonMech/issues/295
- https://github.com/CultureBotAI/TaxonMech/issues/305
```
