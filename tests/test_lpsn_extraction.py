"""Deposit identifiers at the LPSN inventory boundary."""

import csv

import pytest

from taxonmech.extract import INPUTS, extract_lpsn


def _lpsn_inputs(root, rows):
    transformed = root / "data/transformed/lpsn"
    transformed.mkdir(parents=True)
    raw = root / "data/raw"
    raw.mkdir()
    with (
        (transformed / "nodes.tsv").open("w") as nodes,
        (transformed / "edges.tsv").open("w") as edges,
        (raw / "lpsn_gss.csv").open("w", newline="", encoding="utf-8-sig") as gss,
    ):
        nodes.write("id\tname\n")
        edges.write("subject\tpredicate\tobject\n")
        writer = csv.writer(gss)
        writer.writerow(["record_no", "nomenclatural_type"])
        for number, deposits, ids in rows:
            nodes.write(f"lpsn:{number}\tExample {number}\n")
            writer.writerow([number, deposits])
            for code in ids:
                edges.write(f"lpsn:{number}\tbiolink:close_match\tkgmicrobe.strain:{code}\n")


@pytest.mark.parametrize(
    "number, short, full",
    [("780113", "52", "52.191"), ("789232", "70", "70.29")],
)
def test_lpsn_retains_decimal_deposit_numbers(tmp_path, number, short, full):
    _lpsn_inputs(tmp_path, [(number, f"DSM 1; CIP {full}", ["DSM-1", f"CIP-{short}"])])
    name = extract_lpsn(tmp_path)[f"lpsn:{number}"]
    assert name["type_strain_ids"] == {"kgmicrobe.strain:DSM-1", f"kgmicrobe.strain:CIP-{full}"}


def test_lpsn_recovers_only_exact_edges_for_the_same_name(tmp_path):
    _lpsn_inputs(tmp_path, [
        ("1", "CIP 52.001 = CIP:52.002, DSM 01.03; ATCC 10.4", ["CIP-52", "DSM-01", "ATCC-1"]),
        ("2", "CIP 52; CIP-52.30", ["CIP-52"]),
        ("3", "CIP 52; DSM 5", ["CIP-52", "DSM-5"]),
        ("4", "CIP 52.123", ["CIP-52.123"]),
    ])
    names = extract_lpsn(tmp_path)
    assert names["lpsn:1"]["type_strain_ids"] == {
        "kgmicrobe.strain:CIP-52.001", "kgmicrobe.strain:CIP-52.002",
        "kgmicrobe.strain:DSM-01.03", "kgmicrobe.strain:ATCC-1",
    }
    assert names["lpsn:2"]["type_strain_ids"] == {"kgmicrobe.strain:CIP-52", "kgmicrobe.strain:CIP-52.30"}
    assert names["lpsn:3"]["type_strain_ids"] == {"kgmicrobe.strain:CIP-52", "kgmicrobe.strain:DSM-5"}
    assert names["lpsn:4"]["type_strain_ids"] == {"kgmicrobe.strain:CIP-52.123"}


def test_lpsn_original_deposit_input_is_required_and_tracked(tmp_path):
    _lpsn_inputs(tmp_path, [("1", "CIP 52.191", ["CIP-52"])])
    (tmp_path / "data/raw/lpsn_gss.csv").unlink()
    with pytest.raises(FileNotFoundError, match="lpsn_gss.csv"):
        extract_lpsn(tmp_path)
    assert "data/raw/lpsn_gss.csv" in INPUTS


def test_lpsn_rejects_incomplete_deposit_source(tmp_path):
    _lpsn_inputs(tmp_path, [("1", "CIP 52.191", ["CIP-52"])])
    (tmp_path / "data/raw/lpsn_gss.csv").write_text("record_no,nomenclatural_type\n2,CIP 52.191\n")
    with pytest.raises(ValueError, match="lpsn:1"):
        extract_lpsn(tmp_path)
