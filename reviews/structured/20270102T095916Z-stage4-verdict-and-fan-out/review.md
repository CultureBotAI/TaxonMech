# Separate verdicts from GTDB fan-out (#295)

- Review: 20270102T095916Z-stage4-verdict-and-fan-out
- Repository: CultureBotAI/TaxonMech
- Started UTC: 2027-01-02T09:59:15.890750Z
- Finished UTC: 2027-01-02T09:59:16.970044Z
- Reviewer: Codex (not_applicable)
- Completion: completed
- Verdict: not_assessed
- Scientific review: false

## Summary

Of 602,165 structured records, 95,766 had the needs_curation verdict across all causes. The Stage 4 finding reports 74,325 records in the GTDB closeMatch fan-out subset. Neither number measures every possible promotion under #63 or #124.

## Scope And Provenance

Correct the population counted by the GTDB finding in the named review files and their rendered copies.

Selection: Review passages identified by #295.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base cc20777066b11ca99827c4aa616a99cbcb8eada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| review:20261115T041700Z-cycle12-stage4-corpus-record-review | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml # review_id=20261115T041700Z-cycle12-stage4-corpus-record-review | snapshot_row | Cycle 12 Stage 4 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare the archived statements with their supporting evidence | passed | True | review:20261115T041700Z-cycle12-stage4-corpus-record-review | Compared the verdict breakdown in corpus-review-inventories with the detailed gtdb-closematch-exact-promotion finding. The four verdict counts sum to the structured inventory total. |

## Scientific And Domain Assessments

### Cycle 12 Stage 4

quantity: supported. Targets: review:20261115T041700Z-cycle12-stage4-corpus-record-review.

Use 95,766 only for the total across verdict causes. The 74,325 fan-out cases are a subset. The total affected by the broader promotion rule is not established here. This is historical reporting and leaves the seeder findings open as recorded.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| archive-1 | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; raw-source-inventories, gtdb-harmonization-and-nomenclature, structured_needs_curation_records and gtdb-closematch-exact-promotion in both exports | supports | Archived partial review, verdict needs_curation. Read this passage with the correction below. |

## Limits And Additional Notes

- The figures are historical. No new inventory or seeder census was run.
- Only the stated reporting scope was examined. Literature support was not reassessed. The original verdicts, completion states and finding dispositions stand.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T095916Z-stage4-verdict-and-fan-out
kind: record
repository: CultureBotAI/TaxonMech
title: Separate verdicts from GTDB fan-out (#295)
started_at: '2027-01-02T09:59:15.890750Z'
finished_at: '2027-01-02T09:59:16.970044Z'
reviewer:
  identity: Codex
  kind: agent
  independence: not_applicable
  independence_basis: Documentary correction only. No independent scientific assessment.
skill: TaxonMech structured review corrections (docs/record-reviews.md)
completion: completed
verdict: not_assessed
scientific_review: false
summary: 'Of 602,165 structured records, 95,766 had the needs_curation verdict across
  all causes. The Stage 4 finding reports 74,325 records in the GTDB closeMatch fan-out
  subset. Neither number measures every possible promotion under #63 or #124.'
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
  description: Correct the population counted by the GTDB finding in the named review
    files and their rendered copies.
  selection: 'Review passages identified by #295.'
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
  summary: Compared the verdict breakdown in corpus-review-inventories with the detailed
    gtdb-closematch-exact-promotion finding. The four verdict counts sum to the structured
    inventory total.
  target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
  evidence_ids:
  - archive-1
evidence:
- evidence_id: archive-1
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: raw-source-inventories, gtdb-harmonization-and-nomenclature, structured_needs_curation_records
    and gtdb-closematch-exact-promotion in both exports
  accessed_at: '2027-01-02T09:59:16.901877Z'
  support: supports
  summary: Archived partial review, verdict needs_curation. Read this passage with
    the correction below.
  snapshot_sha256: 1e2b8c431cf89d2f8d062cd9b9f2dd96839618a36134b40fa8afd38be6a8ef0c
assessments:
- assessment_id: correction-1
  topic: Cycle 12 Stage 4
  area: quantity
  outcome: supported
  summary: Use 95,766 only for the total across verdict causes. The 74,325 fan-out
    cases are a subset. The total affected by the broader promotion rule is not established
    here. This is historical reporting and leaves the seeder findings open as recorded.
  target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
  evidence_ids:
  - archive-1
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
    definition: Fan-out subset reported in the historical GTDB finding.
    denominator: 602165
findings: []
actions: []
limitations:
- The figures are historical. No new inventory or seeder census was run.
- Only the stated reporting scope was examined. Literature support was not reassessed.
  The original verdicts, completion states and finding dispositions stand.
related_reviews:
- repository: CultureBotAI/TaxonMech
  review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
  relationship: Corrects the population counted by the GTDB finding only. All original
    scientific judgments, findings, verdicts and completion states stand.
links:
- https://github.com/CultureBotAI/TaxonMech/issues/295
tags:
- correction
- provenance
```
