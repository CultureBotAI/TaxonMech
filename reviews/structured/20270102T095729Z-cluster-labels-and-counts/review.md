# GTDB labels and genome counts in three reviews (#306)

- Review: 20270102T095729Z-cluster-labels-and-counts
- Repository: CultureBotAI/TaxonMech
- Started UTC: 2027-01-02T09:57:29.058689Z
- Finished UTC: 2027-01-02T09:57:29.984384Z
- Reviewer: Codex (not_applicable)
- Completion: completed
- Verdict: not_assessed
- Scientific review: false

## Summary

The decimal count after each of ten GTDB labels is a separate quantity. These lists replace the joined spellings everywhere in the named passages.

## Scope And Provenance

Correct GTDB labels and counts in the named review files and their rendered copies.

Selection: Review passages identified by #306.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: working_tree at Git base cc20777066b11ca99827c4aa616a99cbcb8eada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| review:20261020T040818Z-acidiplasma_sp | reviews/structured/20261020T040818Z-acidiplasma_sp/review.yaml # review_id=20261020T040818Z-acidiplasma_sp | snapshot_row | Acidiplasma sp. |
| review:20261020T041103Z-aeropyrum_sp | reviews/structured/20261020T041103Z-aeropyrum_sp/review.yaml # review_id=20261020T041103Z-aeropyrum_sp | snapshot_row | Aeropyrum sp. |
| review:20261020T065850Z-aigarchaeota_archaeon | reviews/structured/20261020T065850Z-aigarchaeota_archaeon/review.yaml # review_id=20261020T065850Z-aigarchaeota_archaeon | snapshot_row | Aigarchaeota archaeon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare the archived statements with their supporting evidence | passed | True | review:20261020T040818Z-acidiplasma_sp, review:20261020T041103Z-aeropyrum_sp, review:20261020T065850Z-aigarchaeota_archaeon | Matched ten rows in data/raw/gtdb_mappings.tsv to data/raw/gtdb_species.tsv at 9b5a8fff5185b38dc5c77bb35235152c81ea7765. Counted their members using the species component of gtdb_taxonomy in data/catalog/gtdb_genomes-0000.jsonl.gz through -0018.jsonl.gz. All ten totals agree. None of the concatenated identifiers occurs in the species table. |

## Scientific And Domain Assessments

### Acidiplasma sp.

quantity: supported. Targets: review:20261020T040818Z-acidiplasma_sp.

NCBITaxon:1872114 has the following historical mappings. s__Acidiplasma_aeolicum (17 genomes), s__Acidiplasma_sp021846395 (8 genomes), s__Acidiplasma_sp021835025 (6 genomes). All three remain pooled. The recorded primary count was 17, and 31 is the sum across clusters.

### Aeropyrum sp.

quantity: supported. Targets: review:20261020T041103Z-aeropyrum_sp.

NCBITaxon:1872399 has the following historical mappings. s__Aeropyrum_sp015521685 (3 genomes), s__Aeropyrum_sp015523465 (1 genome). The first cluster includes two genomes for TaxID 1872399 and one for 2933264. The singleton includes only 1872399. The finding about the other-taxa clause stands.

### Aigarchaeota archaeon

quantity: supported. Targets: review:20261020T065850Z-aigarchaeota_archaeon.

NCBITaxon:2528703 has the following historical mappings. s__Geocrenenecus_sp025058515 (3 genomes), s__Wolframiiraptor_sp025059415 (3 genomes), s__Benthortus_lauensis (2 genomes), s__JANXDH01_sp025059745 (2 genomes), s__Terraquivivens_sp025059205 (2 genomes). All five remain pooled. The recorded primary count was 3, and 12 is the sum across clusters.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| archive-1 | reviews/structured/20261020T040818Z-acidiplasma_sp/review.yaml; assessments.taxonomy-mapping | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-2 | reviews/structured/20261020T041103Z-aeropyrum_sp/review.yaml; assessments.taxonomy-mapping and findings.pooled-note-other-taxa | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-3 | reviews/structured/20261020T065850Z-aigarchaeota_archaeon/review.yaml; checks.gtdb-primary-counts and assessments.taxonomy-mapping | supports | Archived partial review, verdict pass_with_limitations. Read this passage with the correction below. |

## Limits And Additional Notes

- The quantities describe cluster membership at the original pin. They do not establish identity with an NCBI taxon. The original pooled-mapping findings and the seeder issue #119 stand.
- Only the stated reporting scope was examined. Literature support was not reassessed. The original verdicts, completion states and finding dispositions stand.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T095729Z-cluster-labels-and-counts
kind: batch
repository: CultureBotAI/TaxonMech
title: GTDB labels and genome counts in three reviews (#306)
started_at: '2027-01-02T09:57:29.058689Z'
finished_at: '2027-01-02T09:57:29.984384Z'
reviewer:
  identity: Codex
  kind: agent
  independence: not_applicable
  independence_basis: Documentary correction only. No independent scientific assessment.
skill: TaxonMech structured review corrections (docs/record-reviews.md)
completion: completed
verdict: not_assessed
scientific_review: false
summary: The decimal count after each of ten GTDB labels is a separate quantity. These
  lists replace the joined spellings everywhere in the named passages.
source:
  git_revision: cc20777066b11ca99827c4aa616a99cbcb8eada7
  state: working_tree
  inputs:
  - path: reviews/structured/20261020T040818Z-acidiplasma_sp/review.md
    sha256: cff5331d65c9e1bc0edccbde33ce4da77201b097dd8a6b4f4b101775c928ed4a
    role: context
  - path: reviews/structured/20261020T040818Z-acidiplasma_sp/review.yaml
    sha256: 8e62848db52b6626de6e206d67ed488960bf6fae683a77b0fc87ad83d971f04e
    role: target
  - path: reviews/structured/20261020T041103Z-aeropyrum_sp/review.md
    sha256: 3b3e331ce5580069cdf7fe81c0172681b86e682e1ba1a3705b12226295995a7b
    role: context
  - path: reviews/structured/20261020T041103Z-aeropyrum_sp/review.yaml
    sha256: 3c2d7cf652bca0a4248d965b5cc6456c992301ea55f200216cd5e8366ddf87b0
    role: target
  - path: reviews/structured/20261020T065850Z-aigarchaeota_archaeon/review.md
    sha256: 1d9b6284e832440814f4406a26c9a119cf606e7e8ee3c83eb8301af2505ded9b
    role: context
  - path: reviews/structured/20261020T065850Z-aigarchaeota_archaeon/review.yaml
    sha256: 8520d579704fa97caab9b04e65d93708541b0cde6b5276fcf9979e029c689541
    role: target
scope:
  description: Correct GTDB labels and counts in the named review files and their
    rendered copies.
  selection: 'Review passages identified by #306.'
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - review:20261020T040818Z-acidiplasma_sp
  - review:20261020T041103Z-aeropyrum_sp
  - review:20261020T065850Z-aigarchaeota_archaeon
targets:
- target_id: review:20261020T040818Z-acidiplasma_sp
  path: reviews/structured/20261020T040818Z-acidiplasma_sp/review.yaml
  selector: review_id=20261020T040818Z-acidiplasma_sp
  label: Acidiplasma sp.
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T041103Z-aeropyrum_sp
  path: reviews/structured/20261020T041103Z-aeropyrum_sp/review.yaml
  selector: review_id=20261020T041103Z-aeropyrum_sp
  label: Aeropyrum sp.
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T065850Z-aigarchaeota_archaeon
  path: reviews/structured/20261020T065850Z-aigarchaeota_archaeon/review.yaml
  selector: review_id=20261020T065850Z-aigarchaeota_archaeon
  label: Aigarchaeota archaeon
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
checks:
- check_id: compare
  name: Compare the archived statements with their supporting evidence
  required: true
  status: passed
  summary: Matched ten rows in data/raw/gtdb_mappings.tsv to data/raw/gtdb_species.tsv
    at 9b5a8fff5185b38dc5c77bb35235152c81ea7765. Counted their members using the species
    component of gtdb_taxonomy in data/catalog/gtdb_genomes-0000.jsonl.gz through
    -0018.jsonl.gz. All ten totals agree. None of the concatenated identifiers occurs
    in the species table.
  target_ids:
  - review:20261020T040818Z-acidiplasma_sp
  - review:20261020T041103Z-aeropyrum_sp
  - review:20261020T065850Z-aigarchaeota_archaeon
  evidence_ids:
  - archive-1
  - archive-2
  - archive-3
evidence:
- evidence_id: archive-1
  kind: prior_review
  reference: reviews/structured/20261020T040818Z-acidiplasma_sp/review.yaml
  locator: assessments.taxonomy-mapping
  accessed_at: '2027-01-02T09:57:29.914629Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 8e62848db52b6626de6e206d67ed488960bf6fae683a77b0fc87ad83d971f04e
- evidence_id: archive-2
  kind: prior_review
  reference: reviews/structured/20261020T041103Z-aeropyrum_sp/review.yaml
  locator: assessments.taxonomy-mapping and findings.pooled-note-other-taxa
  accessed_at: '2027-01-02T09:57:29.914727Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 3c2d7cf652bca0a4248d965b5cc6456c992301ea55f200216cd5e8366ddf87b0
- evidence_id: archive-3
  kind: prior_review
  reference: reviews/structured/20261020T065850Z-aigarchaeota_archaeon/review.yaml
  locator: checks.gtdb-primary-counts and assessments.taxonomy-mapping
  accessed_at: '2027-01-02T09:57:29.914782Z'
  support: supports
  summary: Archived partial review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 8520d579704fa97caab9b04e65d93708541b0cde6b5276fcf9979e029c689541
assessments:
- assessment_id: correction-1
  topic: Acidiplasma sp.
  area: quantity
  outcome: supported
  summary: NCBITaxon:1872114 has the following historical mappings. s__Acidiplasma_aeolicum
    (17 genomes), s__Acidiplasma_sp021846395 (8 genomes), s__Acidiplasma_sp021835025
    (6 genomes). All three remain pooled. The recorded primary count was 17, and 31
    is the sum across clusters.
  target_ids:
  - review:20261020T040818Z-acidiplasma_sp
  evidence_ids:
  - archive-1
- assessment_id: correction-2
  topic: Aeropyrum sp.
  area: quantity
  outcome: supported
  summary: NCBITaxon:1872399 has the following historical mappings. s__Aeropyrum_sp015521685
    (3 genomes), s__Aeropyrum_sp015523465 (1 genome). The first cluster includes two
    genomes for TaxID 1872399 and one for 2933264. The singleton includes only 1872399.
    The finding about the other-taxa clause stands.
  target_ids:
  - review:20261020T041103Z-aeropyrum_sp
  evidence_ids:
  - archive-2
- assessment_id: correction-3
  topic: Aigarchaeota archaeon
  area: quantity
  outcome: supported
  summary: NCBITaxon:2528703 has the following historical mappings. s__Geocrenenecus_sp025058515
    (3 genomes), s__Wolframiiraptor_sp025059415 (3 genomes), s__Benthortus_lauensis
    (2 genomes), s__JANXDH01_sp025059745 (2 genomes), s__Terraquivivens_sp025059205
    (2 genomes). All five remain pooled. The recorded primary count was 3, and 12
    is the sum across clusters.
  target_ids:
  - review:20261020T065850Z-aigarchaeota_archaeon
  evidence_ids:
  - archive-3
findings: []
actions: []
limitations:
- 'The quantities describe cluster membership at the original pin. They do not establish
  identity with an NCBI taxon. The original pooled-mapping findings and the seeder
  issue #119 stand.'
- Only the stated reporting scope was examined. Literature support was not reassessed.
  The original verdicts, completion states and finding dispositions stand.
related_reviews:
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T040818Z-acidiplasma_sp
  relationship: Corrects GTDB labels and counts only. All original scientific judgments,
    findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T041103Z-aeropyrum_sp
  relationship: Corrects GTDB labels and counts only. All original scientific judgments,
    findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T065850Z-aigarchaeota_archaeon
  relationship: Corrects GTDB labels and counts only. All original scientific judgments,
    findings, verdicts and completion states stand.
links:
- https://github.com/CultureBotAI/TaxonMech/issues/306
tags:
- correction
- provenance
```
