"""Scope growth includes every eligible candidate without changing rank rules."""

import csv
from io import StringIO

import pytest

from scripts import propose_scope
from taxonmech import seed
from tests.test_seed import _inventory


@pytest.fixture
def many_taxa(monkeypatch, tmp_path):
    inv = _inventory()
    for number in range(1000, 1120):
        tid = f"NCBITaxon:{number}"
        inv.taxa[tid] = dict(inv.taxa["NCBITaxon:562"], taxon_id=tid, label=f"Species {number}")
    inv.taxa["NCBITaxon:2"]["attested_by"] = "bacdive"
    inv.taxa["NCBITaxon:9000"] = dict(inv.taxa["NCBITaxon:83333"], taxon_id="NCBITaxon:9000",
                                    rank="NO_RANK")
    inv.taxa["NCBITaxon:9001"] = dict(inv.taxa["NCBITaxon:562"], taxon_id="NCBITaxon:9001",
                                    attested_by="")
    monkeypatch.setattr(propose_scope, "load_inventory", lambda: inv)
    scope = tmp_path / "scope.tsv"
    scope.write_text("identifier\tadded\treason\nNCBITaxon:562\t2026-09-10\toriginal\n")
    monkeypatch.setattr(propose_scope, "SCOPE_PATH", scope)
    monkeypatch.setattr(propose_scope, "load_scope", lambda: seed.load_scope(scope))
    return inv, scope


def test_all_candidates_and_append_are_complete(many_taxa, capsys):
    _, scope = many_taxa
    before = scope.read_bytes()
    assert propose_scope.main(["--rule", "attested", "--rank", "", "--all", "--date", "2026-09-12"]) == 0
    output = capsys.readouterr()
    rows = list(csv.DictReader(StringIO(output.out), delimiter="\t"))
    ids = {row["identifier"] for row in rows}
    assert len(rows) == len(ids) == 123
    assert {"NCBITaxon:562", "NCBITaxon:83333", "NCBITaxon:9000"} <= ids
    assert not {"NCBITaxon:2", "NCBITaxon:9001"} & ids
    assert "123 of 123" in output.err
    assert all(row["added"] == "2026-09-12" for row in rows)
    assert propose_scope.main(["--rule", "attested", "--rank", "", "--all", "--append"]) == 0
    appended = capsys.readouterr().out.splitlines()
    assert len(appended) == 122 and not any(line.startswith("NCBITaxon:562\t") for line in appended)
    assert scope.read_bytes() == before


def test_default_limit_and_species_filter_remain_explicit(many_taxa, capsys):
    assert propose_scope.main(["--rule", "attested"]) == 0
    output = capsys.readouterr()
    assert len(list(csv.DictReader(StringIO(output.out), delimiter="\t"))) == 100
    assert "100 of 121" in output.err
    assert propose_scope.main(["--rule", "attested", "--all"]) == 0
    assert "121 of 121" in capsys.readouterr().err


@pytest.mark.parametrize("args", [["--all", "--top", "1"], ["--top", "0"], ["--top", "-1"]])
def test_invalid_limits_are_rejected(args):
    with pytest.raises(SystemExit) as exc:
        propose_scope.main(args)
    assert exc.value.code == 2


def test_species_with_attested_strain_descendant_is_proposed(many_taxa, capsys):
    inv, _ = many_taxa
    inv.taxa["NCBITaxon:9002"] = dict(
        inv.taxa["NCBITaxon:562"],
        taxon_id="NCBITaxon:9002",
        label="Cryptococcus deuterogattii",
        rank="SPECIES",
        attested_by="",
    )
    inv.taxa["NCBITaxon:9003"] = dict(
        inv.taxa["NCBITaxon:83333"],
        taxon_id="NCBITaxon:9003",
        parent_id="NCBITaxon:9002",
        label="Cryptococcus gattii R265",
        rank="STRAIN",
        attested_by="gold",
    )
    inv.strains["NCBITaxon:9003"] = [
        {"strain_id": "strain:9003", "bacdive_id": "9003", "designation": "R265"}
    ]
    inv.lpsn_by_taxon["NCBITaxon:9002"] = list(inv.lpsn_by_taxon["NCBITaxon:562"])
    inv.gtdb["NCBITaxon:9002"] = list(inv.gtdb["NCBITaxon:562"])
    assert propose_scope.main(["--rule", "attested", "--rank", "", "--all", "--append"]) == 0
    rows = [
        line.split("\t")
        for line in capsys.readouterr().out.splitlines()
        if line.startswith("NCBITaxon:")
    ]
    by_id = {row[0]: row[2] for row in rows}
    assert "NCBITaxon:9002" in by_id
    assert "descendant strains attested by gold" in by_id["NCBITaxon:9002"]
    assert "NCBITaxon:9003" in by_id
    assert propose_scope.main(["--rule", "core", "--rank", "", "--all", "--append"]) == 0
    core_by_id = {
        line.split("\t")[0]: line.split("\t")[2]
        for line in capsys.readouterr().out.splitlines()
        if line.startswith("NCBITaxon:")
    }
    assert "NCBITaxon:9002" in core_by_id
    assert "1 BacDive strains" in core_by_id["NCBITaxon:9002"]


def test_retired_scope_entries_name_the_successor_without_dropping_ids(many_taxa, monkeypatch, capsys):
    inv, scope = many_taxa
    inv.taxa["NCBITaxon:562"]["retired_into"] = "NCBITaxon:1000"
    inv.taxa["NCBITaxon:1001"]["retired_into"] = "deleted"
    assert propose_scope.main(["--rule", "attested", "--all"]) == 0
    rows = csv.DictReader(StringIO(capsys.readouterr().out), delimiter="\t")
    reasons = {row["identifier"]: row["reason"] for row in rows}
    note = "retained as DEPRECATED (merged into NCBITaxon:1000)"
    assert reasons["NCBITaxon:562"].endswith(note)
    assert reasons["NCBITaxon:1001"].endswith("retained as DEPRECATED (deleted by NCBI)")
    assert "DEPRECATED" not in reasons["NCBITaxon:1000"]

    # Older scope files contain the original admission reason only.
    monkeypatch.setattr(seed, "load_inventory", lambda: inv)
    current_scope = seed.load_scope(scope)
    monkeypatch.setattr(seed, "load_scope", lambda: current_scope)
    monkeypatch.setattr(seed, "load_lockfile", dict)
    monkeypatch.setattr(seed, "find_stale_files", lambda paths: [])
    assert seed.main([]) == 0
    assert f"NCBITaxon:562 {note}" in capsys.readouterr().out


def test_scope_covers_all_attested_species_or_below(repo_root):
    with (repo_root / "data/raw/ncbitaxon_taxa.tsv").open() as handle:
        taxa = {row["taxon_id"]: row for row in csv.DictReader(handle, delimiter="\t")}
    attested_or_ancestor = set()
    for identifier, row in taxa.items():
        if not row["attested_by"]:
            continue
        cur, seen = identifier, set()
        while cur in taxa and cur not in seen:
            seen.add(cur)
            attested_or_ancestor.add(cur)
            cur = taxa[cur]["parent_id"]
    eligible = set()
    for identifier, row in taxa.items():
        if identifier not in attested_or_ancestor:
            continue
        if row["rank"] in seed.RECORD_RANKS:
            eligible.add(identifier)
        elif row["rank"] in seed.ANCESTRY_DEPENDENT_RANKS:
            parent, seen = row["parent_id"], {identifier}
            while parent in taxa and parent not in seen:
                seen.add(parent)
                if taxa[parent]["rank"] == "SPECIES":
                    eligible.add(identifier)
                    break
                parent = taxa[parent]["parent_id"]
    scope = set(seed.load_scope())
    assert scope == eligible
    with (repo_root / "data/raw/ncbi_merged_ids.tsv").open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            old = row["old_taxon_id"]
            if old in scope:
                assert taxa[old]["retired_into"] == row["current_taxon_id"]
