# Where the root ancestor came from (#296)

- Review: 20270102T095729Z-lineage-root-source
- Repository: CultureBotAI/TaxonMech
- Started UTC: 2027-01-02T09:57:29.058689Z
- Finished UTC: 2027-01-02T09:57:29.254293Z
- Reviewer: Codex (not_applicable)
- Completion: completed
- Verdict: not_assessed
- Scientific review: false

## Summary

The pinned taxonomy supports all 89 carried ancestors across ten records. Issue #296 reports 79 entries in the archived EFetch LineageEx lists. Each record adds the same pinned-only root.

## Scope And Provenance

Correct the attribution of carried ancestors in the named review files and their rendered copies.

Selection: Review passages identified by #296.
Coverage: full; 10 reviewed / 10 in the declared population.
Source: working_tree at Git base cc20777066b11ca99827c4aa616a99cbcb8eada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| review:20261020T073013Z-anme_2_cluster_archaeon | reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml # review_id=20261020T073013Z-anme_2_cluster_archaeon | snapshot_row | ANME-2 cluster archaeon |
| review:20261020T073026Z-archaeal_str_vp183 | reviews/structured/20261020T073026Z-archaeal_str_vp183/review.yaml # review_id=20261020T073026Z-archaeal_str_vp183 | snapshot_row | archaeal str. vp183 |
| review:20261020T073043Z-archaeal_str_vp21 | reviews/structured/20261020T073043Z-archaeal_str_vp21/review.yaml # review_id=20261020T073043Z-archaeal_str_vp21 | snapshot_row | archaeal str. vp21 |
| review:20261020T073056Z-archaebacterial_symbiont_rs406 | reviews/structured/20261020T073056Z-archaebacterial_symbiont_rs406/review.yaml # review_id=20261020T073056Z-archaebacterial_symbiont_rs406 | snapshot_row | archaebacterial symbiont RS406 |
| review:20261020T073109Z-archaeoglobaceae_archaeon | reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml # review_id=20261020T073109Z-archaeoglobaceae_archaeon | snapshot_row | Archaeoglobaceae archaeon |
| review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597 | reviews/structured/20261020T073123Z-archaeoglobaceae_archaeon_ef444597/review.yaml # review_id=20261020T073123Z-archaeoglobaceae_archaeon_ef444597 | snapshot_row | Archaeoglobaceae archaeon EF444597 |
| review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture | reviews/structured/20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture/review.yaml # review_id=20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture | snapshot_row | Archaeoglobaceae archaeon enrichment culture |
| review:20261020T073153Z-archaeoglobaceae_archaeon_sr50 | reviews/structured/20261020T073153Z-archaeoglobaceae_archaeon_sr50/review.yaml # review_id=20261020T073153Z-archaeoglobaceae_archaeon_sr50 | snapshot_row | Archaeoglobaceae archaeon SR50 |
| review:20261020T073207Z-archaeoglobales_archaeon | reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml # review_id=20261020T073207Z-archaeoglobales_archaeon | snapshot_row | Archaeoglobales archaeon |
| review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43 | reviews/structured/20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43/review.yaml # review_id=20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43 | snapshot_row | Archaeoglobales archaeon enrichment culture clone B11-A-43 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare the archived statements with their supporting evidence | passed | True | review:20261020T073013Z-anme_2_cluster_archaeon, review:20261020T073026Z-archaeal_str_vp183, review:20261020T073043Z-archaeal_str_vp21, review:20261020T073056Z-archaebacterial_symbiont_rs406, review:20261020T073109Z-archaeoglobaceae_archaeon, review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597, review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture, review:20261020T073153Z-archaeoglobaceae_archaeon_sr50, review:20261020T073207Z-archaeoglobales_archaeon, review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43 | Compared ID, label and rank for all 89 carried entries in the ten records against data/raw/ncbitaxon_taxa.tsv at 9b5a8fff5185b38dc5c77bb35235152c81ea7765. Each record includes root exactly once. The number shared with EFetch comes from the archived comparison reported in #296. |
| Replay the archived EFetch response | unavailable | False | review:20261020T073013Z-anme_2_cluster_archaeon, review:20261020T073026Z-archaeal_str_vp183, review:20261020T073043Z-archaeal_str_vp21, review:20261020T073056Z-archaebacterial_symbiont_rs406, review:20261020T073109Z-archaeoglobaceae_archaeon, review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597, review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture, review:20261020T073153Z-archaeoglobaceae_archaeon_sr50, review:20261020T073207Z-archaeoglobales_archaeon, review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43 | No local capture matched the ncbi-live digest. No new request was made. |

## Scientific And Domain Assessments

### ANME-2 cluster archaeon

identity: supported. Targets: review:20261020T073013Z-anme_2_cluster_archaeon.

NCBITaxon:2056317 carries 10 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 9 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### archaeal str. vp183

identity: supported. Targets: review:20261020T073026Z-archaeal_str_vp183.

NCBITaxon:114585 carries 9 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### archaeal str. vp21

identity: supported. Targets: review:20261020T073043Z-archaeal_str_vp21.

NCBITaxon:114587 carries 9 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### archaebacterial symbiont RS406

identity: supported. Targets: review:20261020T073056Z-archaebacterial_symbiont_rs406.

NCBITaxon:89612 carries 9 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### Archaeoglobaceae archaeon

identity: supported. Targets: review:20261020T073109Z-archaeoglobaceae_archaeon.

NCBITaxon:2511821 carries 9 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### Archaeoglobaceae archaeon EF444597

identity: supported. Targets: review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597.

NCBITaxon:3694343 carries 9 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### Archaeoglobaceae archaeon enrichment culture

identity: supported. Targets: review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture.

NCBITaxon:1748309 carries 9 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### Archaeoglobaceae archaeon SR50

identity: supported. Targets: review:20261020T073153Z-archaeoglobaceae_archaeon_sr50.

NCBITaxon:3693671 carries 9 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### Archaeoglobales archaeon

identity: supported. Targets: review:20261020T073207Z-archaeoglobales_archaeon.

NCBITaxon:2250258 carries 8 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 7 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

### Archaeoglobales archaeon enrichment culture clone B11-A-43

identity: supported. Targets: review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43.

NCBITaxon:1111783 carries 8 ancestors in the pinned taxonomy. The archived EFetch comparison reported in #296 covers 7 non-root entries in LineageEx. Only the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| archive-1 | reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived partial review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-2 | reviews/structured/20261020T073026Z-archaeal_str_vp183/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-3 | reviews/structured/20261020T073043Z-archaeal_str_vp21/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-4 | reviews/structured/20261020T073056Z-archaebacterial_symbiont_rs406/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-5 | reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-6 | reviews/structured/20261020T073123Z-archaeoglobaceae_archaeon_ef444597/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-7 | reviews/structured/20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-8 | reviews/structured/20261020T073153Z-archaeoglobaceae_archaeon_sr50/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-9 | reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived partial review, verdict pass_with_limitations. Read this passage with the correction below. |
| archive-10 | reviews/structured/20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43/review.yaml; checks.identity-authority and assessments.identity, including repeated lineage claims | supports | Archived completed review, verdict pass_with_limitations. Read this passage with the correction below. |
| lineage-comparison | https://github.com/CultureBotAI/TaxonMech/issues/296; Ten LineageEx lists for the response identified in ncbi-live | supports | The issue identifies the archived XML by SHA-256 15775a383914c1d85f1618eb5ca1a3ded35e6cd8098f9fa0679b4816c4dc3558 and reports that each list omits root. |

## Limits And Additional Notes

- The archived XML could not be located locally. The EFetch totals are attributed to the comparison in #296 and were not independently remeasured.
- The offline search included hidden and ignored files in the local TaxonMech work areas and archive, including local/publication-0014-0051, and named candidates in the bundle and claw folders. It excluded object stores, environments, generated sites, catalogs and native taxon directories. It cannot establish what was stored elsewhere.
- Only the stated reporting scope was examined. Literature support was not reassessed. The original verdicts, completion states and finding dispositions stand.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T095729Z-lineage-root-source
kind: batch
repository: CultureBotAI/TaxonMech
title: Where the root ancestor came from (#296)
started_at: '2027-01-02T09:57:29.058689Z'
finished_at: '2027-01-02T09:57:29.254293Z'
reviewer:
  identity: Codex
  kind: agent
  independence: not_applicable
  independence_basis: Documentary correction only. No independent scientific assessment.
skill: TaxonMech structured review corrections (docs/record-reviews.md)
completion: completed
verdict: not_assessed
scientific_review: false
summary: 'The pinned taxonomy supports all 89 carried ancestors across ten records.
  Issue #296 reports 79 entries in the archived EFetch LineageEx lists. Each record
  adds the same pinned-only root.'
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
  - path: reviews/structured/20261020T073026Z-archaeal_str_vp183/review.md
    sha256: 7b47ff517c0ee902c99a0227098161c55222cc84696a2109421c48504f1ceb1f
    role: context
  - path: reviews/structured/20261020T073026Z-archaeal_str_vp183/review.yaml
    sha256: 92b93d488d60e0a49e932fbfc54ac9ef45f3b4cb98662e4a969a734e0981ed55
    role: target
  - path: reviews/structured/20261020T073043Z-archaeal_str_vp21/review.md
    sha256: 669a696b90080c5d22484f61172d15703eb5c7436d7a274f2a96b83f484e7e9a
    role: context
  - path: reviews/structured/20261020T073043Z-archaeal_str_vp21/review.yaml
    sha256: e65571a948c31837f5d021a55829654af37c3d74f1ca4734fab6532aeedede1e
    role: target
  - path: reviews/structured/20261020T073056Z-archaebacterial_symbiont_rs406/review.md
    sha256: d07ed813af083e17859b3e4f169d85a1ba346f9636ef22cc4c22ce7f0d79772a
    role: context
  - path: reviews/structured/20261020T073056Z-archaebacterial_symbiont_rs406/review.yaml
    sha256: 9ac00bf60174c58eb80fee6f221b754121b2d91be1acb2344dced505727600b9
    role: target
  - path: reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.md
    sha256: 6fa6bc23126a935905710a6b779aa97e499887282b131adb6f5e25692a21246e
    role: context
  - path: reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml
    sha256: b6f18fe0958e3cb2b4489e437871f1d467f5d40b3d6b4aa5f4af785ede53f869
    role: target
  - path: reviews/structured/20261020T073123Z-archaeoglobaceae_archaeon_ef444597/review.md
    sha256: c4b08c173251f023dc3fb0924e8995f2c0fa9bbea2ad938ed6f40762de68bb88
    role: context
  - path: reviews/structured/20261020T073123Z-archaeoglobaceae_archaeon_ef444597/review.yaml
    sha256: 2b85d22b4b7e5187c2cffbb7c29dc1d2c222a81ec06b56720029c13b2ee99460
    role: target
  - path: reviews/structured/20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture/review.md
    sha256: 9c1d5daf99431067de16e7c72363fda7d8a7edf3db029f82dc63e31b76c3698b
    role: context
  - path: reviews/structured/20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture/review.yaml
    sha256: 5f4ff6cc6adaa6bead2b6ba353699d3d5ebf2ec9b48aef280ef5b5abf117a849
    role: target
  - path: reviews/structured/20261020T073153Z-archaeoglobaceae_archaeon_sr50/review.md
    sha256: 882996015f67daa38f15e83292a5167ec523a137c4226c20c3cd45776773c4ff
    role: context
  - path: reviews/structured/20261020T073153Z-archaeoglobaceae_archaeon_sr50/review.yaml
    sha256: f1119d05f22e22d5acaa5be94e97d8305ccf6ae6c3e30ee9f6fe6b5d67d9e09a
    role: target
  - path: reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.md
    sha256: 5344675434882106cdc28aab9d6e49efcfcdb13a448179fdbd03176264f4d584
    role: context
  - path: reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml
    sha256: 286ae0bced6eba8fcd8e47486d243c82af1db5906716fc2dd6a0b238fcd2357b
    role: target
  - path: reviews/structured/20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43/review.md
    sha256: 2a331180c8b99b720f468f43dac712a67657c268ee3cf8e840f0c2fc85b0d981
    role: context
  - path: reviews/structured/20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43/review.yaml
    sha256: 727f98576ef240f46e20fdb030054fea5a77f7a5dc3f55ef6974446e4c722cec
    role: target
scope:
  description: Correct the attribution of carried ancestors in the named review files
    and their rendered copies.
  selection: 'Review passages identified by #296.'
  coverage: full
  population_size: 10
  reviewed_target_ids:
  - review:20261020T073013Z-anme_2_cluster_archaeon
  - review:20261020T073026Z-archaeal_str_vp183
  - review:20261020T073043Z-archaeal_str_vp21
  - review:20261020T073056Z-archaebacterial_symbiont_rs406
  - review:20261020T073109Z-archaeoglobaceae_archaeon
  - review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597
  - review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture
  - review:20261020T073153Z-archaeoglobaceae_archaeon_sr50
  - review:20261020T073207Z-archaeoglobales_archaeon
  - review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43
targets:
- target_id: review:20261020T073013Z-anme_2_cluster_archaeon
  path: reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml
  selector: review_id=20261020T073013Z-anme_2_cluster_archaeon
  label: ANME-2 cluster archaeon
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T073026Z-archaeal_str_vp183
  path: reviews/structured/20261020T073026Z-archaeal_str_vp183/review.yaml
  selector: review_id=20261020T073026Z-archaeal_str_vp183
  label: archaeal str. vp183
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T073043Z-archaeal_str_vp21
  path: reviews/structured/20261020T073043Z-archaeal_str_vp21/review.yaml
  selector: review_id=20261020T073043Z-archaeal_str_vp21
  label: archaeal str. vp21
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T073056Z-archaebacterial_symbiont_rs406
  path: reviews/structured/20261020T073056Z-archaebacterial_symbiont_rs406/review.yaml
  selector: review_id=20261020T073056Z-archaebacterial_symbiont_rs406
  label: archaebacterial symbiont RS406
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
- target_id: review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597
  path: reviews/structured/20261020T073123Z-archaeoglobaceae_archaeon_ef444597/review.yaml
  selector: review_id=20261020T073123Z-archaeoglobaceae_archaeon_ef444597
  label: Archaeoglobaceae archaeon EF444597
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture
  path: reviews/structured/20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture/review.yaml
  selector: review_id=20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture
  label: Archaeoglobaceae archaeon enrichment culture
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
- target_id: review:20261020T073153Z-archaeoglobaceae_archaeon_sr50
  path: reviews/structured/20261020T073153Z-archaeoglobaceae_archaeon_sr50/review.yaml
  selector: review_id=20261020T073153Z-archaeoglobaceae_archaeon_sr50
  label: Archaeoglobaceae archaeon SR50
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
- target_id: review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43
  path: reviews/structured/20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43/review.yaml
  selector: review_id=20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43
  label: Archaeoglobales archaeon enrichment culture clone B11-A-43
  kind: snapshot_row
  ownership_note: The named archived review owns the statement. This dated correction
    concerns its reporting only.
checks:
- check_id: compare
  name: Compare the archived statements with their supporting evidence
  required: true
  status: passed
  summary: 'Compared ID, label and rank for all 89 carried entries in the ten records
    against data/raw/ncbitaxon_taxa.tsv at 9b5a8fff5185b38dc5c77bb35235152c81ea7765.
    Each record includes root exactly once. The number shared with EFetch comes from
    the archived comparison reported in #296.'
  target_ids:
  - review:20261020T073013Z-anme_2_cluster_archaeon
  - review:20261020T073026Z-archaeal_str_vp183
  - review:20261020T073043Z-archaeal_str_vp21
  - review:20261020T073056Z-archaebacterial_symbiont_rs406
  - review:20261020T073109Z-archaeoglobaceae_archaeon
  - review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597
  - review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture
  - review:20261020T073153Z-archaeoglobaceae_archaeon_sr50
  - review:20261020T073207Z-archaeoglobales_archaeon
  - review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43
  evidence_ids:
  - archive-1
  - archive-2
  - archive-3
  - archive-4
  - archive-5
  - archive-6
  - archive-7
  - archive-8
  - archive-9
  - archive-10
- check_id: xml
  name: Replay the archived EFetch response
  status: unavailable
  required: false
  summary: No local capture matched the ncbi-live digest. No new request was made.
  target_ids:
  - review:20261020T073013Z-anme_2_cluster_archaeon
  - review:20261020T073026Z-archaeal_str_vp183
  - review:20261020T073043Z-archaeal_str_vp21
  - review:20261020T073056Z-archaebacterial_symbiont_rs406
  - review:20261020T073109Z-archaeoglobaceae_archaeon
  - review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597
  - review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture
  - review:20261020T073153Z-archaeoglobaceae_archaeon_sr50
  - review:20261020T073207Z-archaeoglobales_archaeon
  - review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43
  evidence_ids:
  - archive-1
  - archive-2
  - archive-3
  - archive-4
  - archive-5
  - archive-6
  - archive-7
  - archive-8
  - archive-9
  - archive-10
evidence:
- evidence_id: archive-1
  kind: prior_review
  reference: reviews/structured/20261020T073013Z-anme_2_cluster_archaeon/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.177807Z'
  support: supports
  summary: Archived partial review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 6320c2bef48661d73524b8b5b7497e58b0b812586559da7e196fa891cbd36d61
- evidence_id: archive-2
  kind: prior_review
  reference: reviews/structured/20261020T073026Z-archaeal_str_vp183/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.177899Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 92b93d488d60e0a49e932fbfc54ac9ef45f3b4cb98662e4a969a734e0981ed55
- evidence_id: archive-3
  kind: prior_review
  reference: reviews/structured/20261020T073043Z-archaeal_str_vp21/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.177944Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: e65571a948c31837f5d021a55829654af37c3d74f1ca4734fab6532aeedede1e
- evidence_id: archive-4
  kind: prior_review
  reference: reviews/structured/20261020T073056Z-archaebacterial_symbiont_rs406/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.177995Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 9ac00bf60174c58eb80fee6f221b754121b2d91be1acb2344dced505727600b9
- evidence_id: archive-5
  kind: prior_review
  reference: reviews/structured/20261020T073109Z-archaeoglobaceae_archaeon/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.178047Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: b6f18fe0958e3cb2b4489e437871f1d467f5d40b3d6b4aa5f4af785ede53f869
- evidence_id: archive-6
  kind: prior_review
  reference: reviews/structured/20261020T073123Z-archaeoglobaceae_archaeon_ef444597/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.178198Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 2b85d22b4b7e5187c2cffbb7c29dc1d2c222a81ec06b56720029c13b2ee99460
- evidence_id: archive-7
  kind: prior_review
  reference: reviews/structured/20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.178239Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 5f4ff6cc6adaa6bead2b6ba353699d3d5ebf2ec9b48aef280ef5b5abf117a849
- evidence_id: archive-8
  kind: prior_review
  reference: reviews/structured/20261020T073153Z-archaeoglobaceae_archaeon_sr50/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.178279Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: f1119d05f22e22d5acaa5be94e97d8305ccf6ae6c3e30ee9f6fe6b5d67d9e09a
- evidence_id: archive-9
  kind: prior_review
  reference: reviews/structured/20261020T073207Z-archaeoglobales_archaeon/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.178318Z'
  support: supports
  summary: Archived partial review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 286ae0bced6eba8fcd8e47486d243c82af1db5906716fc2dd6a0b238fcd2357b
- evidence_id: archive-10
  kind: prior_review
  reference: reviews/structured/20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43/review.yaml
  locator: checks.identity-authority and assessments.identity, including repeated
    lineage claims
  accessed_at: '2027-01-02T09:57:29.178376Z'
  support: supports
  summary: Archived completed review, verdict pass_with_limitations. Read this passage
    with the correction below.
  snapshot_sha256: 727f98576ef240f46e20fdb030054fea5a77f7a5dc3f55ef6974446e4c722cec
- evidence_id: lineage-comparison
  kind: prior_review
  reference: https://github.com/CultureBotAI/TaxonMech/issues/296
  locator: Ten LineageEx lists for the response identified in ncbi-live
  summary: The issue identifies the archived XML by SHA-256 15775a383914c1d85f1618eb5ca1a3ded35e6cd8098f9fa0679b4816c4dc3558
    and reports that each list omits root.
  support: supports
  accessed_at: '2027-01-02T09:57:29.177760Z'
assessments:
- assessment_id: correction-1
  topic: ANME-2 cluster archaeon
  area: identity
  outcome: supported
  summary: 'NCBITaxon:2056317 carries 10 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 9 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073013Z-anme_2_cluster_archaeon
  evidence_ids:
  - archive-1
  - lineage-comparison
- assessment_id: correction-2
  topic: archaeal str. vp183
  area: identity
  outcome: supported
  summary: 'NCBITaxon:114585 carries 9 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073026Z-archaeal_str_vp183
  evidence_ids:
  - archive-2
  - lineage-comparison
- assessment_id: correction-3
  topic: archaeal str. vp21
  area: identity
  outcome: supported
  summary: 'NCBITaxon:114587 carries 9 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073043Z-archaeal_str_vp21
  evidence_ids:
  - archive-3
  - lineage-comparison
- assessment_id: correction-4
  topic: archaebacterial symbiont RS406
  area: identity
  outcome: supported
  summary: 'NCBITaxon:89612 carries 9 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073056Z-archaebacterial_symbiont_rs406
  evidence_ids:
  - archive-4
  - lineage-comparison
- assessment_id: correction-5
  topic: Archaeoglobaceae archaeon
  area: identity
  outcome: supported
  summary: 'NCBITaxon:2511821 carries 9 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073109Z-archaeoglobaceae_archaeon
  evidence_ids:
  - archive-5
  - lineage-comparison
- assessment_id: correction-6
  topic: Archaeoglobaceae archaeon EF444597
  area: identity
  outcome: supported
  summary: 'NCBITaxon:3694343 carries 9 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073123Z-archaeoglobaceae_archaeon_ef444597
  evidence_ids:
  - archive-6
  - lineage-comparison
- assessment_id: correction-7
  topic: Archaeoglobaceae archaeon enrichment culture
  area: identity
  outcome: supported
  summary: 'NCBITaxon:1748309 carries 9 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture
  evidence_ids:
  - archive-7
  - lineage-comparison
- assessment_id: correction-8
  topic: Archaeoglobaceae archaeon SR50
  area: identity
  outcome: supported
  summary: 'NCBITaxon:3693671 carries 9 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 8 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073153Z-archaeoglobaceae_archaeon_sr50
  evidence_ids:
  - archive-8
  - lineage-comparison
- assessment_id: correction-9
  topic: Archaeoglobales archaeon
  area: identity
  outcome: supported
  summary: 'NCBITaxon:2250258 carries 8 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 7 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073207Z-archaeoglobales_archaeon
  evidence_ids:
  - archive-9
  - lineage-comparison
- assessment_id: correction-10
  topic: Archaeoglobales archaeon enrichment culture clone B11-A-43
  area: identity
  outcome: supported
  summary: 'NCBITaxon:1111783 carries 8 ancestors in the pinned taxonomy. The archived
    EFetch comparison reported in #296 covers 7 non-root entries in LineageEx. Only
    the pinned taxonomy supports the additional NCBITaxon:1 (root, NO_RANK).'
  target_ids:
  - review:20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43
  evidence_ids:
  - archive-10
  - lineage-comparison
findings: []
actions: []
limitations:
- 'The archived XML could not be located locally. The EFetch totals are attributed
  to the comparison in #296 and were not independently remeasured.'
- The offline search included hidden and ignored files in the local TaxonMech work
  areas and archive, including local/publication-0014-0051, and named candidates in
  the bundle and claw folders. It excluded object stores, environments, generated
  sites, catalogs and native taxon directories. It cannot establish what was stored
  elsewhere.
- Only the stated reporting scope was examined. Literature support was not reassessed.
  The original verdicts, completion states and finding dispositions stand.
related_reviews:
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073013Z-anme_2_cluster_archaeon
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073026Z-archaeal_str_vp183
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073043Z-archaeal_str_vp21
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073056Z-archaebacterial_symbiont_rs406
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073109Z-archaeoglobaceae_archaeon
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073123Z-archaeoglobaceae_archaeon_ef444597
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073135Z-archaeoglobaceae_archaeon_enrichment_culture
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073153Z-archaeoglobaceae_archaeon_sr50
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073207Z-archaeoglobales_archaeon
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
- repository: CultureBotAI/TaxonMech
  review_id: 20261020T073230Z-archaeoglobales_archaeon_enrichment_culture_clone_b11_a_43
  relationship: Corrects the attribution of carried ancestors only. All original scientific
    judgments, findings, verdicts and completion states stand.
links:
- https://github.com/CultureBotAI/TaxonMech/issues/296
tags:
- correction
- provenance
```
