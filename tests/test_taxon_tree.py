import gzip
import json

from taxonmech.tree import CHUNK_SIZE, write_tree


def test_tree_shards_keep_domains_ranks_and_duplicate_labels(tmp_path):
    records = [
        {"domain": "BACTERIA", "rank": "SPECIES", "identifier": f"NCBITaxon:{i + 1}", "label": "Same name"}
        for i in range(CHUNK_SIZE + 1)
    ]
    records.append({"domain": "ARCHAEA", "rank": None, "identifier": "NCBITaxon:9000", "label": "Other"})
    write_tree(tmp_path, records)
    directory = tmp_path / "tree"
    manifest = json.loads((directory / "groups.json").read_text(encoding="utf-8"))
    assert manifest["chunkSize"] == CHUNK_SIZE
    assert {g["id"]: g["count"] for g in manifest["groups"]} == {"BACTERIA": CHUNK_SIZE + 1, "ARCHAEA": 1}
    found = set()
    for group in manifest["groups"]:
        for rank in group["children"]:
            shards = [directory / name for name in rank["chunks"]]
            members = [json.loads(gzip.decompress(path.read_bytes())) for path in shards]
            assert max(map(len, members)) <= CHUNK_SIZE
            assert sum(map(len, members)) == rank["count"]
            found.update(id_ for chunk in members for id_, _ in chunk)
    assert found == {row["identifier"] for row in records}
    write_tree(tmp_path, records[-1:])
    assert len(list(directory.glob("*.json.gz"))) == 1
    retained = manifest["groups"][0]["children"][0]["chunks"][0]
    assert (directory / retained).is_file()
    records[-1]["label"] = "Café"
    write_tree(tmp_path, records[-1:])
    assert not (directory / retained).exists()
    assert "Café" in gzip.decompress(next(directory.glob("*.json.gz")).read_bytes()).decode("utf-8")
