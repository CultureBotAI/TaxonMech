"""Refresh the existing compressed record artifacts for TaxonMech PR #71 (2026-12-11).

Input: explicit native YAML paths and their published numeric shards. With
--apply, insert only the figure emitted by the production filter immediately
above its existing edge table. Otherwise verify parity or print graph digests.
"""

import argparse
import gzip
import json
from collections import defaultdict
from html import escape
from pathlib import Path

import yaml
from mechanism_graph import graph_digest, published_graph
from render_pages import PAGES_DIR, gzip_bytes

TABLE = "<table><thead><tr><th>Subject</th><th>Predicate</th><th>Object</th><th>Evidence</th>"


def refresh(shard_path, records, apply):
    shard = json.loads(gzip.decompress(shard_path.read_bytes()))
    changed = False
    for record in records:
        identifier = record["identifier"]
        fragment = shard[identifier]["html"]
        for instance, graph in enumerate(record["causal_graphs"], 1):
            figure = str(published_graph(graph, identifier, instance))
            if not figure:
                raise ValueError(f"{identifier} / {graph['graph_id']} has no matching reviewed figure")
            anchor = f'<h3 id="causal_graphs-{escape(graph["graph_id"], quote=True)}">'
            if fragment.count(anchor) != 1:
                raise ValueError(f"{identifier}: expected one graph section")
            section_start = fragment.index(anchor)
            table_start = fragment.index(TABLE, section_start)
            before_table = fragment[section_start:table_start]
            if before_table.count("<h3") != 1 or "<h2" in before_table:
                raise ValueError(f"{identifier}: edge table is outside its graph section")
            if before_table.endswith(figure):
                continue
            if not apply or '<figure' in before_table:
                raise ValueError(f"{identifier}: stored figure differs from the production renderer")
            fragment = fragment[:table_start] + figure + fragment[table_start:]
            changed = True
        shard[identifier]["html"] = fragment
    if changed:
        raw = (json.dumps(shard, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
        temporary = shard_path.with_suffix(".tmp")
        temporary.write_bytes(gzip_bytes(raw))
        temporary.replace(shard_path)
    print(shard_path.name, len(records), "updated" if changed else "verified")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--digests", action="store_true")
    parser.add_argument("records", type=Path, nargs="+")
    args = parser.parse_args()
    buckets = defaultdict(list)
    for path in args.records:
        with path.open() as file:
            record = yaml.load(file, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        identifier = record["identifier"]
        if args.digests:
            for graph in record["causal_graphs"]:
                print(identifier, graph["graph_id"], graph_digest(graph))
        else:
            bucket = int(identifier.split(":")[1]) // 1000
            buckets[bucket].append(record)
    for bucket, records in buckets.items():
        refresh(PAGES_DIR / "taxon-details" / f"{bucket:04}.json.gz", records, args.apply)


if __name__ == "__main__":
    main()
