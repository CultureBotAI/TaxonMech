"""Full-corpus review coverage is an auditable inventory, not a blanket scientific pass."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest
import yaml

from scripts import corpus_review_inventory as cri

Dumper = getattr(yaml, "CSafeDumper", yaml.SafeDumper)


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@pytest.fixture
def sample_repo(tmp_path: Path) -> Path:
    (tmp_path / "data/taxa/bacteria").mkdir(parents=True)
    (tmp_path / "docs/structured-review-inventory").mkdir(parents=True)
    (tmp_path / "reviews/structured/20261018T000000Z-structured-review-shard-part-00").mkdir(
        parents=True
    )

    (tmp_path / "data/taxa/PATHS.tsv").write_text(
        "identifier\tslug\nNCBITaxon:100\tlegacy_taxon\nNCBITaxon:200\tstructured_taxon\n",
        encoding="utf-8",
    )
    legacy_yaml = "identifier: NCBITaxon:100\nlabel: Legacy taxon\n"
    struct_yaml = "identifier: NCBITaxon:200\nlabel: Structured taxon\n"
    (tmp_path / "data/taxa/bacteria/legacy_taxon.yaml").write_text(
        legacy_yaml, encoding="utf-8"
    )
    (tmp_path / "data/taxa/bacteria/structured_taxon.yaml").write_text(
        struct_yaml, encoding="utf-8"
    )

    (tmp_path / "docs/legacy-review-inventory.tsv").write_text(
        "report_path\ttarget_id\ttarget_path\treported_verdict\treported_started_utc\t"
        "reported_finished_utc\tmissing_metadata\tmissing_sections\treport_sha256\n"
        "reports/yaml_record_review/20260101T000000Z-legacy_taxon.md\tNCBITaxon:100\t"
        "data/taxa/bacteria/legacy_taxon.yaml\tpass\t2026-01-01T00:00:00Z\t"
        "2026-01-01T00:01:00Z\t\t\t" + ("a" * 64) + "\n",
        encoding="utf-8",
    )

    struct_sha = _sha256_text(struct_yaml)
    shard_rel = "docs/structured-review-inventory/part-00.tsv"
    shard_text = (
        "\t".join(cri.INVENTORY_COLUMNS)
        + "\n"
        + "\t".join(
            [
                "20261018T000000Z-round25-b01-200",
                "round25-b01",
                "NCBITaxon:200",
                "data/taxa/bacteria/structured_taxon.yaml",
                struct_sha,
                "Structured taxon",
                "needs_curation",
                "completed",
                "true",
                "1",
                "2026-10-18T00:00:00Z",
                "2026-10-18T00:01:00Z",
            ]
        )
        + "\n"
    )
    (tmp_path / shard_rel).write_text(shard_text, encoding="utf-8")

    id_to_slug, existing_paths = cri.load_corpus_targets(tmp_path)
    shard_rows_by_rel, _ = cri.load_structured_shards(
        tmp_path, id_to_slug, existing_paths
    )
    batch_rows = cri.build_batch_rows(shard_rows_by_rel)
    batches_text = cri.render_batches(batch_rows)
    (tmp_path / cri.BATCHES_TSV).write_text(batches_text, encoding="utf-8")

    bundle_doc = {
        "schema_version": "1.0.0",
        "review_id": "20261018T000000Z-structured-review-shard-part-00",
        "kind": "batch",
        "scope": {"population_size": 1},
        "source": {
            "inputs": [
                {"path": shard_rel, "sha256": _sha256_text(shard_text), "role": "context"},
                {
                    "path": cri.BATCHES_TSV.as_posix(),
                    "sha256": _sha256_text(batches_text),
                    "role": "context",
                },
            ]
        },
    }
    (
        tmp_path
        / "reviews/structured/20261018T000000Z-structured-review-shard-part-00/review.yaml"
    ).write_text(yaml.dump(bundle_doc, Dumper=Dumper), encoding="utf-8")
    return tmp_path


def test_synthetic_partition_and_target_sha256_verification(sample_repo: Path) -> None:
    summary = cri.check(sample_repo, verify_target_sha256=True)
    assert summary["corpus_records"] == 2
    assert summary["legacy_records"] == 1
    assert summary["structured_records"] == 1
    assert summary["overlap_records"] == 0
    assert summary["unreviewed_records"] == 0
    assert summary["structured_verdicts_not_promoted"] == {"needs_curation": 1}


def test_overlap_between_legacy_and_structured_is_rejected(sample_repo: Path) -> None:
    (sample_repo / "data/taxa/PATHS.tsv").write_text(
        "identifier\tslug\nNCBITaxon:100\tlegacy_taxon\n",
        encoding="utf-8",
    )
    shard_path = sample_repo / "docs/structured-review-inventory/part-00.tsv"
    shard_path.write_text(
        shard_path.read_text(encoding="utf-8")
        .replace("NCBITaxon:200", "NCBITaxon:100")
        .replace("structured_taxon", "legacy_taxon"),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="overlap between legacy and structured"):
        cri.check(sample_repo)


def test_unreviewed_corpus_record_is_rejected(sample_repo: Path) -> None:
    (sample_repo / "data/taxa/PATHS.tsv").write_text(
        (sample_repo / "data/taxa/PATHS.tsv").read_text(encoding="utf-8")
        + "NCBITaxon:300\tunreviewed_taxon\n",
        encoding="utf-8",
    )
    (sample_repo / "data/taxa/bacteria/unreviewed_taxon.yaml").write_text(
        "identifier: NCBITaxon:300\n", encoding="utf-8"
    )
    with pytest.raises(ValueError, match="unreviewed corpus records remaining"):
        cri.check(sample_repo)


def test_tampered_target_yaml_sha256_is_rejected(sample_repo: Path) -> None:
    (sample_repo / "data/taxa/bacteria/structured_taxon.yaml").write_text(
        "identifier: NCBITaxon:200\nlabel: Tampered\n", encoding="utf-8"
    )
    with pytest.raises(ValueError, match="target_sha256 mismatch"):
        cri.check(sample_repo, verify_target_sha256=True)


def test_curated_target_reconciled_by_newer_structured_review_bundle(
    sample_repo: Path,
) -> None:
    orig_yaml = (sample_repo / "data/taxa/bacteria/structured_taxon.yaml").read_text(
        encoding="utf-8"
    )
    orig_sha = _sha256_text(orig_yaml)
    shard0_bundle_path = (
        sample_repo
        / "reviews/structured/20261018T000000Z-structured-review-shard-part-00/review.yaml"
    )
    shard0_doc = yaml.safe_load(shard0_bundle_path.read_text(encoding="utf-8"))
    shard0_doc["started_at"] = "2026-10-18T00:00:00Z"
    shard0_doc["finished_at"] = "2026-10-18T00:01:00Z"
    shard0_doc["completion"] = "completed"
    shard0_doc["scientific_review"] = True
    shard0_doc["verdict"] = "needs_curation"
    shard0_doc["targets"] = [
        {
            "target_id": "NCBITaxon:200",
            "path": "data/taxa/bacteria/structured_taxon.yaml",
            "target_kind": "generated",
            "label": "Structured taxon",
        }
    ]
    shard0_doc["source"]["inputs"].append(
        {
            "path": "data/taxa/bacteria/structured_taxon.yaml",
            "sha256": orig_sha,
            "role": "target",
        }
    )
    shard0_bundle_path.write_text(
        yaml.dump(shard0_doc, Dumper=Dumper), encoding="utf-8"
    )

    curated_yaml = (
        "identifier: NCBITaxon:200\n"
        "label: Structured taxon\n"
        "causal_graphs:\n"
        "- graph_id: test_graph\n"
    )
    curated_sha = _sha256_text(curated_yaml)
    (sample_repo / "data/taxa/bacteria/structured_taxon.yaml").write_text(
        curated_yaml, encoding="utf-8"
    )

    with pytest.raises(ValueError, match="target_sha256 mismatch"):
        cri.check(sample_repo, verify_target_sha256=True)

    followup_dir = (
        sample_repo / "reviews/structured/20261023T000000Z-followup-curation-review"
    )
    followup_dir.mkdir(parents=True)
    followup_doc = {
        "schema_version": "1.0.0",
        "review_id": "20261023T000000Z-followup-curation-review",
        "kind": "cohort",
        "started_at": "2026-10-23T00:00:00Z",
        "finished_at": "2026-10-23T00:05:00Z",
        "completion": "completed",
        "scientific_review": True,
        "verdict": "pass",
        "targets": [
            {
                "target_id": "NCBITaxon:200",
                "path": "data/taxa/bacteria/structured_taxon.yaml",
                "target_kind": "generated",
                "label": "Structured taxon",
            }
        ],
        "source": {
            "inputs": [
                {
                    "path": "data/taxa/bacteria/structured_taxon.yaml",
                    "sha256": curated_sha,
                    "role": "target",
                }
            ]
        },
    }
    (followup_dir / "review.yaml").write_text(
        yaml.dump(followup_doc, Dumper=Dumper), encoding="utf-8"
    )

    summary = cri.check(sample_repo, verify_target_sha256=True)
    assert summary["structured_records"] == 1

    # Reverting to pre-curation YAML or further unreviewed edits must fail
    (sample_repo / "data/taxa/bacteria/structured_taxon.yaml").write_text(
        orig_yaml, encoding="utf-8"
    )
    with pytest.raises(ValueError, match="target_sha256 mismatch"):
        cri.check(sample_repo, verify_target_sha256=True)


def test_batch_summary_drift_is_rejected(sample_repo: Path) -> None:
    (sample_repo / cri.BATCHES_TSV).write_text("drifted\n", encoding="utf-8")
    with pytest.raises(ValueError, match="structured-review-batches.tsv drift"):
        cri.check(sample_repo)


def test_multi_shard_append_requires_latest_shard_context_hashes(sample_repo: Path) -> None:
    (sample_repo / "data/taxa/PATHS.tsv").write_text(
        (sample_repo / "data/taxa/PATHS.tsv").read_text(encoding="utf-8")
        + "NCBITaxon:300\tsecond_taxon\n",
        encoding="utf-8",
    )
    second_yaml = "identifier: NCBITaxon:300\nlabel: Second taxon\n"
    (sample_repo / "data/taxa/bacteria/second_taxon.yaml").write_text(
        second_yaml, encoding="utf-8"
    )
    second_sha = _sha256_text(second_yaml)
    shard1_rel = "docs/structured-review-inventory/part-01.tsv"
    shard1_text = (
        "\t".join(cri.INVENTORY_COLUMNS)
        + "\n"
        + "\t".join(
            [
                "20261019T000000Z-round26-b01-300",
                "round26-b01",
                "NCBITaxon:300",
                "data/taxa/bacteria/second_taxon.yaml",
                second_sha,
                "Second taxon",
                "pass",
                "completed",
                "true",
                "0",
                "2026-10-19T00:00:00Z",
                "2026-10-19T00:01:00Z",
            ]
        )
        + "\n"
    )
    (sample_repo / shard1_rel).write_text(shard1_text, encoding="utf-8")
    id_to_slug, existing_paths = cri.load_corpus_targets(sample_repo)
    shard_rows_by_rel, _ = cri.load_structured_shards(
        sample_repo, id_to_slug, existing_paths
    )
    batches_text = cri.render_batches(cri.build_batch_rows(shard_rows_by_rel))
    (sample_repo / cri.BATCHES_TSV).write_text(batches_text, encoding="utf-8")
    paths_sha = _sha256_text(
        (sample_repo / "data/taxa/PATHS.tsv").read_text(encoding="utf-8")
    )

    (sample_repo / "CLAUDE.md").write_text("# Doc v1\n", encoding="utf-8")
    bundle1_dir = (
        sample_repo
        / "reviews/structured/20261019T000000Z-structured-review-shard-part-01"
    )
    bundle1_dir.mkdir(parents=True)
    bundle1_doc = {
        "schema_version": "1.0.0",
        "review_id": "20261019T000000Z-structured-review-shard-part-01",
        "kind": "batch",
        "scope": {"population_size": 1},
        "source": {
            "inputs": [
                {"path": shard1_rel, "sha256": _sha256_text(shard1_text), "role": "context"},
                {
                    "path": cri.BATCHES_TSV.as_posix(),
                    "sha256": _sha256_text(batches_text),
                    "role": "context",
                },
                {
                    "path": "data/taxa/PATHS.tsv",
                    "sha256": paths_sha,
                    "role": "context",
                },
                {
                    "path": "CLAUDE.md",
                    "sha256": _sha256_text("# Doc v1\n"),
                    "role": "context",
                },
            ]
        },
    }
    (bundle1_dir / "review.yaml").write_text(
        yaml.dump(bundle1_doc, Dumper=Dumper), encoding="utf-8"
    )
    (sample_repo / "CLAUDE.md").write_text("# Doc v2\n", encoding="utf-8")
    summary = cri.check(sample_repo, verify_target_sha256=True)
    assert summary["structured_shards"] == 2
    assert summary["structured_records"] == 2

    bundle1_doc["source"]["inputs"][2]["sha256"] = "0" * 64
    (bundle1_dir / "review.yaml").write_text(
        yaml.dump(bundle1_doc, Dumper=Dumper), encoding="utf-8"
    )
    with pytest.raises(ValueError, match="stale SHA256 for data/taxa/PATHS.tsv"):
        cri.check(sample_repo, verify_target_sha256=True)


def test_committed_corpus_review_inventory_is_complete_and_valid() -> None:
    summary = cri.check(cri.ROOT, verify_target_sha256=False)
    assert summary["corpus_records"] == 626048
    assert summary["legacy_records"] == 23883
    assert summary["structured_records"] == 602165
    assert summary["overlap_records"] == 0
    assert summary["unreviewed_records"] == 0
    assert summary["structured_shards"] == 14
    assert summary["structured_batches"] == 611
    assert sum(summary["structured_verdicts_not_promoted"].values()) == 602165


def test_corpus_review_coverage_doc_describes_reconciliation_contract() -> None:
    doc_text = (cri.ROOT / "docs/corpus-review-coverage.md").read_text(encoding="utf-8")
    assert "multi-stage workflow scientific review bundles" in doc_text
    assert "load_latest_target_reviews()" in doc_text
    assert "scientific_review: true" in doc_text
    assert "--verify-target-sha256" in doc_text
    assert "#158" in doc_text


@pytest.fixture
def scoped_batch(sample_repo):
    bundle, = (sample_repo / cri.STRUCTURED_DIR).glob("*/review.yaml")
    bundle.with_suffix(".md").write_text("Original observations.\n")
    scope = sample_repo / "curation/seed_scope.tsv"
    scope.parent.mkdir()
    header = "identifier\tadded\treason\n"
    old = header + "NCBITaxon:100\t2026-01-01\tlegacy\nNCBITaxon:200\t2026-01-01\tstructured\n"
    doc = yaml.safe_load(bundle.read_bytes())
    doc["source"]["inputs"].append({
        "path": "curation/seed_scope.tsv", "role": "context", "sha256": _sha256_text(old),
    })
    bundle.write_text(yaml.safe_dump(doc))
    scope.write_text(old.replace("legacy\n", "legacy — retained as DEPRECATED (merged into NCBITaxon:300)\n"))
    merges = sample_repo / "data/raw/ncbi_merged_ids.tsv"
    merges.parent.mkdir()
    merges.write_text("old_taxon_id\tcurrent_taxon_id\nNCBITaxon:100\tNCBITaxon:300\n")
    return sample_repo, bundle, scope


def _renew(root, bundle):
    shard = cri.SHARD_DIR / "part-00.tsv"
    receipt, content = cri.scope_renewal(root, bundle, shard)
    receipt.parent.mkdir(parents=True, exist_ok=True)
    with receipt.open("xb") as handle:
        handle.write(content)
    return receipt


def test_renewal_binds_both_scope_versions_and_preserves_the_review(scoped_batch):
    root, bundle, _ = scoped_batch
    original = bundle.read_bytes()
    with pytest.raises(ValueError, match="stale SHA256"):
        cri.check(root)
    receipt = _renew(root, bundle)
    assert cri.check(root)["structured_records"] == 1
    assert bundle.read_bytes() == original
    with pytest.raises(FileExistsError):
        _renew(root, bundle)
    receipt.write_bytes(receipt.read_bytes() + b" ")
    with pytest.raises(ValueError, match="renewal"):
        cri.check(root)


@pytest.mark.parametrize("change", ["review", "scope", "merge", "target", "link"])
def test_scope_renewal_cannot_override_other_drift(scoped_batch, change):
    root, bundle, scope = scoped_batch
    receipt = _renew(root, bundle)
    if change == "review":
        bundle.with_suffix(".md").write_text("Changed review.\n")
    elif change == "scope":
        scope.write_text(scope.read_text().replace("legacy", "different"))
    elif change == "merge":
        scope.write_text(scope.read_text().replace("NCBITaxon:300", "NCBITaxon:400"))
    elif change == "target":
        path = root / "data/taxa/bacteria/structured_taxon.yaml"
        path.write_text("different\n")
    else:
        other = receipt.rename(receipt.with_suffix(".other"))
        receipt.symlink_to(other)
    with pytest.raises(ValueError, match="renewal|stale SHA256|target_sha256"):
        cri.check(root, verify_target_sha256=change == "target")


def test_scope_renewal_rejects_a_change_to_the_reviewed_cohort(scoped_batch):
    root, bundle, scope = scoped_batch
    before = scope.read_text()
    scope.write_text(before.replace("NCBITaxon:100", "NCBITaxon:200"))
    with pytest.raises(ValueError, match="reviewed target"):
        _renew(root, bundle)


def test_committed_part_13_scope_receipt():
    bundle, = (cri.ROOT / cri.STRUCTURED_DIR).glob("*-structured-review-shard-part-13/review.yaml")
    receipt, expected = cri.scope_renewal(cri.ROOT, bundle, cri.SHARD_DIR / "part-13.tsv")
    assert receipt.read_bytes() == expected
    assert receipt.stem == hashlib.sha256(expected).hexdigest()
