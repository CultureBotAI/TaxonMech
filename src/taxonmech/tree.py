"""Publish a small domain/rank index and lazily paged lists for the taxon tree."""
import gzip
import hashlib
import json
import shutil
from collections import defaultdict
from pathlib import Path

ASSETS = Path(__file__).parent / "templates" / "tree"
CHUNK_SIZE = 1000


def write_tree(out: Path, index: list[dict]) -> None:
    directory = out / "tree"
    directory.mkdir(exist_ok=True)
    for name in ("mech-tree.js", "mech-tree.css", "LICENSE-CODE", "taxon-tree.js"):
        shutil.copyfile(ASSETS / name, directory / name)
    shutil.copyfile(ASSETS / "taxon-tree.html", out / "taxon-tree.html")
    grouped = defaultdict(lambda: defaultdict(list))
    for row in index:
        domain = row["domain"] or "Domain unassigned"
        rank = row["rank"] or "Rank unassigned"
        grouped[domain][rank].append((row["identifier"], row["label"] or row["identifier"]))
    groups = []
    written = set()
    for group_number, (domain, ranks) in enumerate(sorted(grouped.items())):
        children = []
        for rank_number, (rank, members) in enumerate(sorted(ranks.items())):
            members.sort(key=lambda item: (item[1].casefold(), item[0]))
            prefix = f"group-{group_number}-rank-{rank_number}"
            for start in range(0, len(members), CHUNK_SIZE):
                chunk = members[start : start + CHUNK_SIZE]
                payload = json.dumps(chunk, ensure_ascii=False, separators=(",", ":")).encode()
                path = directory / f"{prefix}-{start // CHUNK_SIZE}.json.gz"
                written.add(path.name)
                with path.open("wb") as target:
                    with gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed:
                        compressed.write(payload)
            children.append({"id": rank, "label": rank, "count": len(members), "prefix": prefix})
        groups.append({"id": domain, "label": domain, "count": sum(c["count"] for c in children),
                       "children": children})
    (directory / "groups.json").write_text(json.dumps({"chunkSize": CHUNK_SIZE, "groups": groups},
                                                      ensure_ascii=False, indent=2) + "\n")
    for old in directory.glob("group-*-rank-*-*.json.gz"):
        if old.name not in written:
            old.unlink()


def link_tree(out: Path) -> None:
    link = '<p><a href="taxon-tree.html">Explore the taxon tree</a></p>'
    for name in ("index.html", "browse.html"):
        path = out / name
        html = path.read_text(encoding="utf-8")
        if link not in html:
            before, end, after = html.partition("</h1>")
            if not end:
                raise ValueError(f"Cannot locate the heading on {name}")
            path.write_text(before + end + "\n" + link + after, encoding="utf-8")


def refresh_published_tree(out: Path) -> None:
    """Refresh this view from the verified native search export between full builds."""
    descriptor = json.loads((out / "index.json").read_text())
    packed = (out / "index.json.gz").read_bytes()
    if descriptor["path"] != "index.json.gz" or hashlib.sha256(packed).hexdigest() != descriptor["sha256"]:
        raise ValueError("Published search index does not match its descriptor")
    records = json.loads(gzip.decompress(packed))
    if len(records) != descriptor["records"]:
        raise ValueError("Record count differs from published index")
    write_tree(out, records)
    link_tree(out)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=refresh_published_tree.__doc__)
    parser.add_argument("pages", type=Path)
    refresh_published_tree(parser.parse_args().pages)
