# Seeder locations at the reviewed revision (#294)

- Review: 20270102T095916Z-stage4-seeder-locations
- Repository: CultureBotAI/TaxonMech
- Started UTC: 2027-01-02T09:59:15.890750Z
- Finished UTC: 2027-01-02T09:59:16.813821Z
- Reviewer: Codex (not_applicable)
- Completion: completed
- Verdict: not_assessed
- Scientific review: false

## Summary

Use the line links below for both the archived findings and the matching workflow passages. They refer to src/taxonmech/seed.py at e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c.

## Scope And Provenance

Correct the seeder references in the named review files and their rendered copies.

Selection: Review passages identified by #294.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base cc20777066b11ca99827c4aa616a99cbcb8eada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| review:20261115T041700Z-cycle12-stage4-corpus-record-review | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml # review_id=20261115T041700Z-cycle12-stage4-corpus-record-review | snapshot_row | Cycle 12 Stage 4 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare the archived statements with their supporting evidence | passed | True | review:20261115T041700Z-cycle12-stage4-corpus-record-review | Checked the source with line numbering from one at the archived revision. Matched the GTDB, strain and direct-source statements to build_document and verified the overlay helper ranges. |

## Scientific And Domain Assessments

### Cycle 12 Stage 4

provenance: supported. Targets: review:20261115T041700Z-cycle12-stage4-corpus-record-review.

The GTDB mapping block is at 1314–1335, the pooled note at 1326–1327, label conversion at 1332–1333 and the primary assertion at 1439–1452. Use the main merge commits for older resolutions in PR #198 (e0cc7c86ac2107242ab499db610737f5fcad1c9b) and PR #247 (6a86624b7ba126a5982b758431b9804cf0ffb395). These pointers do not change any finding.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| archive-1 | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; schema-seeder-validator-code, gtdb-harmonization-and-nomenclature, seeder finding descriptions, normalization notes and workflow copies | supports | Archived partial review, verdict needs_curation. Read this passage with the correction below. |
| promotion | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1314-L1335; src/taxonmech/seed.py at the Stage 4 source revision | supports | GTDB promotion and sorting in build_document, replacing 1256–1279 for #63 and #124. |
| normalization | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1330-L1333; src/taxonmech/seed.py at the Stage 4 source revision | supports | Species label normalization and xrefs, replacing 1274–1275 for #65. |
| note | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1325-L1327; src/taxonmech/seed.py at the Stage 4 source revision | supports | The pooled broadMatch note, replacing 1267–1269 for #119. |
| count | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1439-L1453; src/taxonmech/seed.py at the Stage 4 source revision | supports | The primary genome count and further-cluster note, replacing 1381–1395 for #118. |
| strains | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1353-L1407; src/taxonmech/seed.py at the Stage 4 source revision | supports | Descendant aggregation and strain_count for #69. |
| reason | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1494-L1505; src/taxonmech/seed.py at the Stage 4 source revision | supports | The initial history event copies scope_reason here, replacing 1437–1447 for #69. |
| direct | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1473-L1492; src/taxonmech/seed.py at the Stage 4 source revision | supports | The four direct-only non-BacDive counts, replacing 1415–1433 for #8. |
| pattern | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L91; src/taxonmech/seed.py at the Stage 4 source revision | supports | EC_NUMBER_PATTERN is defined here, replacing line 87. |
| catalog | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L341-L501; src/taxonmech/seed.py at the Stage 4 source revision | supports | load_uniprot_proteins at this revision. |
| strain-format | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L861-L866; src/taxonmech/seed.py at the Stage 4 source revision | supports | The strain_id syntax check in validate_causal_graph_proteins. |
| strain-scope | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L961-L978; src/taxonmech/seed.py at the Stage 4 source revision | supports | The strain_id linkage and lineage checks in that function. |

## Limits And Additional Notes

- Only the stated reporting scope was examined. Literature support was not reassessed. The original verdicts, completion states and finding dispositions stand.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T095916Z-stage4-seeder-locations
kind: record
repository: CultureBotAI/TaxonMech
title: Seeder locations at the reviewed revision (#294)
started_at: '2027-01-02T09:59:15.890750Z'
finished_at: '2027-01-02T09:59:16.813821Z'
reviewer:
  identity: Codex
  kind: agent
  independence: not_applicable
  independence_basis: Documentary correction only. No independent scientific assessment.
skill: TaxonMech structured review corrections (docs/record-reviews.md)
completion: completed
verdict: not_assessed
scientific_review: false
summary: Use the line links below for both the archived findings and the matching
  workflow passages. They refer to src/taxonmech/seed.py at e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c.
source:
  git_revision: cc20777066b11ca99827c4aa616a99cbcb8eada7
  state: working_tree
  inputs:
  - path: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.md
    sha256: 99bee8530f55e9e5b7e037ccb8e94d4148a8d1d86d989117f08a031c9c42c29a
    role: context
  - path: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
    sha256: 1e2b8c431cf89d2f8d062cd9b9f2dd96839618a36134b40fa8afd38be6a8ef0c
    role: target
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000012/stage-04/revision-0001/corpus_coverage_summary.json
    sha256: 5cf7c1bdc770cb38d49449432f46c1102b6cf7a39ca5eb72a9c1eeb5f9129f6d
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000012/stage-04/revision-0001/evidence.yaml
    sha256: 7f446871168491fa74109f6f402bbef77fb3bf99227f7348f6de07f08292eaec
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000012/stage-04/revision-0001/review_findings.yaml
    sha256: 918ffe01149396e0d7621c698b01e82b286bd0ff8be8ee55bec797455fccb8dd
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000012/stage-04/revision-0001/review_report.md
    sha256: 99bee8530f55e9e5b7e037ccb8e94d4148a8d1d86d989117f08a031c9c42c29a
    role: context
scope:
  description: Correct the seeder references in the named review files and their rendered
    copies.
  selection: 'Review passages identified by #294.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
targets:
- target_id: review:20261115T041700Z-cycle12-stage4-corpus-record-review
  path: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  selector: review_id=20261115T041700Z-cycle12-stage4-corpus-record-review
  label: Cycle 12 Stage 4
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
checks:
- check_id: compare
  name: Compare the archived statements with their supporting evidence
  required: true
  status: passed
  summary: Checked the source with line numbering from one at the archived revision.
    Matched the GTDB, strain and direct-source statements to build_document and verified
    the overlay helper ranges.
  target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
  evidence_ids:
  - archive-1
evidence:
- evidence_id: archive-1
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: schema-seeder-validator-code, gtdb-harmonization-and-nomenclature, seeder
    finding descriptions, normalization notes and workflow copies
  accessed_at: '2027-01-02T09:59:16.749588Z'
  support: supports
  summary: Archived partial review, verdict needs_curation. Read this passage with
    the correction below.
  snapshot_sha256: 1e2b8c431cf89d2f8d062cd9b9f2dd96839618a36134b40fa8afd38be6a8ef0c
- evidence_id: promotion
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1314-L1335
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: 'GTDB promotion and sorting in build_document, replacing 1256–1279 for
    #63 and #124.'
  support: supports
  accessed_at: '2027-01-02T09:59:16.749371Z'
- evidence_id: normalization
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1330-L1333
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: 'Species label normalization and xrefs, replacing 1274–1275 for #65.'
  support: supports
  accessed_at: '2027-01-02T09:59:16.749394Z'
- evidence_id: note
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1325-L1327
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: 'The pooled broadMatch note, replacing 1267–1269 for #119.'
  support: supports
  accessed_at: '2027-01-02T09:59:16.749398Z'
- evidence_id: count
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1439-L1453
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: 'The primary genome count and further-cluster note, replacing 1381–1395
    for #118.'
  support: supports
  accessed_at: '2027-01-02T09:59:16.749401Z'
- evidence_id: strains
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1353-L1407
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: 'Descendant aggregation and strain_count for #69.'
  support: supports
  accessed_at: '2027-01-02T09:59:16.749404Z'
- evidence_id: reason
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1494-L1505
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: 'The initial history event copies scope_reason here, replacing 1437–1447
    for #69.'
  support: supports
  accessed_at: '2027-01-02T09:59:16.749426Z'
- evidence_id: direct
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1473-L1492
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: 'The four direct-only non-BacDive counts, replacing 1415–1433 for #8.'
  support: supports
  accessed_at: '2027-01-02T09:59:16.749429Z'
- evidence_id: pattern
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L91
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: EC_NUMBER_PATTERN is defined here, replacing line 87.
  support: supports
  accessed_at: '2027-01-02T09:59:16.749431Z'
- evidence_id: catalog
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L341-L501
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: load_uniprot_proteins at this revision.
  support: supports
  accessed_at: '2027-01-02T09:59:16.749436Z'
- evidence_id: strain-format
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L861-L866
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: The strain_id syntax check in validate_causal_graph_proteins.
  support: supports
  accessed_at: '2027-01-02T09:59:16.749455Z'
- evidence_id: strain-scope
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L961-L978
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: The strain_id linkage and lineage checks in that function.
  support: supports
  accessed_at: '2027-01-02T09:59:16.749457Z'
assessments:
- assessment_id: correction-1
  topic: Cycle 12 Stage 4
  area: provenance
  outcome: supported
  summary: 'The GTDB mapping block is at 1314–1335, the pooled note at 1326–1327,
    label conversion at 1332–1333 and the primary assertion at 1439–1452. Use the
    main merge commits for older resolutions in PR #198 (e0cc7c86ac2107242ab499db610737f5fcad1c9b)
    and PR #247 (6a86624b7ba126a5982b758431b9804cf0ffb395). These pointers do not
    change any finding.'
  target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
  evidence_ids:
  - archive-1
  - promotion
  - normalization
  - note
  - count
  - strains
  - reason
  - direct
  - pattern
  - catalog
  - strain-format
  - strain-scope
findings: []
actions: []
limitations:
- Only the stated reporting scope was examined. Literature support was not reassessed.
  The original verdicts, completion states and finding dispositions stand.
related_reviews:
- repository: CultureBotAI/TaxonMech
  review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
  relationship: Corrects the seeder references only. All original scientific judgments,
    findings, verdicts and completion states stand.
links:
- https://github.com/CultureBotAI/TaxonMech/issues/294
tags:
- correction
- provenance
```
