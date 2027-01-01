#!/usr/bin/env python3
"""Extract taxon and strain inventories from pinned primary sources and kg-microbe.

TaxonMech does not vendor kg-microbe's multi-gigabyte KGX dumps. It vendors
the *inventories* derived from them — small, reviewable TSVs under
``data/raw/`` that name every taxon the strain-bearing sources speak about,
what each source says, and how much data sits behind it. Those TSVs are the
seed input for ``scripts/seed_from_sources.py``; seeding, validation and tests
run from them without kg-microbe present.

Sources read under the kg-microbe checkout:

* ``data/transformed/gtdb/{nodes,edges}.tsv`` — GTDB species, the assemblies
  under them, and their ``close_match`` / ``broad_match`` edges to NCBI taxa.
* ``data/transformed/lpsn/{nodes,edges}.tsv`` — LPSN names with authority and
  rank, ``close_match`` to NCBI taxa, GTDB species and type-strain deposits,
  ``same_as`` to synonymous names.
* ``data/raw/lpsn_gss.csv`` — original deposit numbers for those LPSN edges.
* ``data/transformed/lpsn_api/{nodes,edges}.tsv`` — nomenclatural status,
  cited publications and INSDC sequence accessions per name.
* ``data/transformed/bacdive/{nodes,edges}.tsv`` — legacy source LPSN links;
  current identities and genomes come from the complete primary v2 capture.
* ``data/raw/gtdb/{bac120,ar53}_metadata.tsv.gz`` — genome and sample/project
  identifiers linked by explicitly recorded culture deposits.
* ``data/transformed/mediadive/edges.tsv`` — growth media per taxon / strain.
* ``data/transformed/gold/edges.tsv`` — GOLD organisms per taxon.
* ``data/transformed/madin_etal/edges.tsv``, ``bactotraits/edges.tsv`` —
  trait assertions per taxon.

Pinned primary NCBI taxonomy and assembly files supply the full prokaryote
backbone and exact culture-deposit assembly assertions. Complete BacDive v2
and BV-BRC captures supply current strain identities and genome metadata.
The official GOLD bulk workbook supplies organism → sequencing project →
analysis relationships. A pinned DSMZ CAFI collection registry validates
culture-deposit authorities and accession formats for GTDB and GOLD joins; both additional
inputs are hashed in the manifest.

The universe includes every primary NCBI bacterial and archaeal taxon,
every target attested by the other sources (including GTDB), and ancestors.
All GTDB mappings, all LPSN names and all current BacDive strains are retained;
unmapped source entries remain native catalog records, without guessed identity.
Primary NCBI and BV-BRC genome metadata supply exact culture-deposit assertions.

Usage
-----
    python3 scripts/extract_source_inventory.py --kg-microbe /path/to/kg-microbe
    python3 scripts/extract_source_inventory.py --dry-run     # counts only, no writes
"""

from __future__ import annotations

import argparse
import csv
import datetime
import gzip
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import sys
from collections import Counter, defaultdict
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import ijson
import yaml

from taxonmech.bacdive_v2 import genome_links as bacdive_genomes
from taxonmech.bacdive_v2 import load_identities as bacdive_identities
from taxonmech.bvbrc import extract_links as bvbrc_links
from taxonmech.genome_sources import CAFI_REGISTRY_PATH, extract_gtdb_strain_genomes
from taxonmech.gold_genomes import extract_gold_genomes
from taxonmech.gold_genomes import validate_projection as validate_gold_projection
from taxonmech.ncbi_assemblies import extract_links as ncbi_assembly_links
from taxonmech.ncbi_assemblies import settings as assembly_settings
from taxonmech.ncbi_taxdump import load_taxdump, prokaryote_taxa
from taxonmech.ncbi_taxdump import settings as ncbi_settings

REPO_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = REPO_ROOT / "data" / "raw"
CONF_PATH = REPO_ROOT / "conf" / "sources.yaml"

MANIFEST_NAME = "MANIFEST.yaml"

# The kg-microbe predicate MediaDive uses for "grows in".
GROWS_IN = "METPO:2000517"

# NCBI domains, for the lineage-derived filesystem bucket.
DOMAIN_ROOTS = {
    "NCBITaxon:2": "BACTERIA",
    "NCBITaxon:2157": "ARCHAEA",
    "NCBITaxon:2759": "EUKARYOTA",
    "NCBITaxon:10239": "VIRUSES",
}

ATTESTING_SOURCES = ("ncbitaxon", "gtdb", "bacdive", "lpsn", "mediadive", "gold", "madin_etal", "bactotraits")

_STRAIN_NAME = re.compile(r"^bacdive_(?P<id>\d+) (?:as (?P<designation>.+?) of|strain of) NCBITaxon:\d+$")
_LPSN_GSS = "data/raw/lpsn_gss.csv"
_LPSN_URL_RANK = re.compile(r"^https://lpsn\.dsmz\.de/(?P<rank>[a-z]+)/")
_ASSEMBLY_ACCESSION = re.compile(r"GC[AF]_[0-9]{9}(?:\.[1-9][0-9]*)?")
LINK_EVIDENCE_FIELDS = [
    "source_field", "matched_strain_id", "source_strain_identifiers", "source_strain_field",
    "source_organism_id", "source_project_id",
]
GOLD_WORKBOOK_URL = "https://gold.jgi.doe.gov/download?mode=site_excel"
ASSEMBLY_FIELDS = [
    "strain_id", "assembly_id", "source", "source_id", "source_reference_id",
    "assembly_level", "assembly_name", "taxon_id",
] + LINK_EVIDENCE_FIELDS
GENOME_RECORD_FIELDS = [
    "strain_id", "genome_id", "source_database", "source", "source_id", "source_reference_id",
    "assembly_level", "genome_name", "taxon_id",
] + LINK_EVIDENCE_FIELDS
RELATED_RECORD_FIELDS = [
    "strain_id", "record_id", "record_type", "source", "source_id", "source_reference_id",
    "taxon_id", "record_name",
] + LINK_EVIDENCE_FIELDS
GENOME_RECORD_DATABASES = {
    "patric": ("patric", re.compile(r"[0-9]+\.[0-9]+")),
    "img": ("img.taxon", re.compile(r"[0-9]+")),
}


# csv's default field-size limit (128 KiB) is smaller than some kg-microbe
# synonym cells. Raise it to the platform maximum rather than letting the
# reader raise mid-stream on one long row.
def _raise_csv_limit() -> None:
    limit = sys.maxsize
    while True:
        try:
            csv.field_size_limit(limit)
            return
        except OverflowError:
            limit //= 2


_raise_csv_limit()


def read_tsv(path: Path) -> Iterator[dict[str, str]]:
    """Stream a KGX-style TSV as dicts. Raises if the file is missing."""
    if not path.exists():
        raise FileNotFoundError(f"required source file not found: {path}")
    with path.open(newline="", encoding="utf-8") as fh:
        yield from csv.DictReader(fh, delimiter="\t")


def write_tsv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t",
                                extrasaction="raise", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: ("" if row.get(k) is None else row.get(k)) for k in fieldnames})


def sha256_of(path: Path, chunk: int = 1 << 20) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        while block := fh.read(chunk):
            digest.update(block)
    return digest.hexdigest()


def joined(values) -> str:
    return "|".join(sorted(set(v for v in values if v)))


# ---------------------------------------------------------------------------
# NCBI Taxonomy
# ---------------------------------------------------------------------------

def load_ncbitaxon(kgm: Path) -> tuple[dict[str, dict[str, Any]], dict[str, str]]:
    """Return (nodes, parents): every NCBI taxon's label and GC_ID, and its parent."""
    nodes: dict[str, dict[str, Any]] = {}
    for row in read_tsv(kgm / "data/transformed/ontologies/ncbitaxon_nodes.tsv"):
        tid = row["id"]
        if not tid.startswith("NCBITaxon:"):
            continue
        gc = ""
        for xref in (row.get("xref") or "").split("|"):
            if xref.startswith("GC_ID:"):
                gc = xref.split(":", 1)[1]
        nodes[tid] = {"label": row.get("name") or "", "genetic_code": gc}
    parents: dict[str, str] = {}
    for row in read_tsv(kgm / "data/transformed/ontologies/ncbitaxon_edges.tsv"):
        if row["predicate"] == "biolink:subclass_of" and row["subject"].startswith("NCBITaxon:"):
            parents[row["subject"]] = row["object"]
    return nodes, parents


def load_ranks_and_synonyms(db_path: Path) -> tuple[dict[str, str], dict[str, dict[str, list[str]]]]:
    """Read has_rank and typed synonyms from the semantic-sql NCBITaxon build.

    The KGX transform carries neither rank nor synonym scope, and both are what
    make a taxon record readable, so these fields come directly from the raw
    (non-transformed) kg-microbe input.
    """
    if not db_path.exists():
        raise FileNotFoundError(
            f"NCBITaxon semantic-sql build not found: {db_path} (needed for ranks)"
        )
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        ranks: dict[str, str] = {}
        for subject, obj in conn.execute(
            "SELECT subject, object FROM statements WHERE predicate='obo:ncbitaxon#has_rank'"
        ):
            ranks[subject] = _rank_enum(obj)
        synonyms: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
        for pred, scope in (("oio:hasExactSynonym", "EXACT_SYNONYM"),
                            ("oio:hasRelatedSynonym", "RELATED_SYNONYM"),
                            ("oio:hasBroadSynonym", "BROAD_SYNONYM")):
            for subject, value in conn.execute(
                "SELECT subject, value FROM statements WHERE predicate=?", (pred,)
            ):
                if value:
                    synonyms[subject][scope].append(value)
    finally:
        conn.close()
    return ranks, synonyms


def _rank_enum(value: str) -> str:
    """``NCBITaxon:species`` -> ``SPECIES``; ``obo:NCBITaxon#_species_group`` -> ``SPECIES_GROUP``."""
    local = value.rsplit(":", 1)[-1]
    local = local.split("#_", 1)[-1] if "#_" in local else local
    return local.upper()


def ancestors_of(taxa: set[str], parents: dict[str, str]) -> set[str]:
    out: set[str] = set()
    for tid in taxa:
        cur = parents.get(tid)
        while cur and cur not in out:
            out.add(cur)
            cur = parents.get(cur)
    return out


# ---------------------------------------------------------------------------
# Attesting sources
# ---------------------------------------------------------------------------

def extract_bacdive_genomes(
    path: Path, strain_ids: set[str],
) -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]]]:
    """Return NCBI assembly links, other genome-record links, and exclusions.

    Read only ``Genome sequences``. NCBI assembly accessions stay primary;
    PATRIC and IMG genome records retain their own namespaces and source
    database. 16S, chromosome sequence and WGS project accessions are excluded.
    PATRIC IDs are strings, not decimal numbers or NCBI assembly versions.
    Keep missing versions missing, and never manufacture a GCF from a GCA.
    A row is an assertion by BacDive, not proof of identical isolates or an
    equivalence between the assembly and the strain's culture deposits.
    """
    rows: dict[tuple[str, ...], dict[str, str]] = {}
    record_rows: dict[tuple[str, ...], dict[str, str]] = {}
    dropped = []
    with path.open("rb") as fh:
        events = ijson.parse(fh)
        if next(events, None) != ("", "start_array", None):
            raise ValueError("BacDive source must be a JSON array of strain records")
        for record in ijson.items(events, "item"):
            if not isinstance(record, dict):
                raise ValueError("BacDive strain record must be an object")
            sequences = record.get("Sequence information")
            if sequences is None:
                continue
            if not isinstance(sequences, dict):
                raise ValueError("BacDive Sequence information must be an object")
            genomes = sequences.get("Genome sequences")
            if genomes is None:
                continue
            if isinstance(genomes, dict):
                genomes = [genomes]
            if not isinstance(genomes, list) or any(not isinstance(g, dict) for g in genomes):
                raise ValueError("BacDive Genome sequences must contain genome objects")
            for genome in genomes:
                raw_accession = genome.get("accession")
                accession = str(raw_accession or "").strip()
                database = genome.get("database") or ""
                is_record = database in GENOME_RECORD_DATABASES
                if is_record:
                    prefix, accession_pattern = GENOME_RECORD_DATABASES[database]
                    kind = "bacdive_genome_record"
                elif accession.startswith(("GCA_", "GCF_")):
                    prefix, accession_pattern = "ncbi.assembly", _ASSEMBLY_ACCESSION
                    kind = "bacdive_assembly"
                else:
                    continue
                bid = str((record.get("General") or {}).get("BacDive-ID") or "")
                if not bid.isdigit():
                    raise ValueError(f"genome {accession}: missing or invalid BacDive-ID {bid!r}")
                sid = f"kgmicrobe.strain:bacdive_{bid}"
                reason = ""
                if not isinstance(raw_accession, str) or not accession_pattern.fullmatch(accession):
                    reason = (f"malformed {database} genome identifier in BacDive Genome sequences; "
                              "expected a string accession" if is_record else
                              "malformed NCBI assembly accession in BacDive Genome sequences")
                elif sid not in strain_ids:
                    reason = "BacDive strain absent from bacdive_strains.tsv"
                if reason:
                    dropped.append({"kind": kind, "id": f"{sid}/{prefix}:{accession}" if is_record
                                    else f"{sid}/{accession}",
                                    "reason": reason})
                    continue
                taxon = str(genome.get("NCBI tax ID") or "")
                ref = str(genome.get("@ref") or "")
                if taxon and not taxon.isdigit():
                    raise ValueError(f"{sid}/{accession}: invalid NCBI tax ID {taxon!r}")
                if ref and not ref.isdigit():
                    raise ValueError(f"{sid}/{accession}: invalid BacDive reference ID {ref!r}")
                row = {
                    "strain_id": sid,
                    "genome_id" if is_record else "assembly_id": f"{prefix}:{accession}",
                    **({"source_database": database} if is_record else {}),
                    "source": "BACDIVE",
                    "source_id": f"bacdive:{bid}",
                    "source_reference_id": ref,
                    "assembly_level": str(genome.get("assembly level") or ""),
                    "genome_name" if is_record else "assembly_name": str(genome.get("description") or ""),
                    "taxon_id": f"NCBITaxon:{taxon}" if taxon else "",
                }
                # Deduplicate only identical assertions. Distinct references,
                # versions and conflicting source metadata remain visible.
                target, fields = (record_rows, GENOME_RECORD_FIELDS) if is_record else (rows, ASSEMBLY_FIELDS)
                target[tuple(row.get(field, "") for field in fields)] = row
    return ([rows[key] for key in sorted(rows)], [record_rows[key] for key in sorted(record_rows)],
            sorted(dropped, key=lambda r: (r["id"], r["reason"])))


def extract_bacdive_assemblies(
    path: Path, strain_ids: set[str],
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Compatibility view of the NCBI assembly inventory and its exclusions."""
    assemblies, _records, dropped = extract_bacdive_genomes(path, strain_ids)
    return assemblies, [r for r in dropped if r["kind"] == "bacdive_assembly"]


def extract_bacdive(kgm: Path) -> tuple[dict[str, dict[str, Any]], dict[str, set[str]]]:
    """Return (strains, cc_parents).

    ``strains`` is keyed on the ``kgmicrobe.strain:bacdive_N`` id and carries
    the parsed designation, NCBI and LPSN parents, and culture-collection
    deposits (the ``kgmicrobe.strain:DSM-...`` ids it ``close_match``es).
    ``cc_parents`` maps a culture-collection strain id to its NCBI parents, so
    a type strain LPSN names can be placed even when no BacDive entry links
    it.
    """
    strains: dict[str, dict[str, Any]] = {}
    for row in read_tsv(kgm / "data/transformed/bacdive/nodes.tsv"):
        sid = row["id"]
        if not sid.startswith("kgmicrobe.strain:bacdive_"):
            continue
        name = row.get("name") or ""
        m = _STRAIN_NAME.match(name)
        strains[sid] = {
            "strain_id": sid,
            "bacdive_id": m.group("id") if m else sid.rsplit("_", 1)[-1],
            "designation": (m.group("designation") or "") if m else name,
            "taxon_ids": set(),
            "lpsn_ids": set(),
            "culture_collection_ids": set(),
            "medium_count": 0,
        }
    cc_parents: dict[str, set[str]] = defaultdict(set)
    for row in read_tsv(kgm / "data/transformed/bacdive/edges.tsv"):
        subject, predicate, obj = row["subject"], row["predicate"], row["object"]
        if not subject.startswith("kgmicrobe.strain:"):
            continue
        if subject in strains:
            if predicate == "biolink:subclass_of" and obj.startswith("NCBITaxon:"):
                strains[subject]["taxon_ids"].add(obj)
            elif predicate == "biolink:subclass_of" and obj.startswith("lpsn:"):
                strains[subject]["lpsn_ids"].add(obj)
            elif predicate == "biolink:close_match" and obj.startswith("kgmicrobe.strain:"):
                strains[subject]["culture_collection_ids"].add(obj)
        elif predicate == "biolink:subclass_of" and obj.startswith("NCBITaxon:"):
            cc_parents[subject].add(obj)
    return strains, cc_parents


def extract_mediadive(kgm: Path) -> tuple[dict[str, set[str]], Counter]:
    """Return (media per taxon, media count per strain)."""
    taxon_media: dict[str, set[str]] = defaultdict(set)
    strain_media: Counter = Counter()
    for row in read_tsv(kgm / "data/transformed/mediadive/edges.tsv"):
        if row["predicate"] != GROWS_IN:
            continue
        subject, obj = row["subject"], row["object"]
        if subject.startswith("NCBITaxon:"):
            taxon_media[subject].add(obj)
        elif subject.startswith("kgmicrobe.strain:"):
            strain_media[subject] += 1
    return taxon_media, strain_media


def count_subjects_by_object(path: Path, subject_prefix: str, predicate: str) -> Counter:
    counts: Counter = Counter()
    for row in read_tsv(path):
        if row["predicate"] == predicate and row["subject"].startswith(subject_prefix) \
                and row["object"].startswith("NCBITaxon:"):
            counts[row["object"]] += 1
    return counts


def count_taxon_subjects(path: Path) -> Counter:
    counts: Counter = Counter()
    for row in read_tsv(path):
        if row["subject"].startswith("NCBITaxon:"):
            counts[row["subject"]] += 1
    return counts


TRAIT_EDGE_FIELDS = [
    "taxon_id", "predicate", "object_id", "relation", "source",
    "publications", "primary_knowledge_source", "aggregator_knowledge_source",
]


def extract_taxon_trait_edges(path: Path, source: str) -> list[dict[str, str]]:
    """Extract granular per-taxon trait, substrate, habitat, or medium assertions from a KGX edges.tsv.

    Preserves each NCBI taxon's predicate, object CURIE (e.g. ``METPO:*``,
    ``ENVO:*``, ``CHEBI:*``, ``GO:*``, ``mediadive.medium:*``), relation, and
    literature/knowledge-source provenance without collapsing multiple edges per
    taxon into a single count (#78, ``taxonmech-infra-0002``).
    """
    seen: dict[tuple[str, ...], dict[str, str]] = {}
    for row in read_tsv(path):
        subject = (row.get("subject") or "").strip()
        if not subject.startswith("NCBITaxon:"):
            continue
        predicate = (row.get("predicate") or "").strip()
        obj = (row.get("object") or "").strip()
        if not predicate or not obj:
            continue
        entry = {
            "taxon_id": subject,
            "predicate": predicate,
            "object_id": obj,
            "relation": (row.get("relation") or "").strip(),
            "source": source,
            "publications": joined((row.get("publications") or "").split("|")),
            "primary_knowledge_source": (row.get("primary_knowledge_source") or "").strip(),
            "aggregator_knowledge_source": (row.get("aggregator_knowledge_source") or "").strip(),
        }
        key = tuple(entry[f] for f in TRAIT_EDGE_FIELDS)
        seen[key] = entry
    return [
        seen[k]
        for k in sorted(
            seen,
            key=lambda k: (int(k[0].split(":")[1]) if k[0].split(":")[1].isdigit() else 0, k),
        )
    ]


def _lpsn_type_tokens(value: str) -> frozenset[str]:
    """Ignore only spacing and list order when comparing deposit declarations."""
    tokens = set()
    for part in re.split(r"[=;,]", value):
        token = " ".join(part.split())
        if token:
            tokens.add(re.sub(r"^([A-Z]+) ?([:-]) ?(?=[0-9])", r"\1\2", token))
    return frozenset(tokens)


def _read_lpsn_types(path: Path, required: set[str]) -> dict[str, frozenset[str]]:
    """Validate the entire GSS snapshot before changing any KGX deposits."""
    types: dict[str, frozenset[str]] = {}
    first_row: dict[str, int] = {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle, strict=True)
        try:
            header = [field.strip() for field in next(reader, [])]
            for field in ("record_no", "nomenclatural_type"):
                if header.count(field) != 1:
                    raise ValueError(f"{path}:1: expected exactly one {field} header")
            number, material = header.index("record_no"), header.index("nomenclatural_type")
            for row in reader:
                where = f"{path}:{reader.line_num}"
                if len(row) != len(header):
                    raise ValueError(f"{where}: expected {len(header)} fields, got {len(row)}")
                record = row[number].strip()
                if not record:
                    raise ValueError(f"{where}: empty record_no")
                lid = f"lpsn:{record}"
                tokens = _lpsn_type_tokens(row[material])
                if lid in types and tokens != types[lid]:
                    raise ValueError(
                        f"{where}: conflicting nomenclatural_type for {lid} (first row {first_row[lid]})"
                    )
                first_row.setdefault(lid, reader.line_num)
                types[lid] = tokens
        except csv.Error as exc:
            raise ValueError(f"{path}:{reader.line_num}: invalid GSS CSV: {exc}") from exc

    missing = required - types.keys()
    if missing:
        raise ValueError(f"{path}:{reader.line_num}: end of file without source row for {min(missing)}")
    return types


def _restore_lpsn_deposit_numbers(path: Path, names: dict[str, dict[str, Any]]) -> None:
    """Expand a KGX stem only when its LPSN row gives one unambiguous decimal."""
    required = {lid for lid, name in names.items() if name["type_strain_ids"]}
    types = _read_lpsn_types(path, required)
    for lid in required:
        ids = names[lid]["type_strain_ids"]
        suffixes: dict[str, set[str]] = defaultdict(set)
        for token in types[lid]:
            # Include bare stems and unparseable tails in the ambiguity check.
            # Filtering them out first could make a different suffix look unique.
            match = re.fullmatch(r"([A-Z]+)[ :-]([0-9]+)(.*)", token)
            if match:
                collection, number, tail = match.groups()
                stem = f"kgmicrobe.strain:{collection}-{number}"
                if stem in ids:
                    suffixes[stem].add(tail)
        for stem, tails in suffixes.items():
            if len(tails) == 1:
                (tail,) = tails
                if re.fullmatch(r"(?:\.[0-9]+)+", tail):
                    ids.remove(stem)
                    ids.add(stem + tail)


def extract_lpsn(kgm: Path) -> dict[str, dict[str, Any]]:
    names: dict[str, dict[str, Any]] = {}
    for row in read_tsv(kgm / "data/transformed/lpsn/nodes.tsv"):
        lid = row["id"]
        if not lid.startswith("lpsn:"):
            continue
        url = row.get("xref") or ""
        m = _LPSN_URL_RANK.match(url)
        names[lid] = {
            "lpsn_id": lid,
            "name": row.get("name") or "",
            "rank": m.group("rank").upper() if m else "",
            "authority": row.get("description") or "",
            "url": url,
            "deprecated": "1" if (row.get("deprecated") or "").strip().lower() == "true" else "0",
            "status": "",
            "validly_published": "",
            "legitimate": "",
            "is_correct_name": "",
            "parent_lpsn_id": "",
            "ncbitaxon_ids": set(),
            "gtdb_ids": set(),
            "type_strain_ids": set(),
            "synonym_of": set(),
            "synonyms": set(),
            "publications": set(),
            "sequence_accessions": set(),
        }
    for row in read_tsv(kgm / "data/transformed/lpsn/edges.tsv"):
        subject, predicate, obj = row["subject"], row["predicate"], row["object"]
        entry = names.get(subject)
        if entry is None:
            continue
        if predicate == "biolink:subclass_of" and obj.startswith("lpsn:"):
            entry["parent_lpsn_id"] = obj
        elif predicate == "biolink:close_match":
            if obj.startswith("NCBITaxon:"):
                entry["ncbitaxon_ids"].add(obj)
            elif obj.startswith("GTDB:"):
                entry["gtdb_ids"].add(obj)
            elif obj.startswith("kgmicrobe.strain:"):
                entry["type_strain_ids"].add(obj)
        elif predicate == "biolink:same_as" and obj.startswith("lpsn:"):
            # kg-microbe emits same_as from the deprecated name to the correct
            # one, so the correct name only learns its synonyms from the
            # reverse index (#3).
            entry["synonym_of"].add(obj)
            if obj in names:
                names[obj]["synonyms"].add(subject)
    _restore_lpsn_deposit_numbers(kgm / _LPSN_GSS, names)
    # The API transform adds status, publications and sequence accessions.
    api_nodes = kgm / "data/transformed/lpsn_api/nodes.tsv"
    api_edges = kgm / "data/transformed/lpsn_api/edges.tsv"
    if api_nodes.exists():
        for row in read_tsv(api_nodes):
            entry = names.get(row["id"])
            if entry is None or row.get("category") != "biolink:OrganismTaxon":
                continue
            status = row.get("description") or ""
            entry["status"] = status
            entry["validly_published"] = "1" if "validly published" in status else "0"
            entry["legitimate"] = "1" if status.startswith("legitimate=True") else "0"
            entry["is_correct_name"] = "1" if "correct name" in status else "0"
        for row in read_tsv(api_edges):
            entry = names.get(row["subject"])
            if entry is None:
                continue
            obj = row["object"]
            if row["predicate"] == "biolink:close_match":
                if obj.startswith(("doi:", "PMID:")):
                    entry["publications"].add(obj)
                elif obj.startswith("INSDC:"):
                    entry["sequence_accessions"].add(obj)
            elif row["predicate"] == "biolink:same_as" and obj in names:
                # The API transform carries same_as pairs the main transform
                # lacks; a target the main transform does not name cannot
                # supply a synonym label and is skipped (#3).
                entry["synonym_of"].add(obj)
                names[obj]["synonyms"].add(row["subject"])
    return names


def extract_gtdb(kgm: Path) -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    """Return (species nodes with parent + genome count, mapping rows to NCBI)."""
    species: dict[str, dict[str, Any]] = {}
    for row in read_tsv(kgm / "data/transformed/gtdb/nodes.tsv"):
        gid = row["id"]
        if gid.startswith("GTDB:s__"):
            species[gid] = {"label": row.get("name") or gid.split(":", 1)[1], "parent": "", "genomes": 0}
    mappings: list[dict[str, Any]] = []
    for row in read_tsv(kgm / "data/transformed/gtdb/edges.tsv"):
        subject, predicate, obj = row["subject"], row["predicate"], row["object"]
        if predicate == "biolink:subclass_of":
            if subject.startswith("ncbi.assembly:") and obj in species:
                species[obj]["genomes"] += 1
            elif subject in species and obj.startswith("GTDB:"):
                species[subject]["parent"] = obj
        elif predicate in ("biolink:close_match", "biolink:broad_match") and subject in species \
                and obj.startswith("NCBITaxon:"):
            mappings.append({"gtdb_id": subject, "ncbitaxon_id": obj,
                             "predicate": row.get("relation") or predicate})
    return species, mappings


# ---------------------------------------------------------------------------
# Manifest
# ---------------------------------------------------------------------------

def git_head(path: Path) -> str:
    try:
        out = subprocess.run(["git", "rev-parse", "HEAD"], cwd=path, check=True,
                             capture_output=True, text=True, timeout=10).stdout.strip()
        return f"kg-microbe@{out}"
    except (OSError, subprocess.SubprocessError):
        return "kg-microbe@unknown"


def describe_input(kgm: Path, relative: str) -> dict[str, Any]:
    path = kgm / relative
    stat = path.stat()
    return {
        "path": relative,
        "bytes": stat.st_size,
        "mtime": datetime.datetime.fromtimestamp(stat.st_mtime, datetime.timezone.utc)
        .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sha256": sha256_of(path),
    }


def _unhashed_input(kgm: Path, relative: str) -> dict[str, Any]:
    path = kgm / relative
    stat = path.stat()
    return {
        "path": relative, "bytes": stat.st_size,
        "mtime": datetime.datetime.fromtimestamp(stat.st_mtime, datetime.timezone.utc)
        .strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def _extracted_at(previous_manifest: Path, inputs: list[dict[str, Any]]) -> str:
    """The data's timestamp, not the run's.

    Every record's seed event is stamped with this value, so a wall-clock
    stamp turns a re-extraction of unchanged data into a corpus-wide diff
    (#4). When the previous manifest hashed the same inputs to the same
    digests, the data has not changed and neither does its timestamp.
    """
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not previous_manifest.exists() or any("sha256" not in i for i in inputs):
        return now
    previous = yaml.safe_load(previous_manifest.read_text(encoding="utf-8")) or {}
    old = {(i.get("path"), i.get("sha256")) for i in previous.get("inputs", []) if i.get("sha256")}
    new = {(i["path"], i["sha256"]) for i in inputs}
    if old == new and previous.get("extracted_at"):
        return str(previous["extracted_at"])
    return now


def describe_output(path: Path) -> dict[str, Any]:
    with path.open(newline="", encoding="utf-8") as fh:
        rows = sum(1 for _ in csv.reader(fh, delimiter="\t")) - 1
    return {"path": path.name, "rows": rows, "bytes": path.stat().st_size, "sha256": sha256_of(path)}


def resolve_kg_microbe(flag: str | None) -> Path:
    if flag:
        return Path(flag).expanduser().resolve()
    env = os.environ.get("KG_MICROBE_ROOT")
    if env:
        return Path(env).expanduser().resolve()
    conf = yaml.safe_load(CONF_PATH.read_text(encoding="utf-8")) or {}
    root = conf.get("kg_microbe_root")
    if not root:
        raise SystemExit("no kg-microbe checkout configured: pass --kg-microbe, set KG_MICROBE_ROOT, "
                         "or set kg_microbe_root in conf/sources.yaml")
    return Path(root).expanduser().resolve()


INPUTS = [
    "data/transformed/gtdb/nodes.tsv",
    "data/transformed/gtdb/edges.tsv",
    "data/transformed/lpsn/nodes.tsv",
    "data/transformed/lpsn/edges.tsv",
    _LPSN_GSS,
    "data/transformed/lpsn_api/nodes.tsv",
    "data/transformed/lpsn_api/edges.tsv",
    "data/transformed/bacdive/nodes.tsv",
    "data/transformed/bacdive/edges.tsv",
    "data/raw/gtdb/bac120_metadata.tsv.gz",
    "data/raw/gtdb/ar53_metadata.tsv.gz",
    "data/transformed/mediadive/edges.tsv",
    "data/transformed/gold/edges.tsv",
    "data/transformed/madin_etal/edges.tsv",
    "data/transformed/bactotraits/edges.tsv",
]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--kg-microbe", help="Path to a kg-microbe checkout.")
    parser.add_argument("--out", type=Path, default=RAW_DIR, help="Where to write the inventories.")
    parser.add_argument("--gold-workbook", type=Path,
                        help="Official GOLD bulk workbook; defaults to data/source_snapshots/goldData.xlsx.")
    parser.add_argument("--dry-run", action="store_true", help="Report counts without writing files.")
    parser.add_argument("--skip-input-hashes", action="store_true",
                        help="Do not sha256 the large upstream inputs. "
                             "The manifest then records bytes and mtime only; use for a dry-run.")
    args = parser.parse_args(argv)

    kgm = resolve_kg_microbe(args.kg_microbe)
    gold_workbook = (args.gold_workbook or Path(os.environ.get(
        "GOLD_WORKBOOK", str(REPO_ROOT / "data/source_snapshots/goldData.xlsx"),
    ))).expanduser().resolve()
    if not gold_workbook.is_file():
        raise SystemExit(f"missing GOLD source workbook: {gold_workbook}; download {GOLD_WORKBOOK_URL} "
                         "and pass --gold-workbook or set GOLD_WORKBOOK")
    print(f"kg-microbe checkout: {kgm} ({git_head(kgm)})")
    for relative in INPUTS:
        if not (kgm / relative).exists():
            raise SystemExit(f"missing input: {kgm / relative}")

    print("reading NCBI Taxonomy ...", flush=True)
    ncbi_config = ncbi_settings()
    ncbi_path = REPO_ROOT / ncbi_config["path"]
    nodes, parents, ranks, synonyms, redirects, type_material = load_taxdump(
        ncbi_path, expected_sha256=ncbi_config["sha256"])
    prokaryotes = prokaryote_taxa(parents, nodes)
    # Retain retired identifiers from the preceding inventory as deprecated
    # records. Their old source values remain pinned; IDs are never reused.
    prior_path = REPO_ROOT / "data/ncbi/prior-taxonomy.tsv.gz"
    prior_metadata = json.loads((REPO_ROOT / "data/ncbi/PRIOR_SOURCE.json").read_text())
    if sha256_of(prior_path) != prior_metadata["sha256"]:
        raise ValueError("prior NCBI taxonomy differs from its retirement-evidence pin")
    with gzip.open(prior_path, "rt", encoding="utf-8") as handle:
        retired = {row["taxon_id"]: row for row in csv.DictReader(handle, delimiter="\t")
                   if row["taxon_id"] not in nodes}
    for tid, row in retired.items():
        nodes[tid] = {"label": row["label"], "genetic_code": row["genetic_code"]}
        ranks[tid] = row["rank"]
        if row["parent_id"]:
            parents[tid] = row["parent_id"]
        synonyms[tid] = {scope: row[column].split("|") for scope, column in (
            ("EXACT_SYNONYM", "exact_synonyms"), ("RELATED_SYNONYM", "related_synonyms"),
            ("BROAD_SYNONYM", "broad_synonyms")) if row[column]}
    print(f"  {len(nodes)} taxa, {len(parents)} subclass edges")
    print(f"  {len(ranks)} ranks, {len(synonyms)} taxa with typed synonyms")

    print("reading BacDive ...", flush=True)
    previous_strains, _previous_parents = extract_bacdive(kgm)
    bacdive_dir = REPO_ROOT / "data/bacdive"
    strains, cc_parents = bacdive_identities(bacdive_dir, previous_strains)
    print(f"  {len(strains)} BacDive strains, {len(cc_parents)} culture-collection ids with parents")
    print("reading MediaDive, GOLD, Madin, BactoTraits ...", flush=True)
    taxon_media, strain_media = extract_mediadive(kgm)
    for sid, n in strain_media.items():
        if sid in strains:
            strains[sid]["medium_count"] = n
    gold = count_subjects_by_object(kgm / "data/transformed/gold/edges.tsv", "gold:Go", "biolink:subclass_of")
    madin = count_taxon_subjects(kgm / "data/transformed/madin_etal/edges.tsv")
    bacto = count_taxon_subjects(kgm / "data/transformed/bactotraits/edges.tsv")
    print("reading LPSN ...", flush=True)
    lpsn = extract_lpsn(kgm)
    print(f"  {len(lpsn)} LPSN names")
    print("reading GTDB ...", flush=True)
    gtdb_species, gtdb_mappings = extract_gtdb(kgm)
    print(f"  {len(gtdb_species)} GTDB species, {len(gtdb_mappings)} mappings to NCBI")

    # --- the universe -----------------------------------------------------
    attested: dict[str, set[str]] = defaultdict(set)
    for tid in prokaryotes:
        attested[tid].add("ncbitaxon")
    for mapping in gtdb_mappings:
        attested[mapping["ncbitaxon_id"]].add("gtdb")
    for tid, row in retired.items():
        attested[tid].update(row["attested_by"].split("|") if row["attested_by"] else [])
    for strain in strains.values():
        for tid in strain["taxon_ids"]:
            attested[tid].add("bacdive")
    for tids in cc_parents.values():
        for tid in tids:
            attested[tid].add("bacdive")
    for entry in lpsn.values():
        for tid in entry["ncbitaxon_ids"]:
            attested[tid].add("lpsn")
    for tid in taxon_media:
        attested[tid].add("mediadive")
    for tid in gold:
        attested[tid].add("gold")
    for tid in madin:
        attested[tid].add("madin_etal")
    for tid in bacto:
        attested[tid].add("bactotraits")
    dropped_rows: list[dict[str, Any]] = []
    unknown = sorted(t for t in attested if t not in nodes)
    for t in unknown:
        dropped_rows.append({"kind": "attested_taxon", "id": t,
                             "reason": "not in pinned NCBI taxonomy; retained in source inventory"})
    if unknown:
        print(f"  WARNING: {len(unknown)} source taxon IDs are absent from pinned NCBI taxonomy "
              f"(e.g. {unknown[:3]}); native assertions remain inventoried", file=sys.stderr)
        for t in unknown:
            attested.pop(t)
    dropped_attested = len(unknown)
    core = {tid for tid, sources in attested.items() if sources}
    lineage = ancestors_of(core | set(retired), parents)
    retired_context = set(retired) - core - lineage
    universe = core | lineage | retired_context
    print(f"\nuniverse: {len(core)} attested taxa + {len(lineage - core)} ancestors "
          f"+ {len(retired_context)} retired context entries = {len(universe)}")
    for source in ATTESTING_SOURCES:
        print(f"  attested by {source:12s} {sum(1 for s in attested.values() if source in s):7d}")

    # --- rows -------------------------------------------------------------
    taxa_rows = []
    for tid in sorted(universe, key=lambda t: int(t.split(":")[1])):
        syn = synonyms.get(tid, {})
        taxa_rows.append({
            "taxon_id": tid,
            "label": nodes[tid]["label"],
            "rank": ranks.get(tid, "NO_RANK"),
            "parent_id": parents.get(tid, ""),
            "genetic_code": nodes[tid]["genetic_code"],
            "exact_synonyms": joined(syn.get("EXACT_SYNONYM", [])),
            "related_synonyms": joined(syn.get("RELATED_SYNONYM", [])),
            "broad_synonyms": joined(syn.get("BROAD_SYNONYM", [])),
            "attested_by": "|".join(s for s in ATTESTING_SOURCES if s in attested.get(tid, ())),
            "retired_into": redirects.get(tid, "deleted") if tid in retired else "",
            "taxonomy_snapshot": (prior_metadata["extracted_at"] if tid in retired
                                  else ncbi_config["snapshot"]),
        })

    mapping_rows = []
    for m in gtdb_mappings:
        sp = gtdb_species[m["gtdb_id"]]
        mapping_rows.append({
            "gtdb_id": m["gtdb_id"], "gtdb_label": sp["label"], "gtdb_parent": sp["parent"],
            "ncbitaxon_id": m["ncbitaxon_id"], "predicate": m["predicate"], "genome_count": sp["genomes"],
        })
    mapping_rows.sort(key=lambda r: (r["ncbitaxon_id"], r["gtdb_id"]))

    # LPSN names that map into the universe, plus the names they are
    # synonyms of / that are synonyms of them, so synonym labels resolve.
    lpsn_keep = set(lpsn)
    for lid in list(lpsn_keep):
        lpsn_keep.update(lpsn[lid]["synonym_of"])
    for lid, e in lpsn.items():
        if e["synonym_of"] & lpsn_keep:
            lpsn_keep.add(lid)
    lpsn_rows = []
    for lid in sorted(lpsn_keep, key=lambda x: int(x.split(":")[1])):
        e = lpsn[lid]
        lpsn_rows.append({
            "lpsn_id": lid, "name": e["name"], "rank": e["rank"], "authority": e["authority"],
            "url": e["url"], "deprecated": e["deprecated"], "status": e["status"],
            "validly_published": e["validly_published"], "legitimate": e["legitimate"],
            "is_correct_name": e["is_correct_name"], "parent_lpsn_id": e["parent_lpsn_id"],
            "ncbitaxon_ids": joined(e["ncbitaxon_ids"]), "gtdb_ids": joined(e["gtdb_ids"]),
            "type_strain_ids": joined(e["type_strain_ids"]), "synonym_of": joined(e["synonym_of"]),
            "synonyms": joined(e["synonyms"]),
            "publications": joined(e["publications"]),
            "sequence_accessions": joined(e["sequence_accessions"]),
        })

    strain_rows = []
    for sid in sorted(strains, key=lambda s: int(strains[s]["bacdive_id"])):
        s = strains[sid]
        if not s["taxon_ids"] & universe:
            dropped_rows.append({"kind": "bacdive_strain", "id": sid,
                                 "reason": ("no NCBI parent" if not s["taxon_ids"] else
                                            "NCBI parent not in pinned taxonomy; source retained: "
                                            + joined(s["taxon_ids"]))})
        strain_rows.append({
            "strain_id": sid, "bacdive_id": s["bacdive_id"], "designation": s["designation"],
            "taxon_ids": joined(s["taxon_ids"]), "lpsn_ids": joined(s["lpsn_ids"]),
            "culture_collection_ids": joined(s["culture_collection_ids"]),
            "medium_count": s["medium_count"],
        })
    cc_rows = [{"strain_id": cc, "taxon_ids": joined(tids)}
               for cc, tids in sorted(cc_parents.items()) if tids & universe]

    print("reading BacDive strain-to-genome links (NCBI, PATRIC, IMG) ...", flush=True)
    assembly_rows, genome_record_rows, genome_drops = bacdive_genomes(bacdive_dir)
    dropped_rows.extend(genome_drops)

    print("reading GTDB genome metadata and exact culture-deposit links ...", flush=True)
    gtdb_assemblies, gtdb_records, related_rows, gtdb_drops = extract_gtdb_strain_genomes(
        [kgm / "data/raw/gtdb/bac120_metadata.tsv.gz", kgm / "data/raw/gtdb/ar53_metadata.tsv.gz"],
        strain_rows,
    )
    assembly_rows.extend(gtdb_assemblies)
    genome_record_rows.extend(gtdb_records)
    dropped_rows.extend(gtdb_drops)
    print("reading primary NCBI assembly summaries and explicit culture-deposit links ...", flush=True)
    assembly_config = assembly_settings(REPO_ROOT / "conf/ncbi_assemblies.yaml", REPO_ROOT)
    ncbi_assemblies, ncbi_related, ncbi_drops = ncbi_assembly_links(
        [REPO_ROOT / entry["path"] for entry in assembly_config["sources"]], strain_rows, prokaryotes)
    assembly_rows.extend(ncbi_assemblies)
    related_rows.extend(ncbi_related)
    dropped_rows.extend(ncbi_drops)
    print("reading primary BV-BRC genome and culture-deposit metadata ...", flush=True)
    bv_assemblies, bv_genomes, bv_related, bv_drops = bvbrc_links(REPO_ROOT / "data/bvbrc", strain_rows)
    assembly_rows.extend(bv_assemblies)
    genome_record_rows.extend(bv_genomes)
    related_rows.extend(bv_related)
    dropped_rows.extend(bv_drops)
    print("reading GOLD culture, project and analysis relationships ...", flush=True)
    gold_projection = REPO_ROOT / "data/gold"
    validate_gold_projection(gold_projection, sha256_of(gold_workbook))
    gold_assemblies, gold_records, gold_related, gold_drops = extract_gold_genomes(
        gold_projection, strain_rows)
    assembly_rows.extend(gold_assemblies)
    genome_record_rows.extend(gold_records)
    related_rows.extend(gold_related)
    dropped_rows.extend(gold_drops)
    for rows, fields in ((assembly_rows, ASSEMBLY_FIELDS), (genome_record_rows, GENOME_RECORD_FIELDS),
                         (related_rows, RELATED_RECORD_FIELDS)):
        rows.sort(key=lambda row, fields=fields: tuple(row.get(field, "") for field in fields))

    media_rows = [{"taxon_id": t, "medium_count": len(m), "media_ids": joined(m)}
                  for t, m in sorted(taxon_media.items()) if t in universe]
    gold_rows = [{"taxon_id": t, "organism_count": n} for t, n in sorted(gold.items()) if t in universe]
    madin_rows = [{"taxon_id": t, "assertion_count": n} for t, n in sorted(madin.items()) if t in universe]
    bacto_rows = [{"taxon_id": t, "assertion_count": n} for t, n in sorted(bacto.items()) if t in universe]

    outputs = [
        ("ncbitaxon_taxa.tsv", ["taxon_id", "label", "rank", "parent_id", "genetic_code", "exact_synonyms",
                                "related_synonyms", "broad_synonyms", "attested_by", "retired_into",
                                "taxonomy_snapshot"], taxa_rows),
        ("ncbi_type_material.tsv", ["taxon_id", "taxon_name", "type", "designation", "source_field"],
         sorted((r for r in type_material if r["taxon_id"] in universe),
                key=lambda r: tuple(r.values()))),
        ("ncbi_merged_ids.tsv", ["old_taxon_id", "current_taxon_id"],
         [{"old_taxon_id": old, "current_taxon_id": new} for old, new in sorted(redirects.items())]),
        ("gtdb_species.tsv", ["gtdb_id", "label", "parent", "genome_count"],
         [{"gtdb_id": gid, "label": sp["label"], "parent": sp["parent"], "genome_count": sp["genomes"]}
          for gid, sp in sorted(gtdb_species.items())]),
        ("gtdb_mappings.tsv", ["gtdb_id", "gtdb_label", "gtdb_parent", "ncbitaxon_id", "predicate",
                               "genome_count"], mapping_rows),
        ("lpsn_names.tsv", ["lpsn_id", "name", "rank", "authority", "url", "deprecated", "status",
                            "validly_published", "legitimate", "is_correct_name", "parent_lpsn_id",
                            "ncbitaxon_ids", "gtdb_ids", "type_strain_ids", "synonym_of", "synonyms",
                            "publications", "sequence_accessions"], lpsn_rows),
        ("bacdive_strains.tsv", ["strain_id", "bacdive_id", "designation", "taxon_ids", "lpsn_ids",
                                 "culture_collection_ids", "medium_count"], strain_rows),
        ("strain_assemblies.tsv", ASSEMBLY_FIELDS, assembly_rows),
        ("strain_genome_records.tsv", GENOME_RECORD_FIELDS, genome_record_rows),
        ("strain_related_records.tsv", RELATED_RECORD_FIELDS, related_rows),
        ("culture_collection_strains.tsv", ["strain_id", "taxon_ids"], cc_rows),
        ("mediadive_taxa.tsv", ["taxon_id", "medium_count", "media_ids"], media_rows),
        ("gold_organisms.tsv", ["taxon_id", "organism_count"], gold_rows),
        ("madin_taxa.tsv", ["taxon_id", "assertion_count"], madin_rows),
        ("bactotraits_taxa.tsv", ["taxon_id", "assertion_count"], bacto_rows),
        # What extraction refused, item by item, so a kg-microbe regression
        # that unlinks thousands of strains cannot pass silently (#6).
        ("dropped.tsv", ["kind", "id", "reason"], dropped_rows),
    ]
    print("\n=== inventories ===")
    for name, _fields, rows in outputs:
        print(f"  {name:34s} {len(rows):8d} rows")

    if args.dry_run:
        print("\n--dry-run: no files written")
        return 0

    args.out.mkdir(parents=True, exist_ok=True)
    for name, fields, rows in outputs:
        write_tsv(args.out / name, fields, rows)
        print(f"wrote {args.out / name}")

    inputs = [describe_input(kgm, r) if not args.skip_input_hashes else _unhashed_input(kgm, r)
              for r in INPUTS]
    ncbi_input = describe_input(ncbi_path.parent, ncbi_path.name)
    ncbi_input.update(source="NCBI Taxonomy", url=ncbi_config["url"],
                      path=ncbi_config["path"], snapshot=ncbi_config["snapshot"])
    inputs.append(ncbi_input)
    for entry in assembly_config["sources"]:
        item = describe_input(REPO_ROOT, entry["path"])
        item.update(source="NCBI Assembly", url=entry["url"], snapshot=assembly_config["snapshot"])
        inputs.append(item)
    for relative in ("conf/ncbi_assemblies.yaml", "data/bacdive/SOURCE.json",
                     "data/bacdive/records.jsonl.gz"):
        inputs.append(describe_input(REPO_ROOT, relative))
    for relative in ("conf/ncbi_taxdump.yaml", "data/ncbi/prior-taxonomy.tsv.gz",
                     "data/ncbi/PRIOR_SOURCE.json"):
        inputs.append(describe_input(REPO_ROOT, relative))
    gold_input = (describe_input(gold_workbook.parent, gold_workbook.name) if not args.skip_input_hashes
                  else _unhashed_input(gold_workbook.parent, gold_workbook.name))
    gold_input.update(source="GOLD", url=GOLD_WORKBOOK_URL, path="GOLD/goldData.xlsx")
    inputs.append(gold_input)
    inputs.extend(describe_input(REPO_ROOT, str(path.relative_to(REPO_ROOT)))
                  for path in sorted(gold_projection.iterdir()) if path.is_file())
    inputs.extend(describe_input(REPO_ROOT, str(path.relative_to(REPO_ROOT)))
                  for path in sorted((REPO_ROOT / "data/bvbrc").iterdir()) if path.is_file())
    cafi_input = (describe_input(CAFI_REGISTRY_PATH.parent, CAFI_REGISTRY_PATH.name)
                  if not args.skip_input_hashes
                  else _unhashed_input(CAFI_REGISTRY_PATH.parent, CAFI_REGISTRY_PATH.name))
    cafi_input.update(source="DSMZ CAFI", path="src/taxonmech/data/cafi_acronyms.json")
    inputs.append(cafi_input)
    manifest: dict[str, Any] = {
        "extracted_at": _extracted_at(args.out / MANIFEST_NAME, inputs),
        "kg_microbe_source": git_head(kgm),
        "universe": {
            "attested_taxa": len(core),
            "ancestor_taxa": len(lineage - core),
            "retired_context_taxa": len(retired_context),
            "total_taxa": len(universe),
            "complete_ncbi_prokaryote_taxa": len(prokaryotes),
            "retired_taxa_retained": len(retired),
            # Attested by a source but absent from kg-microbe's NCBITaxon
            # transform (a removed or merged id); they get no record.
            "dropped_attested_taxa": dropped_attested,
            "dropped_bacdive_strains": sum(1 for r in dropped_rows if r["kind"] == "bacdive_strain"),
        },
        "inputs": inputs,
        "outputs": [describe_output(args.out / name) for name, _f, _r in outputs],
    }
    header = (
        "# Provenance for the inventories in data/raw/.\n"
        "# Regenerate with: just extract-inventory\n"
        "# Emitted by scripts/extract_source_inventory.py — do not hand-edit.\n"
    )
    (args.out / MANIFEST_NAME).write_text(
        header + yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )
    print(f"wrote {args.out / MANIFEST_NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
