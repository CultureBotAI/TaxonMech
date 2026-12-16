#!/usr/bin/env python3
"""Render the browsable site under pages/ from data/taxa/.

Generated, committed, and served from `main`, matching the sibling Mech
repos. Regenerate with `just render`; `--check` fails when the committed
output is out of step with the corpus.

Usage:
    python scripts/render_pages.py
    python scripts/render_pages.py --out /tmp/site --check
"""

from __future__ import annotations

import argparse
import csv
import filecmp
import gzip
import hashlib
import io
import json
import re
import shutil
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

from taxonmech.catalogue_content import FACETS, PROFILE, content_vector, static_descriptions, static_strip
from taxonmech.claw_facets.facets import verify
from taxonmech.corpus import REPO_ROOT, TAXA_DIR, load_records
from taxonmech.mechanism_graph import published_graph

TEMPLATES_DIR = REPO_ROOT / "src" / "taxonmech" / "templates"
CONTENT_RELEASE = TEMPLATES_DIR.parent / "claw_facets"
PAGES_DIR = REPO_ROOT / "pages"
BROWSE_PAGE_SIZE = 200
# Sources whose licence requires attribution wherever their metadata is
# published. Their data is rendered inline on taxon records rather than on a
# per-source browser, so the notice belongs on the source-catalogue page.
ATTRIBUTION_MANIFESTS = {
    "AllTheBacteria": REPO_ROOT / "data" / "atb" / "MANIFEST.yaml",
    "StrainInfo": REPO_ROOT / "data" / "straininfo" / "MANIFEST.yaml",
}
STRAIN_HTML_THRESHOLD = 32_000


def gzip_bytes(payload: bytes) -> bytes:
    """Deterministic gzip, including its header across supported Python versions."""
    buffer = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=buffer, mtime=0) as compressed:
        compressed.write(payload)
    return buffer.getvalue()

DOMAIN_BLURB = {
    "BACTERIA": "Species and infraspecific taxa under NCBITaxon:2, "
                "including uncultured and environmental taxa.",
    "ARCHAEA": "Taxa under NCBITaxon:2157.",
    "EUKARYOTA": "Eukaryotic taxa attested by the sources, including taxa without BacDive strains.",
    "VIRUSES": "Viral taxa the sources attest.",
    "OTHER": "Taxa whose lineage places them under none of the four domains.",
}

PREFIX_URL = {
    "NCBITaxon": "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=",
    "GTDB": "https://gtdb.ecogenomic.org/tree?r=",
    "lpsn": "https://lpsn.dsmz.de/taxon/",
    "bacdive": "https://bacdive.dsmz.de/strain/",
    "mediadive.medium": "https://mediadive.dsmz.de/medium/",
    "ncbi.assembly": "https://www.ncbi.nlm.nih.gov/datasets/genome/",
    "gtdb.genome": "https://gtdb.ecogenomic.org/genome?gid=",
    "biosample": "https://www.ncbi.nlm.nih.gov/biosample/",
    "ena.analysis": "https://www.ebi.ac.uk/ena/browser/view/",
    "bioproject": "https://www.ncbi.nlm.nih.gov/bioproject/",
    "patric": "https://www.bv-brc.org/view/Genome/",
    "img.taxon": "https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=",
    "INSDC": "https://www.ncbi.nlm.nih.gov/nuccore/",
    "straininfo.strain": "https://straininfo.dsmz.de/strain/",
    "straininfo.deposit": "https://straininfo.dsmz.de/pass?pass=",
    "PMID": "https://pubmed.ncbi.nlm.nih.gov/",
    "DOI": "https://doi.org/",
    "GO": "http://purl.obolibrary.org/obo/GO_",
    "CHEBI": "http://purl.obolibrary.org/obo/CHEBI_",
    "ENVO": "http://purl.obolibrary.org/obo/ENVO_",
    "UBERON": "http://purl.obolibrary.org/obo/UBERON_",
    "METPO": "https://w3id.org/metpo/",
    "traitmech": "https://w3id.org/traitmech/",
    "habitatmech": "https://w3id.org/habitatmech/",
}


def curie_url(curie: str, root: str = "") -> str | None:
    if not isinstance(curie, str) or ":" not in curie:
        return None
    prefix, local = curie.split(":", 1)
    base = PREFIX_URL.get(prefix)
    if prefix == "GTDB":
        # Inventory CURIEs encode the genus/epithet space as an underscore.
        # GTDB's tree expects that space, but uppercase disambiguation suffixes
        # such as Escherichia_A and coli_A must retain their underscores.
        if local.startswith("s__") and " " not in local[3:]:
            local = "s__" + re.sub(r"_(?=[a-z])", " ", local[3:], count=1)
        local = quote(local, safe="")
    if prefix == "gtdb.genome" and local.startswith(("RS_", "GB_")):
        local = local[3:]
    if prefix == "gold":
        if local.startswith("Go"):
            base = "https://gold.jgi.doe.gov/organism?id="
        elif local.startswith("Gp"):
            base = "https://gold.jgi.doe.gov/project?id="
        elif local.startswith("Ga"):
            base = "https://gold.jgi.doe.gov/analysis_project?id="
    if prefix == "lpsn" and not re.fullmatch(r"[1-9][0-9]*", local):
        # Public LPSN record numbers are stable; placeholders are not resolvable names.
        return None
    return f"{base}{local}" if base else None


def source_attributions() -> list[dict]:
    """Licence and citation for every source whose licence requires attribution.

    Read from each source's own committed MANIFEST.yaml rather than restated
    here, so the published notice cannot drift from the snapshot it describes.
    A manifest that is missing the licence is an error, not a silent omission:
    publishing the metadata without its notice is the thing this prevents.
    """
    attributions = []
    for name, manifest in sorted(ATTRIBUTION_MANIFESTS.items()):
        if not manifest.exists():
            raise FileNotFoundError(
                f"{name} manifest is missing: {manifest}. Its metadata is published on taxon "
                "records and its licence requires attribution.")
        source = (yaml.safe_load(manifest.read_text(encoding="utf-8")) or {}).get("source") or {}
        missing = [key for key in ("license", "license_url") if not source.get(key)]
        if missing:
            raise ValueError(f"{manifest} source is missing {', '.join(missing)}")
        attributions.append({
            "name": name,
            "license": source["license"],
            "license_url": source["license_url"],
            "citation": source.get("citation"),
            "version": source.get("release") or source.get("snapshot"),
        })
    return attributions


def page_name(path: Path) -> str:
    rel = path.relative_to(TAXA_DIR).with_suffix("")
    return "/".join(rel.parts)


def deposit_label(identifier: str) -> str:
    """Display the CURIE's source accession without changing its punctuation."""
    return unquote(identifier.removeprefix("kgmicrobe.strain:"), errors="strict")


def external_url(value: str | None) -> str | None:
    """Source metadata may supply download URLs, but never executable schemes."""
    if not value:
        return None
    try:
        parsed = urlsplit(value)
        return value if parsed.scheme in {"http", "https"} and parsed.netloc else None
    except ValueError:
        return None


def _tsv(path: Path) -> list[dict]:
    csv.field_size_limit(min(sys.maxsize, 2**31 - 1))
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def template_environment() -> Environment:
    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)), autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)
    env.filters["published_graph"] = published_graph
    env.filters["curie_url"] = curie_url
    env.filters["external_url"] = external_url
    env.filters["deposit_label"] = deposit_label
    env.globals.update(content_profile=PROFILE, content_strip=static_strip, content_legend=FACETS.legend())
    env.globals["script_version"] = hashlib.sha256(b"".join(
        path.read_bytes() for path in sorted(TEMPLATES_DIR.glob("*.js")))).hexdigest()[:16]
    return env


def render(out_dir: Path) -> None:
    content_assets = read_content_assets()
    env = template_environment()
    records = load_records()
    by_domain: dict[str, list[dict]] = defaultdict(list)
    index = []
    parents = {}
    with_synonyms = set()
    for _path, doc in records:
        sources = sorted({a["source"] for a in doc.get("source_attestations") or []})
        gtdb_mappings = [m for m in doc.get("taxonomy_mappings") or [] if m.get("source") == "GTDB"]
        entry = {
            "identifier": doc["identifier"],
            "label": doc["label"],
            "rank": doc.get("rank"),
            "domain": doc.get("taxon_domain"),
            "status": doc.get("mapping_status"),
            "page": f"taxon.html?id={doc['identifier']}",
            "sources": sources,
            "strain_count": doc.get("strain_count") or 0,
            "has_type_strain": any(s.get("is_type_strain") for s in doc.get("strains") or []),
            # Source mappings are not a taxon-level inventory of distinct genomes.
            # In particular, a broadMatch may pool unrelated GTDB species.
            "gtdb_mapping_count": len(gtdb_mappings),
            "gtdb_pooled_mapping_count": sum(
                m.get("mapping_predicate") == "skos:broadMatch" for m in gtdb_mappings),
        }
        parents[entry["identifier"]] = doc.get("parent_taxon")
        if doc.get("synonyms"):
            with_synonyms.add(entry["identifier"])
        by_domain[entry["domain"]].append(entry)
        index.append(entry)

    env.globals["taxon_pages"] = {entry["identifier"]: entry["page"] for entry in index}
    env.globals["corpus_records"] = len(index)
    env.globals["corpus_digest"] = hashlib.sha256(
        json.dumps(index, separators=(",", ":"), ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()[:12]
    for entry in index:
        entry["content"] = content_vector(entry["identifier"] in with_synonyms, entry)
    children = defaultdict(list)
    for entry in index:
        parent = parents[entry["identifier"]]
        if parent in env.globals["taxon_pages"] and parent != entry["identifier"]:
            children[parent].append(entry)
    env.globals["taxon_children"] = children

    out_dir.mkdir(parents=True, exist_ok=True)
    from taxonmech.source_catalog import load_manifest
    (out_dir / "sources.html").write_text(env.get_template("sources.html").render(
        catalog=load_manifest(), attributions=source_attributions(), root=""), encoding="utf-8")
    (out_dir / ".nojekyll").write_text("")
    shutil.copy(TEMPLATES_DIR / "style.css", out_dir / "style.css")
    # Vendored byte-identical across the Mech sites: reads localStorage
    # "mech-theme", sets data-theme before paint, injects the toggle button.
    shutil.copy(TEMPLATES_DIR / "theme-toggle.js", out_dir / "theme-toggle.js")
    shutil.copy(TEMPLATES_DIR / "compressed-data.js", out_dir / "compressed-data.js")
    shutil.copy(TEMPLATES_DIR / "taxon-browser.js", out_dir / "taxon-browser.js")
    stage_content_assets(out_dir, content_assets)
    shutil.copy(TEMPLATES_DIR / "taxon-viewer.js", out_dir / "taxon-viewer.js")
    shutil.copytree(TEMPLATES_DIR / "vendor", out_dir / "vendor", dirs_exist_ok=True)

    domains = [
        {"name": d, "count": len(v), "blurb": DOMAIN_BLURB.get(d, ""), "page": f"domain/{d.lower()}.html"}
        for d, v in sorted(by_domain.items())
    ]
    strains = len({s["strain_id"] for _p, d in records for s in d.get("strains") or []})
    typed = [e for e in index if e["has_type_strain"]]
    with_type = len(typed)
    (out_dir / "index.html").write_text(
        env.get_template("index.html").render(domains=domains, total=len(index), strains=strains,
                                              with_type=with_type, root=""),
        encoding="utf-8")
    write_catalogues(env, out_dir, index, typed, by_domain)
    write_search_index(out_dir, index)
    from taxonmech.tree import link_tree, write_tree
    write_tree(out_dir, index)
    link_tree(out_dir)

    write_taxon_data(env, out_dir, records)
    (out_dir / "taxon.html").write_text(
        env.get_template("taxon-viewer.html").render(root=""), encoding="utf-8")
    (out_dir / "map.html").write_text(
        env.get_template("map.html").render(root=""), encoding="utf-8")
    write_corpus_map(out_dir, index)
    # Preserve every previously published taxon URL, including its strain anchor.
    active = {entry["identifier"]: entry["domain"] for entry in index}
    for row in _tsv(REPO_ROOT / "curation/legacy_page_paths.tsv"):
        if row["identifier"] not in active:
            continue
        relative = Path(row["page"])
        if relative.is_absolute() or ".." in relative.parts or relative.parts[0] != "taxa":
            raise ValueError("legacy taxon route leaves the generated taxa directory")
        target = "../" * (len(relative.parts) - 1) + "taxon.html?id=" + row["identifier"]
        source = f"data/taxa/{active[row['identifier']].lower()}/{relative.stem}.yaml"
        path = out_dir / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                        '<meta name="viewport" content="width=device-width, initial-scale=1">'
                        '<title>TaxonMech</title></head><body><main>'
                        f'<a href="{target}">Open the taxon record</a>'
                        '<p><a href="https://github.com/CultureBotAI/TaxonMech/blob/main/'
                        f'{source}">Read the source YAML</a></p></main>'
                        f'<script>location.replace({json.dumps(target)}+location.hash)</script>'
                        '</body></html>\n')
    if hasattr(records, "close"):
        records.close()


def write_corpus_map(out_dir: Path, index: list[dict]) -> None:
    """Publish the 2D text embedding map (corpus_map.json.gz) for map.html."""
    corpus_map_path = REPO_ROOT / "data" / "embeddings" / "corpus_map.json"
    if len(index) > 1000 and corpus_map_path.exists():
        raw = corpus_map_path.read_bytes()
    else:
        n = max(1, len(index))
        points = [
            {
                "id": e["identifier"],
                "label": e["label"],
                "domain": e["domain"],
                "rank": e["rank"],
                "sources": e.get("sources") or [],
                "source_count": len(e.get("sources") or []),
                "strain_count": e.get("strain_count", 0),
                "has_type_strain": bool(e.get("has_type_strain")),
                "page": e["page"],
                "x": round((idx + 0.5) / n, 4),
                "y": round(((idx * 7) % n + 0.5) / n, 4),
            }
            for idx, e in enumerate(index)
        ]
        raw_str = json.dumps({"points": points}, separators=(",", ":"), ensure_ascii=False) + "\n"
        raw = raw_str.encode("utf-8")
    (out_dir / "corpus_map.json.gz").write_bytes(gzip_bytes(raw))


def read_content_assets() -> dict[str, bytes]:
    verify(CONTENT_RELEASE)
    hashes = json.loads((CONTENT_RELEASE / "release.json").read_bytes())["files"]
    assets = {}
    for name in ("record-facets.css", "record-facets.js"):
        assets[name] = (CONTENT_RELEASE / name).read_bytes()
        if hashlib.sha256(assets[name]).hexdigest() != hashes[name]:
            raise ValueError(f"record facet asset changed during generation: {name}")
    return assets


def stage_content_assets(out_dir: Path, assets: dict[str, bytes]) -> None:
    for name, content in assets.items():
        (out_dir / name).write_bytes(content)


def write_search_index(out_dir: Path, index: list[dict]) -> None:
    """Publish the complete search data without an oversized plain JSON blob."""
    payload = (json.dumps(index, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8")
    compressed = gzip_bytes(payload)
    (out_dir / "index.json.gz").write_bytes(compressed)
    (out_dir / "index.json").write_text(json.dumps({
        "format_version": 1, "format": "json.gz", "path": "index.json.gz", "records": len(index),
        "bytes": len(compressed), "sha256": hashlib.sha256(compressed).hexdigest(),
    }, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def taxon_payload(env: Environment, path: Path, doc: dict) -> dict:
    env.filters.setdefault("published_graph", published_graph)
    env.filters.setdefault("deposit_label", deposit_label)
    pages = []
    strains = doc.get("strains") or []
    for offset in range(0, len(strains), 200):
        part = strains[offset:offset + 200]
        pages.append({"html": env.get_template("taxon-strains.html").render(
            r={**doc, "strains": part}, root=""),
                      "anchors": ["strains-" + strain["strain_id"].replace(":", "-") for strain in part]})
    return {"label": doc["label"], "html": env.get_template("taxon-content.html").render(
        r=doc, root="", strain_page_count=len(pages), source_path=str(path.relative_to(REPO_ROOT))),
        "strain_pages": pages}


def write_taxon_data(env: Environment, out_dir: Path, records) -> None:
    """Shard numerically, keeping at most 1,000 taxon records in memory."""
    directory = out_dir / "taxon-details"
    directory.mkdir(exist_ok=True)
    ordered = records.by_identifier() if hasattr(records, "by_identifier") else sorted(
        records, key=lambda item: int(item[1]["identifier"].split(":")[1]))
    bucket, payload = None, {}
    buckets = []

    def flush():
        if payload:
            raw = (json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
            (directory / f"{bucket:04}.json.gz").write_bytes(gzip_bytes(raw))
            buckets.append(f"{bucket:04}")

    for path, doc in ordered:
        identifier = doc["identifier"]
        if not re.fullmatch(r"NCBITaxon:[1-9][0-9]*", identifier):
            raise ValueError("taxon viewer requires an explicit NCBI taxonomy identifier")
        current = int(identifier.split(":")[1]) // 1000
        if current != bucket:
            flush()
            bucket, payload = current, {}
        if identifier in payload:
            raise ValueError("duplicate taxon in publication shard")
        payload[identifier] = taxon_payload(env, path, doc)
    flush()
    (directory / "index.json").write_text(
        json.dumps({"buckets": buckets}, separators=(",", ":")) + "\n", encoding="utf-8")


def write_catalogues(env: Environment, out_dir: Path, index: list[dict], typed: list[dict],
                     by_domain: dict[str, list[dict]]) -> None:
    write_browse_pages(env, out_dir, "browse", index)
    write_browse_pages(env, out_dir, "type-strains", typed, typed=True,
                       page_title="Taxa with a type strain", heading="Taxa with a type strain",
                       lede=f"{len(typed)} records list a BacDive strain whose deposit "
                            "LPSN names as the type strain.")
    for domain, entries in sorted(by_domain.items()):
        write_browse_pages(env, out_dir, f"domain/{domain.lower()}", entries, root="../", domain=domain,
                           page_title=domain.capitalize(), heading=domain.capitalize(),
                           lede=DOMAIN_BLURB.get(domain, ""))


def write_browse_pages(env: Environment, out_dir: Path, stem: str, entries: list[dict],
                       *, root: str = "", domain: str = "", typed: bool = False, **context) -> None:
    """Bound static tables and retain a complete browse route without JavaScript."""
    count = max(1, (len(entries) + BROWSE_PAGE_SIZE - 1) // BROWSE_PAGE_SIZE)
    controls = FACETS.controls(FACETS.counts(r["content"] for r in entries))

    def name(number: int) -> str:
        return f"{stem}{'-' + str(number) if number > 1 else ''}.html"

    for number in range(1, count + 1):
        path = out_dir / name(number)
        path.parent.mkdir(parents=True, exist_ok=True)
        pagination = {"page": number, "pages": count, "total": len(entries),
                      "previous": root + name(number - 1) if number > 1 else "",
                      "next": root + name(number + 1) if number < count else "",
                      "domain": domain, "typed": typed, "size": BROWSE_PAGE_SIZE}
        records = entries[(number - 1) * BROWSE_PAGE_SIZE:number * BROWSE_PAGE_SIZE]
        names = static_descriptions(r["content"] for r in records)
        path.write_text(env.get_template("browse.html").render(
            records=records, root=root, content_controls=controls, content_descriptions=names,
            pagination=pagination, **context), encoding="utf-8")


def _tree_differs(a: Path, b: Path) -> list[str]:
    diffs: list[str] = []

    def walk(cmp: filecmp.dircmp, prefix: str) -> None:
        diffs.extend(f"{prefix}{n}" for n in cmp.left_only + cmp.right_only + cmp.diff_files)
        for name, sub in cmp.subdirs.items():
            walk(sub, f"{prefix}{name}/")

    walk(filecmp.dircmp(a, b), "")
    return diffs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=PAGES_DIR)
    parser.add_argument("--check", action="store_true", help="Render to a temp dir and diff against --out.")
    args = parser.parse_args()

    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            render(Path(tmp))
            if not args.out.exists():
                print(f"{args.out} does not exist; run `just render`", file=sys.stderr)
                return 1
            diffs = _tree_differs(Path(tmp), args.out)
        if diffs:
            print(f"pages/ is stale ({len(diffs)} file(s) differ), e.g. {diffs[:5]}; run `just render`",
                  file=sys.stderr)
            return 1
        print("pages/ is current")
        return 0

    if args.out.exists():
        shutil.rmtree(args.out)
    render(args.out)
    print(f"rendered site under {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
