# Which files the Stage 4 digests cover (#292)

- Review: 20270102T095916Z-stage4-snapshot-bindings
- Repository: CultureBotAI/TaxonMech
- Started UTC: 2027-01-02T09:59:15.890750Z
- Finished UTC: 2027-01-02T09:59:16.474654Z
- Reviewer: Codex (not_applicable)
- Completion: completed
- Verdict: not_assessed
- Scientific review: false

## Summary

Each replacement snapshot_sha256 below binds a manifest of the listed inputs. The original per-file hashes remain the authority for the individual bytes.

## Scope And Provenance

Correct the five snapshot digests in the named review files and their rendered copies.

Selection: Review passages identified by #292.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base cc20777066b11ca99827c4aa616a99cbcb8eada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| review:20261115T041700Z-cycle12-stage4-corpus-record-review | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml # review_id=20261115T041700Z-cycle12-stage4-corpus-record-review | snapshot_row | Cycle 12 Stage 4 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare the archived statements with their supporting evidence | passed | True | review:20261115T041700Z-cycle12-stage4-corpus-record-review | Resolved each named member against the archived input manifest. Compared single-file hashes and calculated five group hashes. Verified the non-shard members against the pinned Git blobs. The 14 shard hashes were taken from the manifest without a target sweep. |

## Scientific And Domain Assessments

### Cycle 12 Stage 4

provenance: supported. Targets: review:20261115T041700Z-cycle12-stage4-corpus-record-review.

For each evidence reference, take its literal paths, expand part-00.tsv through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs. Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation with SHA-256, including the last LF and no header.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| archive-1 | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; All five evidence.snapshot_sha256 fields and their source.inputs | supports | Archived partial review, verdict needs_curation. Read this passage with the correction below. |
| corpus-review-inventories | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; evidence.corpus-review-inventories and source.inputs | supports | The old digest covers only docs/structured-review-batches.tsv. The replacement manifest binds 17 paths. SHA-256 337cbc79a3cee8eac7ce3d1a0ec5b0d36e69a057e95db3f6f3853f57fa9d811b. |
| exemplar-target-records | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; evidence.exemplar-target-records and source.inputs | supports | The old digest matches no single named member. Its construction is undocumented. The replacement manifest binds 27 paths. SHA-256 6fc44fa3c0a8a2d18a38c142336d8ec332e7adcb9e20f080f486e9fe78e613b7. |
| cycle12-causal-graph-and-uniprot-overlays | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; evidence.cycle12-causal-graph-and-uniprot-overlays and source.inputs | supports | The old digest covers only reviews/structured/20261111T121500Z-cycle12-stage3-uniprot-protein-curation/review.yaml. The replacement manifest binds 19 paths. SHA-256 f266045a94650fd602f1f0a561df8da3be907ea246dd2c40bbd2d9133976ec00. |
| raw-source-inventories | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; evidence.raw-source-inventories and source.inputs | supports | The old digest covers only curation/seed_scope.tsv. The replacement manifest binds 7 paths. SHA-256 6830fd6888980cb792ae1ddddc33bc2e21b8e1c846e9fbe91cc82d93b2638701. |
| schema-seeder-validator-code | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; evidence.schema-seeder-validator-code and source.inputs | supports | The old digest matches no single named member. Its construction is undocumented. The code group contains the 13 paths in the reference, excluding separate test files. The replacement manifest binds 13 paths. SHA-256 d4219f67005d0382e835a3e3d864dcb7c07b54f5168ecc5cbffc11496a908f55. |

## Limits And Additional Notes

- These hashes identify input groups. They do not authenticate individual taxon records against the shard rows.
- Only the stated reporting scope was examined. Literature support was not reassessed. The original verdicts, completion states and finding dispositions stand.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T095916Z-stage4-snapshot-bindings
kind: record
repository: CultureBotAI/TaxonMech
title: Which files the Stage 4 digests cover (#292)
started_at: '2027-01-02T09:59:15.890750Z'
finished_at: '2027-01-02T09:59:16.474654Z'
reviewer:
  identity: Codex
  kind: agent
  independence: not_applicable
  independence_basis: Documentary correction only. No independent scientific assessment.
skill: TaxonMech structured review corrections (docs/record-reviews.md)
completion: completed
verdict: not_assessed
scientific_review: false
summary: Each replacement snapshot_sha256 below binds a manifest of the listed inputs.
  The original per-file hashes remain the authority for the individual bytes.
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
  description: Correct the five snapshot digests in the named review files and their
    rendered copies.
  selection: 'Review passages identified by #292.'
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
  summary: Resolved each named member against the archived input manifest. Compared
    single-file hashes and calculated five group hashes. Verified the non-shard members
    against the pinned Git blobs. The 14 shard hashes were taken from the manifest
    without a target sweep.
  target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
  evidence_ids:
  - archive-1
evidence:
- evidence_id: archive-1
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: All five evidence.snapshot_sha256 fields and their source.inputs
  accessed_at: '2027-01-02T09:59:16.407497Z'
  support: supports
  summary: Archived partial review, verdict needs_curation. Read this passage with
    the correction below.
  snapshot_sha256: 1e2b8c431cf89d2f8d062cd9b9f2dd96839618a36134b40fa8afd38be6a8ef0c
- evidence_id: corpus-review-inventories
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: evidence.corpus-review-inventories and source.inputs
  summary: The old digest covers only docs/structured-review-batches.tsv. The replacement
    manifest binds 17 paths. SHA-256 337cbc79a3cee8eac7ce3d1a0ec5b0d36e69a057e95db3f6f3853f57fa9d811b.
  support: supports
  accessed_at: '2027-01-02T09:59:16.407431Z'
  snapshot_sha256: 337cbc79a3cee8eac7ce3d1a0ec5b0d36e69a057e95db3f6f3853f57fa9d811b
- evidence_id: exemplar-target-records
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: evidence.exemplar-target-records and source.inputs
  summary: The old digest matches no single named member. Its construction is undocumented.
    The replacement manifest binds 27 paths. SHA-256 6fc44fa3c0a8a2d18a38c142336d8ec332e7adcb9e20f080f486e9fe78e613b7.
  support: supports
  accessed_at: '2027-01-02T09:59:16.407449Z'
  snapshot_sha256: 6fc44fa3c0a8a2d18a38c142336d8ec332e7adcb9e20f080f486e9fe78e613b7
- evidence_id: cycle12-causal-graph-and-uniprot-overlays
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: evidence.cycle12-causal-graph-and-uniprot-overlays and source.inputs
  summary: The old digest covers only reviews/structured/20261111T121500Z-cycle12-stage3-uniprot-protein-curation/review.yaml.
    The replacement manifest binds 19 paths. SHA-256 f266045a94650fd602f1f0a561df8da3be907ea246dd2c40bbd2d9133976ec00.
  support: supports
  accessed_at: '2027-01-02T09:59:16.407453Z'
  snapshot_sha256: f266045a94650fd602f1f0a561df8da3be907ea246dd2c40bbd2d9133976ec00
- evidence_id: raw-source-inventories
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: evidence.raw-source-inventories and source.inputs
  summary: The old digest covers only curation/seed_scope.tsv. The replacement manifest
    binds 7 paths. SHA-256 6830fd6888980cb792ae1ddddc33bc2e21b8e1c846e9fbe91cc82d93b2638701.
  support: supports
  accessed_at: '2027-01-02T09:59:16.407458Z'
  snapshot_sha256: 6830fd6888980cb792ae1ddddc33bc2e21b8e1c846e9fbe91cc82d93b2638701
- evidence_id: schema-seeder-validator-code
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: evidence.schema-seeder-validator-code and source.inputs
  summary: The old digest matches no single named member. Its construction is undocumented.
    The code group contains the 13 paths in the reference, excluding separate test
    files. The replacement manifest binds 13 paths. SHA-256 d4219f67005d0382e835a3e3d864dcb7c07b54f5168ecc5cbffc11496a908f55.
  support: supports
  accessed_at: '2027-01-02T09:59:16.407462Z'
  snapshot_sha256: d4219f67005d0382e835a3e3d864dcb7c07b54f5168ecc5cbffc11496a908f55
assessments:
- assessment_id: correction-1
  topic: Cycle 12 Stage 4
  area: provenance
  outcome: supported
  summary: For each evidence reference, take its literal paths, expand part-00.tsv
    through part-13.tsv inclusive and expand NCBITaxon_*.yaml against source.inputs.
    Sort unique paths by UTF-8 bytes. For each append the lowercase source.inputs
    SHA-256, two ASCII spaces, the repository-relative path and LF. Hash the concatenation
    with SHA-256, including the last LF and no header.
  target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
  evidence_ids:
  - archive-1
  - corpus-review-inventories
  - exemplar-target-records
  - cycle12-causal-graph-and-uniprot-overlays
  - raw-source-inventories
  - schema-seeder-validator-code
findings: []
actions: []
limitations:
- These hashes identify input groups. They do not authenticate individual taxon records
  against the shard rows.
- Only the stated reporting scope was examined. Literature support was not reassessed.
  The original verdicts, completion states and finding dispositions stand.
related_reviews:
- repository: CultureBotAI/TaxonMech
  review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
  relationship: Corrects the five snapshot digests only. All original scientific judgments,
    findings, verdicts and completion states stand.
links:
- https://github.com/CultureBotAI/TaxonMech/issues/292
tags:
- correction
- provenance
```
