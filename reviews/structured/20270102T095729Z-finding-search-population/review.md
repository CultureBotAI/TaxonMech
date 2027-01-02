# Limits of the three finding-key searches (#298)

- Review: 20270102T095729Z-finding-search-population
- Repository: CultureBotAI/TaxonMech
- Started UTC: 2027-01-02T09:57:29.058689Z
- Finished UTC: 2027-01-02T09:57:29.824338Z
- Reviewer: Codex (not_applicable)
- Completion: completed
- Verdict: not_assessed
- Scientific review: false

## Summary

The historical deduplication search is unreplayable. The finding keys survive, but the list of files and their versions does not accompany the receipts.

## Scope And Provenance

Correct the scope of three searches for prior findings in the named review files and their rendered copies.

Selection: Review passages identified by #298.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: working_tree at Git base cc20777066b11ca99827c4aa616a99cbcb8eada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| review:20261020T073013Z-anme_2_cluster_archaeon | reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml # review_id=20261020T073013Z-anme_2_cluster_archaeon | snapshot_row | ANME-2 cluster archaeon |
| review:20261020T073109Z-archaeoglobaceae_archaeon | reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml # review_id=20261020T073109Z-archaeoglobaceae_archaeon | snapshot_row | Archaeoglobaceae archaeon |
| review:20261020T073207Z-archaeoglobales_archaeon | reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml # review_id=20261020T073207Z-archaeoglobales_archaeon | snapshot_row | Archaeoglobales archaeon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare the archived statements with their supporting evidence | passed | True | review:20261020T073013Z-anme_2_cluster_archaeon, review:20261020T073109Z-archaeoglobaceae_archaeon, review:20261020T073207Z-archaeoglobales_archaeon | Read all three finding-deduplication locators. Each lists a key, an empty match list and a file count. The shared digest cannot identify the searched worktrees, revisions or bytes of hidden and ignored files. |
| Replay the reported searches | unavailable | False | review:20261020T073013Z-anme_2_cluster_archaeon, review:20261020T073109Z-archaeoglobaceae_archaeon, review:20261020T073207Z-archaeoglobales_archaeon | The historical worktree inventory, including paths and per-file versions or digests, is unavailable. |

## Scientific And Domain Assessments

### ANME-2 cluster archaeon

scope: supported. Targets: review:20261020T073013Z-anme_2_cluster_archaeon.

The zero reported for gtdb-broadmatch-note-other-taxa-2056317 applies only to an unidentified historical set of 576 review.yaml files. The search cannot be repeated from this archive and does not establish uniqueness.

### Archaeoglobaceae archaeon

scope: supported. Targets: review:20261020T073109Z-archaeoglobaceae_archaeon.

The zero reported for gtdb-broadmatch-note-other-taxa-2511821 applies only to an unidentified historical set of 576 review.yaml files. The search cannot be repeated from this archive and does not establish uniqueness.

### Archaeoglobales archaeon

scope: supported. Targets: review:20261020T073207Z-archaeoglobales_archaeon.

The zero reported for gtdb-broadmatch-note-other-taxa-2250258 applies only to an unidentified historical set of 576 review.yaml files. The search cannot be repeated from this archive and does not establish uniqueness.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| archive-1 | reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml; evidence.finding-deduplication and references to the same search | supports | Archived partial review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-2 | reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml; evidence.finding-deduplication and references to the same search | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-3 | reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml; evidence.finding-deduplication and references to the same search | supports | Archived partial review, verdict pass_with_limitations. Read this passage with the correction below. |

## Limits And Additional Notes

- The offline search included hidden and ignored files in the local TaxonMech work areas and archive, including local/publication-0014-0051, and named candidates in the bundle and claw folders. It excluded object stores, environments, generated sites, catalogs and native taxon directories. It cannot establish what was stored elsewhere.
- The 576-file inventory is missing. A search of the current checkout would answer a different question. The underlying wording finding remains separate under #119.
- Only the stated reporting scope was examined. Literature support was not reassessed. The original verdicts, completion states and finding dispositions stand.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T095729Z-finding-search-population
kind: batch
repository: CultureBotAI/TaxonMech
title: Limits of the three finding-key searches (#298)
started_at: '2027-01-02T09:57:29.058689Z'
finished_at: '2027-01-02T09:57:29.824338Z'
reviewer:
  identity: Codex
  kind: agent
  independence: not_applicable
  independence_basis: Documentary correction only. No independent scientific assessment.
skill: TaxonMech structured review corrections (docs/record-reviews.md)
completion: completed
verdict: not_assessed
scientific_review: false
summary: The historical deduplication search is unreplayable. The finding keys survive,
  but the list of files and their versions does not accompany the receipts.
source:
  git_revision: cc20777066b11ca99827c4aa616a99cbcb8eada7
  state: working_tree
  inputs:
  - path: reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.md
    sha256: 75d6cd8cee478206832aebf4140aa69764348d8eab6900d2b406f16f6782a831
    role: context
  - path: reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml
    sha256: 6320c2bef48661d73524b8b5b7497e58b0b812586559da7e196fa891cbd36d61
    role: target
  - path: reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.md
    sha256: 6fa6bc23126a935905710a6b779aa97e499887282b131adb6f5e25692a21246e
    role: context
  - path: reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml
    sha256: b6f18fe0958e3cb2b4489e437871f1d467f5d40b3d6b4aa5f4af785ede53f869
    role: target
  - path: reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.md
    sha256: 5344675434882106cdc28aab9d6e49efcfcdb13a448179fdbd03176264f4d584
    role: context
  - path: reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml
    sha256: 286ae0bced6eba8fcd8e47486d243c82af1db5906716fc2dd6a0b238fcd2357b
    role: target
scope:
  description: Correct the scope of three searches for prior findings in the named
    review files and their rendered copies.
  selection: 'Review passages identified by #298.'
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - review:20261020T073013Z-anme_2_cluster_archaeon
  - review:20261020T073109Z-archaeoglobaceae_archaeon
  - review:20261020T073207Z-archaeoglobales_archaeon
targets:
- target_id: review:20261020T073013Z-anme_2_cluster_archaeon
  path: reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml
  selector: review_id=20261020T073013Z-anme_2_cluster_archaeon
  label: ANME-2 cluster archaeon
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T073109Z-archaeoglobaceae_archaeon
  path: reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml
  selector: review_id=20261020T073109Z-archaeoglobaceae_archaeon
  label: Archaeoglobaceae archaeon
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T073207Z-archaeoglobales_archaeon
  path: reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml
  selector: review_id=20261020T073207Z-archaeoglobales_archaeon
  label: Archaeoglobales archaeon
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
checks:
- check_id: compare
  name: Compare the archived statements with their supporting evidence
  required: true
  status: passed
  summary: Read all three finding-deduplication locators. Each lists a key, an empty
    match list and a file count. The shared digest cannot identify the searched worktrees,
    revisions or bytes of hidden and ignored files.
  target_ids:
  - review:20261020T073013Z-anme_2_cluster_archaeon
  - review:20261020T073109Z-archaeoglobaceae_archaeon
  - review:20261020T073207Z-archaeoglobales_archaeon
  evidence_ids:
  - archive-1
  - archive-2
  - archive-3
- check_id: population
  name: Replay the reported searches
  status: unavailable
  required: false
  summary: The historical worktree inventory, including paths and per-file versions
    or digests, is unavailable.
  target_ids:
  - review:20261020T073013Z-anme_2_cluster_archaeon
  - review:20261020T073109Z-archaeoglobaceae_archaeon
  - review:20261020T073207Z-archaeoglobales_archaeon
  evidence_ids:
  - archive-1
  - archive-2
  - archive-3
evidence:
- evidence_id: archive-1
  kind: prior_review
  reference: reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml
  locator: evidence.finding-deduplication and references to the same search
  accessed_at: '2027-01-02T09:57:29.754370Z'
  support: supports
  summary: Archived partial review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 6320c2bef48661d73524b8b5b7497e58b0b812586559da7e196fa891cbd36d61
- evidence_id: archive-2
  kind: prior_review
  reference: reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml
  locator: evidence.finding-deduplication and references to the same search
  accessed_at: '2027-01-02T09:57:29.754463Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: b6f18fe0958e3cb2b4489e437871f1d467f5d40b3d6b4aa5f4af785ede53f869
- evidence_id: archive-3
  kind: prior_review
  reference: reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml
  locator: evidence.finding-deduplication and references to the same search
  accessed_at: '2027-01-02T09:57:29.754645Z'
  support: supports
  summary: Archived partial review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 286ae0bced6eba8fcd8e47486d243c82af1db5906716fc2dd6a0b238fcd2357b
assessments:
- assessment_id: correction-1
  topic: ANME-2 cluster archaeon
  area: scope
  outcome: supported
  summary: The zero reported for gtdb-broadmatch-note-other-taxa-2056317 applies only
    to an unidentified historical set of 576 review.yaml files. The search cannot
    be repeated from this archive and does not establish uniqueness.
  target_ids:
  - review:20261020T073013Z-anme_2_cluster_archaeon
  evidence_ids:
  - archive-1
- assessment_id: correction-2
  topic: Archaeoglobaceae archaeon
  area: scope
  outcome: supported
  summary: The zero reported for gtdb-broadmatch-note-other-taxa-2511821 applies only
    to an unidentified historical set of 576 review.yaml files. The search cannot
    be repeated from this archive and does not establish uniqueness.
  target_ids:
  - review:20261020T073109Z-archaeoglobaceae_archaeon
  evidence_ids:
  - archive-2
- assessment_id: correction-3
  topic: Archaeoglobales archaeon
  area: scope
  outcome: supported
  summary: The zero reported for gtdb-broadmatch-note-other-taxa-2250258 applies only
    to an unidentified historical set of 576 review.yaml files. The search cannot
    be repeated from this archive and does not establish uniqueness.
  target_ids:
  - review:20261020T073207Z-archaeoglobales_archaeon
  evidence_ids:
  - archive-3
findings: []
actions: []
limitations:
- The offline search included hidden and ignored files in the local TaxonMech work
  areas and archive, including local/publication-0014-0051, and named candidates in
  the bundle and claw folders. It excluded object stores, environments, generated
  sites, catalogs and native taxon directories. It cannot establish what was stored
  elsewhere.
- 'The 576-file inventory is missing. A search of the current checkout would answer
  a different question. The underlying wording finding remains separate under #119.'
- Only the stated reporting scope was examined. Literature support was not reassessed.
  The original verdicts, completion states and finding dispositions stand.
related_reviews:
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073013Z-anme_2_cluster_archaeon
  relationship: Corrects the scope of three searches for prior findings only. All
    original scientific judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073109Z-archaeoglobaceae_archaeon
  relationship: Corrects the scope of three searches for prior findings only. All
    original scientific judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073207Z-archaeoglobales_archaeon
  relationship: Corrects the scope of three searches for prior findings only. All
    original scientific judgments, findings, verdicts and completion states stand.
links:
- https://github.com/CultureBotAI/TaxonMech/issues/298
tags:
- correction
- provenance
```
