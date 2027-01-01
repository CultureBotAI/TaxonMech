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
    owners = [lid for lid, name in lpsn.items() if TAXON in seed.split(name["ncbitaxon_ids"])]
    inv = seed.Inventory(
        taxa={TAXON: row}, gtdb={TAXON: rows, OTHER: others}, lpsn=lpsn,
        lpsn_by_taxon={TAXON: owners},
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


def detail_html(doc):
    from scripts.render_pages import template_environment

    template = template_environment().get_template("taxon-content.html")
    return template.render(r=doc, root="", strain_page_count=0)


@pytest.mark.parametrize("names", [[], [bridge("Third_gamma")]])
def test_mapping_only_clusters_never_supply_a_taxon_genome_count(names):
    rows = [mapping("Other_beta", "skos:broadMatch", 1691), mapping("Sample_alpha", "skos:broadMatch", 42)]
    doc = record(rows, names=names)
    attestation = next(a for a in doc["source_attestations"] if a["source"] == "GTDB")
    assert {"source_id", "mapping_predicate", "assertion_count", "assertion_unit"}.isdisjoint(attestation)
    assert [m["genome_count"] for m in doc["taxonomy_mappings"]] == [1691, 42]
    html = detail_html(doc)
    source_table = html.split("<h2>Source attestations</h2>")[1].split("</table>")[0]
    mapping_table = html.split("<h2>Taxonomy mappings</h2>")[1].split("</table>")[0]
    note = "The largest of 2 mapped GTDB clusters has 1691 genomes. See the other 1 in taxonomy_mappings."
    assert note in source_table and source_table.count("1691") == 1
    assert ">42<" not in source_table
    assert "1691" in mapping_table and ">42<" in mapping_table
    assert "Genomes in source cluster" in mapping_table


def test_identified_cluster_with_zero_genomes_keeps_its_count():
    doc = record([mapping(count=0)])
    attestation = next(a for a in doc["source_attestations"] if a["source"] == "GTDB")
    assert attestation["source_id"] == mapping()["gtdb_id"]
    assert (attestation["assertion_count"], attestation["assertion_unit"]) == (0, "GENOME")


@pytest.mark.parametrize("shared", [False, True], ids=["singleton", "shared"])
def test_pooled_wording_describes_the_row_without_inferring_another_owner(shared):
    pooled = mapping("Other_beta", "skos:broadMatch")
    doc = record([pooled], others=[pooled] if shared else [])
    row = doc["taxonomy_mappings"][0]
    assert row["mapping_predicate"] == "skos:broadMatch"
    assert "Pooled" in row["notes"]
    assert "other NCBI taxa" not in row["notes"]
    assert row["notes"] in detail_html(doc)


def test_page_distinguishes_an_identity_from_a_classification_only_close_match():
    row = mapping("Other_beta")
    uncertain = record([row])
    identified = record([row], names=[bridge("Other_beta")])
    assert "Species identity is unresolved" in detail_html(uncertain)
    assert "LPSN links this GTDB species" in detail_html(identified)


def test_unresolved_summary_counts_clusters_without_attesting_the_largest():
    rows = [mapping(f"Example_sp{i}", "skos:broadMatch", 1) for i in range(298)]
    rows.append(mapping("Other_beta", "skos:broadMatch", 49))
    doc = record(rows)
    att = next(a for a in doc["source_attestations"] if a["source"] == "GTDB")
    assert att["notes"] == (
        "The largest of 299 mapped GTDB clusters has 49 genomes. "
        "See the other 298 in taxonomy_mappings."
    )
    assert "assertion_count" not in att and "assertion_unit" not in att
    assert att["notes"] in detail_html(doc)


def test_identified_summary_counts_only_the_additional_classifications():
    rows = [mapping("Other_beta", "skos:broadMatch", 99),
            mapping(count=6), mapping("Third_gamma", "skos:broadMatch", 1)]
    doc = record(rows, names=[bridge()])
    att = next(a for a in doc["source_attestations"] if a["source"] == "GTDB")
    assert att["assertion_count"] == 6
    assert att["notes"] == "See 2 additional source classifications in taxonomy_mappings."
