"""GTDB promotion decisions using invented taxa, names, and cluster sizes."""
import pytest

from taxonmech import seed


TAXON = "NCBITaxon:9910001"
OTHER = "NCBITaxon:9910002"


def mapping(name="Sample_alpha", predicate="skos:closeMatch", count=42):
    return {"gtdb_id": "GTDB:s__" + name, "gtdb_label": "s__" + name,
            "predicate": predicate, "genome_count": str(count)}


def bridge(name="Sample_alpha", owner=TAXON, **changes):
    return {"name": "Sample alpha", "rank": "SPECIES", "ncbitaxon_ids": owner,
            "gtdb_ids": "GTDB:s__" + name, "is_correct_name": "1", "deprecated": "0", **changes}


def record(rows, *, names=(), others=(), label="Sample alpha", rank="SPECIES"):
    row = {"taxon_id": TAXON, "label": label, "rank": rank}
    lpsn = {f"lpsn:{i}": name for i, name in enumerate(names, 1)}
    inv = seed.Inventory(
        taxa={TAXON: row}, gtdb={TAXON: rows, OTHER: others}, lpsn=lpsn,
        lpsn_by_taxon={TAXON: [lid for lid, name in lpsn.items() if TAXON in seed.split(name["ncbitaxon_ids"])]},
        strains={}, cc_strains={}, media={}, gold={}, madin={}, bacto={})
    return seed.build_document(seed.Concept(TAXON, label, rank, "BACTERIA", row), inv)


def test_unique_agreeing_names_or_a_unique_lpsn_bridge_establish_identity():
    gid = mapping()["gtdb_id"]
    assert gid in record([mapping()])["xrefs"]
    assert gid in record([], names=[bridge()])["xrefs"]
    other_name = mapping("Example_beta", "skos:broadMatch")
    doc = record([mapping(), other_name], names=[bridge("Example_beta")])
    assert set(doc["xrefs"]) == {"lpsn:1", other_name["gtdb_id"]}
    assert doc["taxonomy_mappings"][0]["source_id"] == other_name["gtdb_id"]


@pytest.mark.parametrize(("rows", "names", "others"), [
    ([mapping("Example_beta")], [], []),                         # name disagreement
    ([mapping()], [], [mapping(predicate="skos:broadMatch")]),   # other owner, either predicate
    ([mapping()], [bridge(owner=OTHER)], []),                    # bridge to a different owner
    ([mapping()], [bridge(), bridge(owner=OTHER)], []),          # conflicting bridges
    ([mapping()], [bridge(), bridge("Example_beta")], []),       # two candidates for one owner
    ([], [bridge(deprecated="1")], []),                          # unchecked LPSN-only xref
])
def test_loose_or_conflicting_mappings_stay_qualified(rows, names, others):
    doc = record(rows, names=names, others=others)
    assert not any(x.startswith("GTDB:") for x in doc.get("xrefs", []))
    assert not any(s["source"] == "GTDB" for s in doc.get("synonyms", []))
    assert {m["source_id"] for m in doc.get("taxonomy_mappings", [])} == {r["gtdb_id"] for r in rows}


@pytest.mark.parametrize(("rank", "label", "cluster", "names"), [
    ("STRAIN", "Sample alpha", "Sample_alpha", []),
    ("SUBSPECIES", "Sample alpha", "Sample_alpha", [bridge()]),
    ("NO_RANK", "Sample alpha", "Sample_alpha", [bridge()]),
    ("SPECIES", "Sample sp.", "Sample_sp.", [bridge("Sample_sp.")]),
    ("SPECIES", "Sample sp123", "Sample_sp123", []),
    ("SPECIES", "Uncultured bacterium", "Uncultured_bacterium", []),
    ("SPECIES", "Sample alpha_A", "Sample_alpha_A", []),
    ("SPECIES", "Sample alpha", "Other_beta", [bridge("Other_beta", rank="GENUS")]),
    ("SPECIES", "Sample alpha", "Other_beta", [bridge("Other_beta", gtdb_ids="GTDB:g__Other")]),
])
def test_identity_requires_a_named_species_and_species_level_evidence(rank, label, cluster, names):
    doc = record([mapping(cluster)], label=label, rank=rank, names=names)
    assert not any(x.startswith("GTDB:") for x in doc.get("xrefs", []))
    assert not any(s["source"] == "GTDB" for s in doc.get("synonyms", []))
    assert doc["taxonomy_mappings"][0]["source_label"] == "s__" + cluster


@pytest.mark.parametrize(("cluster", "spelling", "scope"), [
    ("Other_beta", "Other beta", "EXACT_SYNONYM"),
    ("Other_F_beta", "Other_F beta", "RELATED_SYNONYM"),
    ("Other_F_beta_AB", "Other_F beta_AB", "RELATED_SYNONYM"),
    ("Other_sp12345", "Other sp12345", "RELATED_SYNONYM"),
])
def test_bridged_synonyms_preserve_the_source_spelling(cluster, spelling, scope):
    doc = record([mapping(cluster)], names=[bridge(cluster)])
    assert [s for s in doc["synonyms"] if s["source"] == "GTDB"] == [
        {"source": "GTDB", "source_id": "GTDB:s__" + cluster,
         "synonym_text": spelling, "synonym_type": scope}]


def test_a_disagreeing_mapping_label_is_only_carried_verbatim():
    row = dict(mapping(), gtdb_label="s__Other_beta")
    doc = record([row], names=[bridge()])
    assert not any(s["source"] == "GTDB" for s in doc.get("synonyms", []))
    assert doc["taxonomy_mappings"][0]["source_label"] == "s__Other_beta"
