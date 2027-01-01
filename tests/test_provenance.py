"""Committed raw inventories have complete, byte-checked provenance."""

from __future__ import annotations

from copy import deepcopy

import pytest
import yaml

from scripts import check_provenance


def test_every_committed_raw_tsv_has_valid_provenance():
    assert not check_provenance.problems()


def _manifest():
    return yaml.safe_load(check_provenance.MANIFEST.read_text(encoding="utf-8"))


def test_source_commit_is_required():
    manifest = _manifest()
    manifest["kg_microbe_source"] = "kg-microbe@unknown"
    assert any("kg_microbe_source" in f for f in check_provenance.manifest_contract_problems(manifest))


def test_output_integrity_fields_are_required():
    for field in ("rows", "bytes", "sha256"):
        broken = deepcopy(_manifest())
        del broken["outputs"][0][field]
        assert any(f"missing {field}" in f for f in check_provenance.manifest_contract_problems(broken))


def test_partial_extraction_dates_only_its_own_catalog_entry(tmp_path, monkeypatch):
    """A new LPSN snapshot must not redate every seed event or every other source."""
    import json

    from scripts import build_source_catalog as catalog
    from taxonmech import seed

    def put(name, value):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))

    earlier, later = "2026-09-13T17:50:44Z", "2027-01-01T10:00:00Z"
    raw = _manifest()
    raw["extracted_at"] = earlier
    for row in raw["outputs"]:
        if row["path"] == "lpsn_names.tsv":
            row["extracted_at"] = later
    put("data/raw/MANIFEST.yaml", raw)
    monkeypatch.setattr(seed, "RAW_DIR", tmp_path / "data/raw")
    monkeypatch.setattr(seed, "STRAININFO_DIR", tmp_path / "missing")
    monkeypatch.setattr(seed, "ATB_DIR", tmp_path / "missing")
    assert seed._seed_timestamp() == earlier

    put("data/catalog/PRIMARY.json", {"sources": [], "inputs": []})
    for name in ("bacdive", "straininfo"):
        put(f"data/{name}/SOURCE.json", {"records": {"rows": 0}, "captured_at": earlier})
    put("data/bvbrc/SOURCE.json", {"files": [], "census_count": 0, "captured_at": earlier})
    put("data/seqcode/SOURCE.json", {"outputs": {}})
    put("data/gold/SOURCE.json", {"outputs": {}})
    put("conf/source_coverage.yaml", {})
    monkeypatch.setattr(catalog, "ROOT", tmp_path)
    monkeypatch.setattr(catalog, "DIRECTORY", tmp_path / "data/catalog")
    monkeypatch.setattr(catalog, "info", lambda path, *args: {"path": path.name})
    catalog.manifest()
    data = json.loads((catalog.DIRECTORY / "MANIFEST.json").read_text())
    dates = {s["id"]: s["snapshot"] for s in data["sources"]}
    assert dates.pop("lpsn") == later
    assert set(dates.values()) == {earlier}

    # A drift check must leave the file alone even when the comparison fails.
    target = catalog.DIRECTORY / "MANIFEST.json"
    expected = target.read_bytes()
    target.write_bytes(b"stale\n")
    with pytest.raises(SystemExit, match="MANIFEST.json"):
        catalog.manifest(check=True)
    assert target.read_bytes() == b"stale\n"
    target.write_bytes(expected)
    monkeypatch.setattr(type(target), "write_bytes", lambda *args: pytest.fail("check wrote catalog"))
    catalog.manifest(check=True)
    assert target.read_bytes() == expected


def test_provenance_summary_distinguishes_an_independent_refresh():
    manifest = {
        "kg_microbe_source": "original",
        "outputs": [{"path": "first.tsv"}, {"path": "second.tsv", "kg_microbe_source": "later"}],
    }
    label = check_provenance.provenance_summary(manifest)
    assert "2 committed inventories" in label
    assert "2 committed inventories from original" not in label
    assert "original" in label and "second.tsv" in label and "later" in label
