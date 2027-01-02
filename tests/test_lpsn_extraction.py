"""Deposit identifiers at the LPSN inventory boundary."""

import csv

import pytest

from taxonmech.extract import INPUTS, _restore_lpsn_deposit_numbers, extract_lpsn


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
    return raw / "lpsn_gss.csv"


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
        "kgmicrobe.strain:CIP-52",  # Two different decimals cannot resolve this edge.
        "kgmicrobe.strain:DSM-01.03", "kgmicrobe.strain:ATCC-1",
    }
    assert names["lpsn:2"]["type_strain_ids"] == {"kgmicrobe.strain:CIP-52"}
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
    with pytest.raises(ValueError, match="lpsn:1") as error:
        extract_lpsn(tmp_path)
    assert "lpsn_gss.csv:2:" in str(error.value)


@pytest.mark.parametrize("reverse", [False, True])
def test_conflicting_gss_rows_fail_before_any_replacement(tmp_path, reverse):
    path = tmp_path / "lpsn_gss.csv"
    values = ["17,ZZ 07.001", "17,ZZ 07.009"]
    if reverse:
        values.reverse()
    path.write_text("record_no,nomenclatural_type\n16,ZZ 07.004\n" + "\n".join(values) + "\n")
    names = {lid: {"type_strain_ids": {"kgmicrobe.strain:ZZ-07"}} for lid in ("lpsn:16", "lpsn:17")}
    with pytest.raises(ValueError) as error:
        _restore_lpsn_deposit_numbers(path, names)
    assert f"{path}:4:" in str(error.value)
    assert "lpsn:17" in str(error.value) and "row 3" in str(error.value)
    assert all(name["type_strain_ids"] == {"kgmicrobe.strain:ZZ-07"} for name in names.values())


@pytest.mark.parametrize("field", ["record_no", "nomenclatural_type"])
@pytest.mark.parametrize("reverse", [False, True])
def test_duplicate_required_column_rejected_in_either_order(tmp_path, field, reverse):
    path = _lpsn_inputs(tmp_path, [("17", "ZZ 07.001", ["ZZ-07"])])
    values = ["17", "18"] if field == "record_no" else ["ZZ 07.001", "ZZ 07.009"]
    if reverse:
        values.reverse()
    other = "nomenclatural_type" if field == "record_no" else "record_no"
    value = "ZZ 07.001" if field == "record_no" else "17"
    path.write_text(f"{field},{other},{field}\n{values[0]},{value},{values[1]}\n")
    with pytest.raises(ValueError) as error:
        extract_lpsn(tmp_path)
    assert f"{path}:1:" in str(error.value) and field in str(error.value)


@pytest.mark.parametrize("field", ["record_no", "nomenclatural_type"])
def test_missing_required_header_rejected_even_without_edges(tmp_path, field):
    path = _lpsn_inputs(tmp_path, [])
    path.write_text("record_no,nomenclatural_type\n".replace(field, "other"))
    with pytest.raises(ValueError) as error:
        extract_lpsn(tmp_path)
    assert f"{path}:1:" in str(error.value) and field in str(error.value)


@pytest.mark.parametrize("bad_row", ["17", "17,ZZ 07.001,extra", "18", "18,ZZ 07.001,extra"])
def test_row_width_checked_before_lookup_even_for_unrelated_ids(tmp_path, bad_row):
    path = _lpsn_inputs(tmp_path, [("17", "ZZ 07.001", ["ZZ-07"])])
    path.write_text(f"record_no,nomenclatural_type\n{bad_row}\n17,ZZ 07.001\n")
    with pytest.raises(ValueError) as error:
        extract_lpsn(tmp_path)
    assert f"{path}:2:" in str(error.value) and "expected 2" in str(error.value)


@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.parametrize("separator", [" ", ":", "-"])
def test_equivalent_rows_allow_spaces_and_reordered_columns(tmp_path, reverse, separator):
    path = _lpsn_inputs(tmp_path, [("17", "ZZ 07.001", ["ZZ-07"])])
    rows = [f" ZZ {separator} 07.001 ,a,17", f"ZZ{separator}07.001,b,17"]
    if reverse:
        rows.reverse()
    path.write_text("nomenclatural_type,other,record_no\n" + "\n".join(rows) + "\n")
    assert extract_lpsn(tmp_path)["lpsn:17"]["type_strain_ids"] == {"kgmicrobe.strain:ZZ-07.001"}


@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.parametrize("alternative", ["ZZ  07.002", "ZZ  07", "ZZ 07.002?", "ZZ 07.002 (alias)"])
def test_ambiguous_deposit_retains_only_its_original_stem(tmp_path, alternative, reverse):
    tokens = [alternative, "ZZ 07.003", "YY  07.001", "ZZ 070.004"]
    if reverse:
        tokens.reverse()
    _lpsn_inputs(tmp_path, [("17", "; ".join(tokens), ["ZZ-07", "YY-07"])])
    assert extract_lpsn(tmp_path)["lpsn:17"]["type_strain_ids"] == {
        "kgmicrobe.strain:ZZ-07", "kgmicrobe.strain:YY-07.001",
    }


def test_repeated_candidate_and_other_stems_do_not_create_ambiguity(tmp_path):
    _lpsn_inputs(tmp_path, [
        ("17", "ZZ  07.001; ZZ : 07.001; ZZ 070.002; XX 07.002", ["ZZ-07"]),
        ("18", "ZZ 07.002", ["ZZ-07"]),
    ])
    names = extract_lpsn(tmp_path)
    assert names["lpsn:17"]["type_strain_ids"] == {"kgmicrobe.strain:ZZ-07.001"}
    assert names["lpsn:18"]["type_strain_ids"] == {"kgmicrobe.strain:ZZ-07.002"}


@pytest.mark.parametrize("bad_row", [",ZZ 07.001", '17,"ZZ 07.001'])
def test_malformed_source_row_names_file_and_line(tmp_path, bad_row):
    path = _lpsn_inputs(tmp_path, [("17", "ZZ 07.001", ["ZZ-07"])])
    path.write_text(f"record_no,nomenclatural_type\n{bad_row}\n")
    with pytest.raises(ValueError) as error:
        extract_lpsn(tmp_path)
    assert f"{path}:2:" in str(error.value)
