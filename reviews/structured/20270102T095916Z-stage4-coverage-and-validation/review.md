# What the inventory, strict and overlay checks measured (#291 and #305)

- Review: 20270102T095916Z-stage4-coverage-and-validation
- Repository: CultureBotAI/TaxonMech
- Started UTC: 2027-01-02T09:59:15.890750Z
- Finished UTC: 2027-01-02T09:59:16.141348Z
- Reviewer: Codex (not_applicable)
- Completion: completed
- Verdict: not_assessed
- Scientific review: false

## Summary

The census counted 626,048 paths, with 23,883 legacy records and 602,165 structured records across 14 shards and 611 batches. There were zero gaps and zero overlaps. It checked inventory membership and shard metadata. A complete comparison of identifiers, labels, ranks, domains, parents and lineages with NCBI was not performed.

## Scope And Provenance

Correct the scope of the census and validation checks in the named review files and their rendered copies.

Selection: Review passages identified by #291+#305.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base cc20777066b11ca99827c4aa616a99cbcb8eada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| review:20261115T041700Z-cycle12-stage4-corpus-record-review | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml # review_id=20261115T041700Z-cycle12-stage4-corpus-record-review | snapshot_row | Cycle 12 Stage 4 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare the archived statements with their supporting evidence | passed | True | review:20261115T041700Z-cycle12-stage4-corpus-record-review | Matched the strict command arguments to the 27 target paths and checked the expected overlay IDs against the 15 overlay inputs at e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c. Traced the two validator paths in the pinned code. |

## Scientific And Domain Assessments

### Cycle 12 Stage 4

scope: supported. Targets: review:20261115T041700Z-cycle12-stage4-corpus-record-review.

The recorded strict command checked 27 documents against the closed LinkML JSON Schema. The review describes inspection of the same exemplars. Their TaxIDs were 562, 83333, 511145, 1423, 224308, 287, 208964, 2940590, 3121604, 1435036, 209650, 206, 33952, 2190, 243232, 2287, 4932, 5207, 235443, 40410, 283643, 1859096, 294750, 5755, 155900, 408170, 32644. This does not certify agreement of every field with NCBI. The separate overlay suite reported 20 passing tests. Its committed-overlay test loaded 15 overlays for TaxIDs 1423, 1859096, 208964, 2190, 224308, 235443, 243232, 283643, 287, 294750, 40410, 511145, 5207, 562, 83333. The loader checks graph structure, event chronology and protein data, using the local UniProt table when present. The other 12 schema examples have no semantic result from this test.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| archive-1 | reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml; checks.validate-strict, checks.causal-graph-overlay-roundtrip-tests, raw-source-inventories, corpus-review-coverage-and-identity and causal-graphs-uniprot-and-mechanism-completeness | supports | Archived partial review, verdict needs_curation. Read this passage with the correction below. |
| inventory | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/scripts/corpus_review_inventory.py#L541-L578; scripts/corpus_review_inventory.py at the Stage 4 source revision | supports | The ordinary census compares inventory and path sets. |
| strict | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/scripts/validate_strict.py#L42-L100; scripts/validate_strict.py at the Stage 4 source revision | supports | validate_batch uses validate_one and the closed JSON Schema plugin. It does not invoke the seeder or read the protein catalog. |
| overlay-test | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/tests/test_causal_graph_overlays.py#L875-L901; tests/test_causal_graph_overlays.py at the Stage 4 source revision | supports | The committed-overlay test calls load_causal_graphs and checks the exact set of graph and event IDs. |
| loader | https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1076-L1089; src/taxonmech/seed.py at the Stage 4 source revision | supports | The overlay loader separately calls validate_causal_graph_structure, validate_causal_graph_events, load_uniprot_proteins when available and validate_causal_graph_proteins. |

## Limits And Additional Notes

- No full taxonomic field comparison, live UniProt query or corpus regeneration was attempted. The historical command results are attributed to the archived review.
- Only the stated reporting scope was examined. Literature support was not reassessed. The original verdicts, completion states and finding dispositions stand.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T095916Z-stage4-coverage-and-validation
kind: record
repository: CultureBotAI/TaxonMech
title: 'What the inventory, strict and overlay checks measured (#291 and #305)'
started_at: '2027-01-02T09:59:15.890750Z'
finished_at: '2027-01-02T09:59:16.141348Z'
reviewer:
  identity: Codex
  kind: agent
  independence: not_applicable
  independence_basis: Documentary correction only. No independent scientific assessment.
skill: TaxonMech structured review corrections (docs/record-reviews.md)
completion: completed
verdict: not_assessed
scientific_review: false
summary: The census counted 626,048 paths, with 23,883 legacy records and 602,165
  structured records across 14 shards and 611 batches. There were zero gaps and zero
  overlaps. It checked inventory membership and shard metadata. A complete comparison
  of identifiers, labels, ranks, domains, parents and lineages with NCBI was not performed.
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
  description: Correct the scope of the census and validation checks in the named
    review files and their rendered copies.
  selection: 'Review passages identified by #291+#305.'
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
  summary: Matched the strict command arguments to the 27 target paths and checked
    the expected overlay IDs against the 15 overlay inputs at e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c.
    Traced the two validator paths in the pinned code.
  target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
  evidence_ids:
  - archive-1
evidence:
- evidence_id: archive-1
  kind: prior_review
  reference: reviews/structured/20261115T041700Z-cycle12-stage4-corpus-record-review/review.yaml
  locator: checks.validate-strict, checks.causal-graph-overlay-roundtrip-tests, raw-source-inventories,
    corpus-review-coverage-and-identity and causal-graphs-uniprot-and-mechanism-completeness
  accessed_at: '2027-01-02T09:59:16.073024Z'
  support: supports
  summary: Archived partial review, verdict needs_curation. Read this passage with
    the correction below.
  snapshot_sha256: 1e2b8c431cf89d2f8d062cd9b9f2dd96839618a36134b40fa8afd38be6a8ef0c
- evidence_id: inventory
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/scripts/corpus_review_inventory.py#L541-L578
  locator: scripts/corpus_review_inventory.py at the Stage 4 source revision
  summary: The ordinary census compares inventory and path sets.
  support: supports
  accessed_at: '2027-01-02T09:59:16.072895Z'
- evidence_id: strict
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/scripts/validate_strict.py#L42-L100
  locator: scripts/validate_strict.py at the Stage 4 source revision
  summary: validate_batch uses validate_one and the closed JSON Schema plugin. It
    does not invoke the seeder or read the protein catalog.
  support: supports
  accessed_at: '2027-01-02T09:59:16.072909Z'
- evidence_id: overlay-test
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/tests/test_causal_graph_overlays.py#L875-L901
  locator: tests/test_causal_graph_overlays.py at the Stage 4 source revision
  summary: The committed-overlay test calls load_causal_graphs and checks the exact
    set of graph and event IDs.
  support: supports
  accessed_at: '2027-01-02T09:59:16.072913Z'
- evidence_id: loader
  kind: record_content
  reference: https://github.com/CultureBotAI/TaxonMech/blob/e287c7784ed6fe8b6ce85ad6ce26f24f4ebf502c/src/taxonmech/seed.py#L1076-L1089
  locator: src/taxonmech/seed.py at the Stage 4 source revision
  summary: The overlay loader separately calls validate_causal_graph_structure, validate_causal_graph_events,
    load_uniprot_proteins when available and validate_causal_graph_proteins.
  support: supports
  accessed_at: '2027-01-02T09:59:16.072936Z'
assessments:
- assessment_id: correction-1
  topic: Cycle 12 Stage 4
  area: scope
  outcome: supported
  summary: The recorded strict command checked 27 documents against the closed LinkML
    JSON Schema. The review describes inspection of the same exemplars. Their TaxIDs
    were 562, 83333, 511145, 1423, 224308, 287, 208964, 2940590, 3121604, 1435036,
    209650, 206, 33952, 2190, 243232, 2287, 4932, 5207, 235443, 40410, 283643, 1859096,
    294750, 5755, 155900, 408170, 32644. This does not certify agreement of every
    field with NCBI. The separate overlay suite reported 20 passing tests. Its committed-overlay
    test loaded 15 overlays for TaxIDs 1423, 1859096, 208964, 2190, 224308, 235443,
    243232, 283643, 287, 294750, 40410, 511145, 5207, 562, 83333. The loader checks
    graph structure, event chronology and protein data, using the local UniProt table
    when present. The other 12 schema examples have no semantic result from this test.
  target_ids:
  - review:20261115T041700Z-cycle12-stage4-corpus-record-review
  evidence_ids:
  - archive-1
  - inventory
  - strict
  - overlay-test
  - loader
findings: []
actions: []
limitations:
- No full taxonomic field comparison, live UniProt query or corpus regeneration was
  attempted. The historical command results are attributed to the archived review.
- Only the stated reporting scope was examined. Literature support was not reassessed.
  The original verdicts, completion states and finding dispositions stand.
related_reviews:
- repository: CultureBotAI/TaxonMech
  review_id: 20261115T041700Z-cycle12-stage4-corpus-record-review
  relationship: Corrects the scope of the census and validation checks only. All original
    scientific judgments, findings, verdicts and completion states stand.
links:
- https://github.com/CultureBotAI/TaxonMech/issues/291
- https://github.com/CultureBotAI/TaxonMech/issues/305
tags:
- correction
- provenance
```
