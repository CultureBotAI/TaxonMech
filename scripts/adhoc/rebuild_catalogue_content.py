"""Rebuild the content-facet listing PR from a published pre-facet TaxonMech snapshot.

2026-12-12. Inputs: the existing gzip index and detail shards. Outputs: new browse
pages, search assets and a size report. Use --bucket for a one-shard canary.
The normal full renderer derives the same three states directly from source YAML.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path

from scripts.build_pages_artifact import MAX_SITE_BYTES
from scripts.render_pages import (
    TEMPLATES_DIR,
    read_content_assets,
    stage_content_assets,
    template_environment,
    write_catalogues,
    write_search_index,
)
from taxonmech.catalogue_content import FACETS, content_vector


def detail_vectors(snapshot: Path, entries: list[dict], buckets: list[str]) -> None:
    """Join each record with its actual published sections, checking identity and counts."""
    pending = {row["identifier"]: row for row in entries}
    if len(pending) != len(entries):
        raise ValueError("Duplicate taxon identifier in the catalogue")
    for bucket in buckets:
        with gzip.open(snapshot / "taxon-details" / f"{bucket}.json.gz", "rt", encoding="utf-8") as handle:
            details = json.load(handle)
        for identifier, detail in details.items():
            row = pending.pop(identifier)
            html = detail["html"]
            mapped = "<tr><td>GTDB</td>" in html.split("<h2>Taxonomy mappings</h2>")[-1].split("</table>")[0]
            if row["label"] != detail["label"] or (row["strain_count"] > 0) != ("<h2>Strains</h2>" in html):
                raise ValueError(f"{identifier} has inconsistent label or strain sections")
            if (row["gtdb_mapping_count"] > 0) != ("<h2>Taxonomy mappings</h2>" in html and mapped):
                raise ValueError(f"{identifier} has inconsistent GTDB mapping coverage")
            row["content"] = content_vector("<strong>Synonyms:</strong>" in html, row)
    if pending:
        raise ValueError(f"{len(pending)} catalogue records lack a published detail")


def rebuild(snapshot: Path, output: Path, bucket: str | None) -> None:
    if snapshot.resolve() == output.resolve():
        raise ValueError("Supply a separate output directory to preserve the reference snapshot")
    content_assets = read_content_assets()
    manifest = json.loads((snapshot / "index.json").read_text())
    compressed = (snapshot / manifest["path"]).read_bytes()
    if hashlib.sha256(compressed).hexdigest() != manifest["sha256"] or len(compressed) != manifest["bytes"]:
        raise ValueError("Source index does not match its manifest")
    entries = json.loads(gzip.decompress(compressed))
    if len(entries) != manifest["records"] or any("content" in row for row in entries):
        raise ValueError("Expected a complete pre-facet index")
    buckets = json.loads((snapshot / "taxon-details/index.json").read_text())["buckets"]
    if bucket:
        if bucket not in buckets:
            raise ValueError("Unpublished bucket")
        buckets = [bucket]
        entries = [row for row in entries if int(row["identifier"].split(":")[1]) // 1000 == int(bucket)]
    env = template_environment()
    env.globals["corpus_records"] = len(entries)
    env.globals["corpus_digest"] = hashlib.sha256(json.dumps(
        entries, separators=(",", ":"), ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]
    baseline_digest = f'<code>{env.globals["corpus_digest"]}</code>'
    if not bucket and baseline_digest not in (snapshot / "browse.html").read_text():
        raise ValueError("Source catalogue digest does not match its browse page")
    detail_vectors(snapshot, entries, buckets)
    by_domain = defaultdict(list)
    for row in entries:
        by_domain[row["domain"]].append(row)
    output.mkdir(parents=True, exist_ok=True)
    stage_content_assets(output, content_assets)
    write_catalogues(env, output, entries, [row for row in entries if row["has_type_strain"]], by_domain)
    write_search_index(output, entries)
    for asset in ["style.css", "taxon-browser.js"]:
        shutil.copyfile(TEMPLATES_DIR / asset, output / asset)
    # Other pages embed a hash of all viewer scripts. Only these three base pages
    # outside the catalogues use versioned assets. Their record content is unchanged.
    for name in ["sources.html", "map.html", "taxon.html"]:
        original = (snapshot / name).read_text()
        updated, n = re.subn(r'((?:compressed-data|taxon-viewer)\.js\?v=)[0-9a-f]{16}',
                             lambda match: match[1] + env.globals["script_version"], original)
        if n != (2 if name == "taxon.html" else 1):
            raise ValueError(f"Unexpected list of versioned assets in {name}")
        (output / name).write_text(updated)
    print(json.dumps({"records": len(entries), "buckets": len(buckets),
                      "vector_counts": Counter(row["content"] for row in entries),
                      "feature_counts": FACETS.counts(row["content"] for row in entries),
                      "index_bytes": (output / "index.json.gz").stat().st_size}, indent=2))
    if not bucket:
        # The deploy artifact uses all files in pages/, including detail shards,
        # historic redirects and compressed evidence. Overlay changed files by path.
        sizes = {p.relative_to(snapshot): p.stat().st_size for p in snapshot.rglob("*") if p.is_file()}
        root_bytes = sum((snapshot.parent / name).stat().st_size for name in [".nojekyll", "index.html"])
        baseline = root_bytes + sum(sizes.values())
        sizes.update({p.relative_to(output): p.stat().st_size for p in output.rglob("*") if p.is_file()})
        result = root_bytes + sum(sizes.values())
        print(f"Full site: {baseline:,} → {result:,} bytes ({MAX_SITE_BYTES:,} limit)")
        if result > MAX_SITE_BYTES:
            raise ValueError("Would exceed the deployment budget")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--bucket")
    args = parser.parse_args()
    rebuild(args.snapshot, args.out, args.bucket)
