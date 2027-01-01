#!/usr/bin/env python3
"""Seed TaxonRecords from the raw, AllTheBacteria and StrainInfo inventories.

Reads the committed inventories (``scripts/extract_source_inventory.py``
output), builds one harmonized concept per taxon in scope, and writes
``data/taxa/<domain>/<slug>.yaml`` through the closed-schema write gate.

Scope
-----
The inventories cover every taxon any strain-bearing source attests (tens of
thousands). The *committed corpus* is the subset named in
``curation/seed_scope.tsv``: one identifier per line, with the date and reason
it was added. That file is the reviewable, explicit answer to "which taxa are
records", and ``scripts/verify_corpus.py`` proves the corpus is exactly what
the inventories plus that scope produce. ``scripts/propose_scope.py`` ranks
candidates for it. ``--all`` bypasses the scope for exploratory runs; production
expansion updates the scope first so the reproduction gate sees the same records.

Usage
-----
    python3 scripts/seed_from_sources.py                     # dry-run report
    python3 scripts/seed_from_sources.py --apply --only NCBITaxon:562   # canary
    python3 scripts/seed_from_sources.py --apply             # the scoped corpus
    python3 scripts/seed_from_sources.py --apply --force     # also overwrite
"""

from __future__ import annotations

import argparse
import copy
import csv
import datetime
import hashlib
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "src"))

from taxonmech import atb, straininfo  # noqa: E402
from taxonmech.curate.curation_event import record_curation_event  # noqa: E402
from taxonmech.gtdb import gtdb_label  # noqa: E402
from taxonmech.validation.write_validated import (  # noqa: E402
    ValidationFailedError,
    write_validated_taxon,
)

RAW_DIR = REPO_ROOT / "data" / "raw"
ATB_DIR = REPO_ROOT / "data" / "atb"
STRAININFO_DIR = REPO_ROOT / "data" / "straininfo"
TAXA_DIR = REPO_ROOT / "data" / "taxa"
SCOPE_PATH = REPO_ROOT / "curation" / "seed_scope.tsv"
CAUSAL_GRAPHS_DIR = REPO_ROOT / "curation" / "causal_graphs"
UNIPROT_PROTEINS_PATH = REPO_ROOT / "curation" / "uniprot_proteins.tsv"
PATHS_LOCKFILE = TAXA_DIR / "PATHS.tsv"

UNIPROT_PROTEIN_FIELDS = (
    "uniprot_id",
    "entry_name",
    "entry_status",
    "protein_name",
    "organism_taxon_id",
    "organism_label",
    "proteome_id",
    "gene_symbol",
    "locus_tag",
    "ec_numbers",
    "sequence_length",
    "sequence_crc64",
    "sequence_version",
    "release_version",
)
CRC64_PATTERN = re.compile(r"^[0-9A-F]{16}$")
BACDIVE_STRAIN_ID_PATTERN = re.compile(r"^kgmicrobe\.strain:bacdive_[1-9][0-9]*$")
UNIPROT_ID_PATTERN = re.compile(
    r"^UniProtKB:(?:[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})$"
)
UNIPROT_ENTRY_NAME_PATTERN = re.compile(r"^[A-Z0-9]{1,11}_[A-Z0-9]{2,5}$")
UNIPROT_RELEASE_PATTERN = re.compile(r"^20[0-9]{2}_(?:0[1-9]|1[0-2])$")
NCBITAXON_ID_PATTERN = re.compile(r"^NCBITaxon:[1-9][0-9]*$")
PROTEOME_ID_PATTERN = re.compile(r"^UP:UP[0-9]{9}$")
CHEBI_ID_PATTERN = re.compile(r"^CHEBI:[1-9][0-9]*$")
GO_ID_PATTERN = re.compile(r"^GO:[0-9]{7}$")
CURIE_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9._-]*:[A-Za-z0-9._-]+$")
EDGE_ID_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
EC_NUMBER_PATTERN = re.compile(r"^EC:[1-7]\.(?:[0-9]+|-)\.(?:[0-9]+|-)\.(?:n?[0-9]+|-)$")
EVIDENCE_REFERENCE_PATTERN = re.compile(
    r"^(?:PMID:[1-9][0-9]*|PMC:PMC[1-9][0-9]*|DOI:10\.[0-9]{4,9}/\S+|https?://\S+)$"
)
CAUSAL_NODE_TYPES = frozenset({
    "TAXON",
    "TRAIT",
    "HABITAT",
    "ENVIRONMENTAL_PARAMETER",
    "PATHWAY",
    "ENVIRONMENTAL_FACTOR",
    "EXPERIMENTAL_FACTOR",
    "GENE_OR_PROTEIN",
    "RNA",
    "GENETIC_ELEMENT",
    "CHEMICAL",
    "ORGANELLE",
    "CELLULAR_LOCALIZATION",
    "MOLECULAR_FUNCTION",
    "BIOLOGICAL_PROCESS",
    "STATE",
    "QUALITY",
    "CAPACITY",
    "COMMUNITY_PROCESS",
})
PROTEIN_ONLY_NODE_SLOTS = (
    "organism_taxon_id",
    "strain_id",
    "proteome_id",
    "gene_symbol",
    "locus_tag",
    "sequence_length",
    "sequence_crc64",
    "sequence_version",
    "entry_status",
)
CAUSAL_GRAPH_KEYS = frozenset({"graph_id", "title", "description", "nodes", "edges"})
CAUSAL_NODE_KEYS = frozenset({
    "node_id",
    "label",
    "node_type",
    "grounding",
    "xrefs",
    "description",
    *PROTEIN_ONLY_NODE_SLOTS,
})
CAUSAL_EDGE_KEYS = frozenset({
    "edge_id",
    "subject",
    "predicate",
    "predicate_id",
    "object",
    "description",
    "evidence",
})
EVIDENCE_ITEM_KEYS = frozenset({
    "reference",
    "snippet",
    "notes",
    "supports",
    "evidence_source",
})
EVIDENCE_SUPPORT_LEVELS = frozenset({
    "SUPPORT",
    "REFUTE",
    "PARTIAL",
    "NO_EVIDENCE",
    "WRONG_STATEMENT",
})
EVIDENCE_SOURCE_VALUES = frozenset({
    "FIELD_STUDY",
    "MESOCOSM",
    "LABORATORY",
    "IN_VITRO",
    "IN_VIVO",
    "COMPUTATIONAL",
    "META_ANALYSIS",
    "REVIEW",
    "REMOTE_SENSING",
    "LONG_TERM_MONITORING",
    "EXPERT_OPINION",
    "DATABASE",
    "OTHER",
})
CURATION_EVENT_KEYS = frozenset({
    "timestamp",
    "curator",
    "action",
    "changes",
    "llm_assisted",
})
ISO_UTC_TIMESTAMP_PATTERN = re.compile(
    r"^20[0-9]{2}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$"
)

SEED_CURATOR = "seed_from_sources"

# Retain every inventoried strain in records; the browser handles presentation.
# Optional caps remain available to isolated tests and downstream callers.
STRAIN_LISTING_CAP = None

# REPOSITORY RULE: TaxonMech records are species-level and below. A record is
# a species, or an infraspecific taxon (subspecies, strain, serotype, ...), or
# an unranked NCBI taxon that sits under a species. Genera and higher ranks
# are never records: they appear only as lineage entries, carried verbatim
# from NCBI Taxonomy. TaxonMech does not reconcile the NCBI, GTDB and LPSN
# hierarchies with one another, does not resolve conflicts between them, and
# never infers a placement. The lineage is NCBI's, as NCBI states it.
INFRASPECIFIC_RANKS = {
    "SUBSPECIES", "STRAIN", "VARIETAS", "SUBVARIETY", "FORMA", "FORMA_SPECIALIS",
    "SEROTYPE", "SEROGROUP", "BIOTYPE", "GENOTYPE", "ISOLATE", "MORPH", "PATHOGROUP",
}
RECORD_RANKS = {"SPECIES"} | INFRASPECIFIC_RANKS
# Conservative lexical evidence: named binomials, including bracketed genera
# and Candidatus names. Placeholders and GTDB split codes are not binomials.
NAMED_SPECIES = re.compile(
    r"(?:Candidatus )?(?!(?:Uncultured|Unclassified|Unidentified|Unknown) )"
    r"(?:[A-Z][a-zA-Z-]+|\[[A-Z][a-zA-Z-]+\]) "
    r"(?!(?:sp|spp|bacterium|archaeon|symbiont|endosymbiont)$)[a-z][a-z-]+"
)
# These entries need ancestry to establish their level. The inventory has
# CLADE entries beneath species; an explicitly higher rank must never use
# this fallback, even if an upstream parent assignment is inconsistent.
ANCESTRY_DEPENDENT_RANKS = {"", "NO_RANK", "CLADE"}

DOMAIN_ROOTS = {
    "NCBITaxon:2": "BACTERIA",
    "NCBITaxon:2157": "ARCHAEA",
    "NCBITaxon:2759": "EUKARYOTA",
    "NCBITaxon:10239": "VIRUSES",
}

SOURCE_ENUM = {
    "ncbitaxon": "NCBITAXON", "gtdb": "GTDB",
    "bacdive": "BACDIVE", "lpsn": "LPSN", "mediadive": "MEDIADIVE", "gold": "GOLD",
    "madin_etal": "MADIN", "bactotraits": "BACTOTRAITS",
}

# A slug becomes a filename, so it must not be able to escape the corpus
# directory. The lockfile is hand-editable (that is the rename mechanism), so
# this is validated on load rather than assumed.
SLUG_PATTERN = re.compile(r"^[a-z0-9][a-z0-9_]*$")


def _raise_csv_limit() -> None:
    limit = sys.maxsize
    while True:
        try:
            csv.field_size_limit(limit)
            return
        except OverflowError:
            limit //= 2


_raise_csv_limit()


def read_tsv(name: str) -> list[dict[str, str]]:
    path = RAW_DIR / name
    if not path.exists():
        raise SystemExit(f"inventory missing: {path} — run `just extract-inventory`")
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def split(value: str) -> list[str]:
    return [v for v in (value or "").split("|") if v]


def id_key(identifier: str) -> tuple[str, int, str]:
    """Sort CURIEs by prefix, then numerically where the local part is a
    number, then lexically — so a minted ``taxonmech:`` id sorts instead of
    crashing an ``int()`` (#11)."""
    prefix, _, local = identifier.partition(":")
    return (prefix, int(local) if local.isdigit() else sys.maxsize, local)


def slugify(text: str, maxlen: int = 72) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")
    return (slug or "taxon")[:maxlen].rstrip("_")


def _seed_timestamp() -> str:
    """When the data this corpus is built from was extracted.

    Taken from the newest source manifest rather than now(): the corpus must be
    byte-reproducible, so a wall-clock stamp would make every re-seed a
    corpus-wide diff. Only full snapshot dates set this baseline. A scoped
    refresh records its own extracted_at on the output in the raw manifest
    and in the source catalog, without changing the corpus-wide seed date.
    """
    timestamps = [datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)]
    for manifest in (
        RAW_DIR / "MANIFEST.yaml", ATB_DIR / "MANIFEST.yaml", STRAININFO_DIR / "MANIFEST.yaml",
    ):
        if not manifest.exists():
            continue
        data = yaml.safe_load(manifest.read_text(encoding="utf-8")) or {}
        if value := data.get("extracted_at"):
            timestamp = datetime.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
            if timestamp.tzinfo is None:
                raise ValueError(f"source manifest timestamp lacks timezone: {manifest}")
            timestamps.append(timestamp)
    return max(timestamps).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------------------
# Inventory model
# ---------------------------------------------------------------------------

@dataclass
class Inventory:
    taxa: dict[str, dict[str, str]]
    gtdb: dict[str, list[dict[str, str]]]            # ncbitaxon_id -> mapping rows
    lpsn: dict[str, dict[str, str]]                  # lpsn_id -> row
    lpsn_by_taxon: dict[str, list[str]]              # ncbitaxon_id -> lpsn ids
    strains: dict[str, list[dict[str, str]]]         # ncbitaxon_id -> strain rows
    cc_strains: dict[str, list[str]]                 # ncbitaxon_id -> culture-collection strain ids
    media: dict[str, dict[str, str]]
    gold: dict[str, int]
    madin: dict[str, int]
    bacto: dict[str, int]
    strain_assemblies: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    strain_genome_records: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    strain_related_records: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    causal_graphs: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    causal_graph_events: dict[str, list[dict[str, Any]]] = field(default_factory=dict)

    @cached_property
    def _gtdb_owner_counts(self) -> Counter[str]:
        counts: Counter[str] = Counter()
        for rows in self.gtdb.values():
            counts.update({row["gtdb_id"] for row in rows})
        return counts

    @cached_property
    def _gtdb_name_links(self) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
        by_owner: dict[str, set[str]] = defaultdict(set)
        by_cluster: dict[str, set[str]] = defaultdict(set)
        for name in self.lpsn.values():
            if (name.get("rank") != "SPECIES" or name.get("is_correct_name") != "1"
                    or name.get("deprecated") == "1"):
                continue
            for owner in split(name.get("ncbitaxon_ids", "")):
                for cluster in split(name.get("gtdb_ids", "")):
                    if not cluster.startswith("GTDB:s__") or not cluster.removeprefix("GTDB:s__"):
                        continue
                    by_owner[owner].add(cluster)
                    by_cluster[cluster].add(owner)
        return by_owner, by_cluster

    def gtdb_identity(self, concept: Concept) -> tuple[str | None, str]:
        """Resolve at most one cluster, independently of its size or row order."""
        if concept.rank != "SPECIES" or not NAMED_SPECIES.fullmatch(concept.label):
            return None, ""
        tid = concept.identifier
        by_owner, by_cluster = self._gtdb_name_links
        linked = by_owner.get(tid, set())
        if linked:
            if len(linked) == 1:
                cluster = next(iter(linked))
                if by_cluster[cluster] == {tid}:
                    return cluster, "LPSN links this GTDB species to the taxon's name."
            return None, ""

        rows = self.gtdb.get(tid, [])
        if len(rows) == 1:
            row = rows[0]
            cluster = row["gtdb_id"]
            if (row["predicate"] == "skos:closeMatch" and self._gtdb_owner_counts[cluster] == 1
                    and cluster not in by_cluster and cluster.startswith("GTDB:s__")
                    and gtdb_label(cluster[5:]) == gtdb_label(row["gtdb_label"]) == "s__" + concept.label):
                return cluster, "The species names agree in a one-to-one mapping."
        return None, ""

    def parent(self, tid: str) -> str:
        return (self.taxa.get(tid) or {}).get("parent_id", "")

    def children(self, tid: str) -> list[str]:
        if not hasattr(self, "_children"):
            index: dict[str, list[str]] = defaultdict(list)
            for child, row in self.taxa.items():
                if row.get("parent_id"):
                    index[row["parent_id"]].append(child)
            self._children = index
        return self._children.get(tid, [])

    def descendants(self, tid: str) -> list[str]:
        """Every inventoried taxon below ``tid``, in a stable order."""
        out: list[str] = []
        stack = list(self.children(tid))
        seen = {tid}
        while stack:
            cur = stack.pop()
            if cur in seen:
                continue
            seen.add(cur)
            out.append(cur)
            stack.extend(self.children(cur))
        return sorted(out, key=lambda t: int(t.split(":")[1]))

    def lineage(self, tid: str) -> list[str]:
        """Ancestors root-first, stopping at the first id the inventory lacks."""
        chain: list[str] = []
        cur = self.parent(tid)
        seen = {tid}
        while cur and cur in self.taxa and cur not in seen:
            chain.append(cur)
            seen.add(cur)
            cur = self.parent(cur)
        return list(reversed(chain))

    def is_species_or_below(self, tid: str) -> bool:
        """The repository rule: a record is a species, an infraspecific taxon,
        or an unranked/clade taxon with a species above it."""
        rank = (self.taxa.get(tid) or {}).get("rank", "")
        if rank in RECORD_RANKS:
            return True
        if rank not in ANCESTRY_DEPENDENT_RANKS:
            return False
        return any((self.taxa.get(a) or {}).get("rank") == "SPECIES" for a in self.lineage(tid))

    def has_attested_descendant(self, tid: str) -> bool:
        """True when at least one descendant taxon in the inventory is directly attested."""
        return any((self.taxa.get(d) or {}).get("attested_by") for d in self.descendants(tid))

    def domain(self, tid: str) -> str:
        for ancestor in [tid, *self.lineage(tid)]:
            if ancestor in DOMAIN_ROOTS:
                return DOMAIN_ROOTS[ancestor]
        return "OTHER"


def load_uniprot_proteins(
    path: Path = UNIPROT_PROTEINS_PATH,
    *,
    taxa: dict[str, dict[str, str]] | None = None,
) -> dict[str, dict[str, str]]:
    """Read the pinned UniProtKB protein reference catalog from ``curation/uniprot_proteins.tsv``."""
    if not path.exists():
        return {}
    proteins: dict[str, dict[str, str]] = {}
    seen_entry_names: set[str] = set()
    seen_org_genes: set[tuple[str, str]] = set()
    seen_org_loci: set[tuple[str, str]] = set()
    seen_org_crc64: set[tuple[str, str]] = set()
    seen_org_meta: dict[str, tuple[str, str]] = {}
    seen_org_mnemonic_suffix: dict[str, str] = {}
    seen_proteome_org: dict[str, str] = {}
    prev_uid: str | None = None
    pinned_release_version: str | None = None
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        if tuple(reader.fieldnames or ()) != UNIPROT_PROTEIN_FIELDS:
            raise SystemExit(
                f"{path}: expected columns {list(UNIPROT_PROTEIN_FIELDS)}, got {reader.fieldnames}"
            )
        for line_no, row in enumerate(reader, start=2):
            uid = (row.get("uniprot_id") or "").strip()
            if not UNIPROT_ID_PATTERN.match(uid):
                raise SystemExit(f"{path}:{line_no}: invalid uniprot_id {uid!r}")
            if uid in proteins:
                raise SystemExit(f"{path}:{line_no}: duplicate uniprot_id {uid!r}")
            if prev_uid is not None and uid < prev_uid:
                raise SystemExit(
                    f"{path}:{line_no}: out-of-order uniprot_id {uid!r} after "
                    f"{prev_uid!r} (must be sorted ascending)"
                )
            prev_uid = uid
            if row.get("entry_status") not in ("SWISS_PROT", "TREMBL"):
                raise SystemExit(f"{path}:{line_no}: invalid entry_status for {uid!r}")
            org_tid = (row.get("organism_taxon_id") or "").strip()
            if not NCBITAXON_ID_PATTERN.match(org_tid):
                raise SystemExit(f"{path}:{line_no}: invalid organism_taxon_id for {uid!r}")
            if taxa is not None:
                if org_tid not in taxa:
                    raise SystemExit(
                        f"{path}:{line_no}: organism_taxon_id {org_tid} is absent "
                        f"from ncbitaxon_taxa.tsv for {uid!r}"
                    )
                if not _taxon_is_species_or_below(taxa, org_tid):
                    raise SystemExit(
                        f"{path}:{line_no}: organism_taxon_id {org_tid} must be species-or-below for {uid!r}"
                    )
            proteome_id = (row.get("proteome_id") or "").strip()
            if proteome_id and not PROTEOME_ID_PATTERN.match(proteome_id):
                raise SystemExit(f"{path}:{line_no}: invalid proteome_id for {uid!r}")
            for req_col in ("entry_name", "protein_name", "organism_label", "release_version"):
                if not (row.get(req_col) or "").strip():
                    raise SystemExit(f"{path}:{line_no}: missing {req_col} for {uid!r}")
            org_label = (row.get("organism_label") or "").strip()
            if taxa is not None:
                expected_org_label = (taxa.get(org_tid) or {}).get("label", "").strip()
                if expected_org_label and org_label != expected_org_label:
                    raise SystemExit(
                        f"{path}:{line_no}: organism_label {org_label!r} != "
                        f"ncbitaxon_taxa.tsv label {expected_org_label!r} for {uid!r}"
                    )
            org_meta = (org_label, proteome_id)
            if org_tid in seen_org_meta and seen_org_meta[org_tid] != org_meta:
                raise SystemExit(
                    f"{path}:{line_no}: inconsistent (organism_label, proteome_id) "
                    f"{org_meta!r} != {seen_org_meta[org_tid]!r} for {org_tid} ({uid!r})"
                )
            seen_org_meta[org_tid] = org_meta
            if proteome_id:
                if proteome_id in seen_proteome_org and seen_proteome_org[proteome_id] != org_tid:
                    raise SystemExit(
                        f"{path}:{line_no}: proteome_id {proteome_id!r} mapped to multiple "
                        f"organism_taxon_id values ({seen_proteome_org[proteome_id]!r}, {org_tid!r})"
                    )
                seen_proteome_org[proteome_id] = org_tid
            release_ver = (row.get("release_version") or "").strip()
            if not UNIPROT_RELEASE_PATTERN.match(release_ver):
                raise SystemExit(
                    f"{path}:{line_no}: invalid release_version {release_ver!r} for {uid!r}"
                )
            if pinned_release_version is None:
                pinned_release_version = release_ver
            elif release_ver != pinned_release_version:
                raise SystemExit(
                    f"{path}:{line_no}: inconsistent release_version {release_ver!r} != "
                    f"catalog pin {pinned_release_version!r} for {uid!r}"
                )
            entry_name = (row.get("entry_name") or "").strip()
            if not UNIPROT_ENTRY_NAME_PATTERN.match(entry_name):
                raise SystemExit(f"{path}:{line_no}: invalid entry_name {entry_name!r} for {uid!r}")
            if entry_name in seen_entry_names:
                raise SystemExit(f"{path}:{line_no}: duplicate entry_name {entry_name!r} for {uid!r}")
            seen_entry_names.add(entry_name)
            entry_prefix, org_suffix = entry_name.split("_", 1)
            bare_acc = uid.split(":", 1)[1]
            status = row.get("entry_status")
            if status == "TREMBL" and entry_prefix != bare_acc:
                raise SystemExit(
                    f"{path}:{line_no}: TREMBL entry_name prefix {entry_prefix!r} != "
                    f"accession {bare_acc!r} for {uid!r}"
                )
            if status == "SWISS_PROT" and entry_prefix == bare_acc:
                raise SystemExit(
                    f"{path}:{line_no}: SWISS_PROT entry_name prefix {entry_prefix!r} "
                    f"must not equal accession {bare_acc!r} for {uid!r}"
                )
            if org_tid in seen_org_mnemonic_suffix and seen_org_mnemonic_suffix[org_tid] != org_suffix:
                raise SystemExit(
                    f"{path}:{line_no}: inconsistent entry_name organism suffix "
                    f"{org_suffix!r} != {seen_org_mnemonic_suffix[org_tid]!r} for {org_tid} ({uid!r})"
                )
            seen_org_mnemonic_suffix[org_tid] = org_suffix
            gene_symbol = (row.get("gene_symbol") or "").strip()
            locus_tag = (row.get("locus_tag") or "").strip()
            if not (gene_symbol or locus_tag):
                raise SystemExit(f"{path}:{line_no}: requires gene_symbol or locus_tag for {uid!r}")
            if gene_symbol:
                org_gene = (org_tid, gene_symbol)
                if org_gene in seen_org_genes:
                    raise SystemExit(
                        f"{path}:{line_no}: duplicate (organism_taxon_id, gene_symbol) "
                        f"{org_gene!r} for {uid!r}"
                    )
                seen_org_genes.add(org_gene)
            if locus_tag:
                org_locus = (org_tid, locus_tag)
                if org_locus in seen_org_loci:
                    raise SystemExit(
                        f"{path}:{line_no}: duplicate (organism_taxon_id, locus_tag) "
                        f"{org_locus!r} for {uid!r}"
                    )
                seen_org_loci.add(org_locus)
            ec_vals = split(row.get("ec_numbers") or "")
            if len(ec_vals) != len(set(ec_vals)):
                raise SystemExit(f"{path}:{line_no}: duplicate ec_numbers {ec_vals} for {uid!r}")
            for ec_val in ec_vals:
                if not EC_NUMBER_PATTERN.match(ec_val):
                    raise SystemExit(f"{path}:{line_no}: invalid EC number {ec_val!r} for {uid!r}")
            try:
                seq_len = int(row.get("sequence_length") or "0")
                seq_ver = int(row.get("sequence_version") or "0")
            except ValueError as exc:
                raise SystemExit(f"{path}:{line_no}: non-integer sequence metadata for {uid!r}") from exc
            if seq_len <= 0 or seq_ver <= 0:
                raise SystemExit(f"{path}:{line_no}: non-positive sequence length/version for {uid!r}")
            crc64 = (row.get("sequence_crc64") or "").strip()
            if not CRC64_PATTERN.match(crc64):
                raise SystemExit(f"{path}:{line_no}: invalid sequence_crc64 {crc64!r} for {uid!r}")
            org_crc = (org_tid, crc64)
            if org_crc in seen_org_crc64:
                raise SystemExit(
                    f"{path}:{line_no}: duplicate (organism_taxon_id, sequence_crc64) "
                    f"{org_crc!r} for {uid!r}"
                )
            seen_org_crc64.add(org_crc)
            proteins[uid] = dict(row)
    return proteins


def _taxon_lineage(taxa: dict[str, dict[str, str]], tid: str) -> list[str]:
    chain: list[str] = []
    cur = (taxa.get(tid) or {}).get("parent_id", "")
    seen = {tid}
    while cur and cur in taxa and cur not in seen:
        chain.append(cur)
        seen.add(cur)
        cur = (taxa.get(cur) or {}).get("parent_id", "")
    return list(reversed(chain))


def _taxon_is_species_or_below(taxa: dict[str, dict[str, str]], tid: str) -> bool:
    rank = (taxa.get(tid) or {}).get("rank", "")
    if rank in RECORD_RANKS:
        return True
    if rank not in ANCESTRY_DEPENDENT_RANKS:
        return False
    return any((taxa.get(a) or {}).get("rank") == "SPECIES" for a in _taxon_lineage(taxa, tid))


def _taxa_lineage_compatible(taxa: dict[str, dict[str, str]], tid_a: str, tid_b: str) -> bool:
    """Return True when ``tid_a`` and ``tid_b`` are identical or on the same ancestor/descendant chain."""
    return (
        tid_a == tid_b
        or tid_a in _taxon_lineage(taxa, tid_b)
        or tid_b in _taxon_lineage(taxa, tid_a)
    )


def validate_causal_graph_structure(
    graphs_by_taxon: dict[str, list[dict[str, Any]]],
) -> None:
    """Validate internal referential integrity and required slots of causal-graph overlays."""
    for tid, graphs in sorted(graphs_by_taxon.items()):
        if not NCBITAXON_ID_PATTERN.match(tid):
            raise SystemExit(f"invalid causal-graph taxon identifier {tid!r}")
        seen_graph_ids: set[str] = set()
        for graph in graphs:
            raw_gid = graph.get("graph_id")
            gid = (raw_gid or "").strip() if isinstance(raw_gid, str) else ""
            if not gid or not EDGE_ID_PATTERN.match(gid):
                raise SystemExit(f"{tid}: invalid graph_id {raw_gid!r}")
            if gid in seen_graph_ids:
                raise SystemExit(f"{tid}: duplicate graph_id {gid!r}")
            seen_graph_ids.add(gid)
            g_ctx = f"{tid} graph {gid!r}"
            unknown_g_keys = sorted(set(graph) - CAUSAL_GRAPH_KEYS)
            if unknown_g_keys:
                raise SystemExit(f"{g_ctx}: unexpected CausalGraph keys: {unknown_g_keys}")
            raw_gdesc = graph.get("description")
            if raw_gdesc is not None and (not isinstance(raw_gdesc, str) or not raw_gdesc.strip()):
                raise SystemExit(f"{g_ctx}: requires non-empty string 'description' when present")
            nodes = graph.get("nodes")
            seen_node_ids: set[str] = set()
            seen_node_labels: set[str] = set()
            seen_node_groundings: set[str] = set()
            node_types_by_id: dict[str, str] = {}
            if nodes is not None:
                if not isinstance(nodes, list) or not nodes:
                    raise SystemExit(f"{g_ctx}: 'nodes' must be a non-empty list")
                for node in nodes:
                    if not isinstance(node, dict):
                        raise SystemExit(f"{g_ctx}: each node must be a mapping")
                    nid = (node.get("node_id") or "").strip() if isinstance(node.get("node_id"), str) else ""
                    if not nid:
                        raise SystemExit(f"{g_ctx}: node missing 'node_id'")
                    if not EDGE_ID_PATTERN.match(nid):
                        raise SystemExit(f"{g_ctx}: invalid node_id {nid!r}")
                    if nid in seen_node_ids:
                        raise SystemExit(f"{g_ctx}: duplicate node_id {nid!r}")
                    seen_node_ids.add(nid)
                    n_ctx = f"{g_ctx} node {nid!r}"
                    unknown_n_keys = sorted(set(node) - CAUSAL_NODE_KEYS)
                    if unknown_n_keys:
                        raise SystemExit(f"{n_ctx}: unexpected CausalNode keys: {unknown_n_keys}")
                    lbl = (node.get("label") or "").strip() if isinstance(node.get("label"), str) else ""
                    raw_ntype = node.get("node_type")
                    ntype = (raw_ntype or "").strip() if isinstance(raw_ntype, str) else ""
                    if not lbl or not ntype:
                        raise SystemExit(f"{n_ctx}: requires non-empty 'label' and 'node_type'")
                    if ntype not in CAUSAL_NODE_TYPES:
                        raise SystemExit(f"{n_ctx}: invalid node_type {ntype!r}")
                    if lbl in seen_node_labels:
                        raise SystemExit(f"{n_ctx}: duplicate node label {lbl!r} in graph {gid!r}")
                    seen_node_labels.add(lbl)
                    node_types_by_id[nid] = ntype
                    if ntype != "GENE_OR_PROTEIN":
                        bad_slots = [s for s in PROTEIN_ONLY_NODE_SLOTS if node.get(s) is not None]
                        if bad_slots:
                            raise SystemExit(
                                f"{n_ctx}: non-GENE_OR_PROTEIN node ({ntype}) cannot declare {bad_slots}"
                            )
                    raw_grounding = node.get("grounding")
                    grounding = ""
                    if raw_grounding is not None:
                        grounding = raw_grounding.strip() if isinstance(raw_grounding, str) else ""
                        if not CURIE_PATTERN.match(grounding):
                            raise SystemExit(f"{n_ctx}: invalid 'grounding' CURIE {raw_grounding!r}")
                        if grounding in seen_node_groundings:
                            raise SystemExit(
                                f"{n_ctx}: duplicate node grounding {grounding!r} in graph {gid!r}"
                            )
                        seen_node_groundings.add(grounding)
                    if ntype == "TAXON":
                        if not grounding or not grounding.startswith("NCBITaxon:"):
                            raise SystemExit(f"{n_ctx}: TAXON grounding must start with 'NCBITaxon:'")
                        if not NCBITAXON_ID_PATTERN.match(grounding):
                            raise SystemExit(f"{n_ctx}: invalid TAXON grounding {grounding!r}")
                    elif grounding.startswith("NCBITaxon:"):
                        raise SystemExit(
                            f"{n_ctx}: non-TAXON node ({ntype}) cannot use NCBITaxon: grounding {grounding!r}"
                        )
                    if ntype == "GENE_OR_PROTEIN":
                        if grounding and not UNIPROT_ID_PATTERN.match(grounding):
                            raise SystemExit(
                                f"{n_ctx}: GENE_OR_PROTEIN grounding {grounding!r} "
                                f"must match UNIPROT_ID_PATTERN"
                            )
                    elif grounding.startswith("UniProtKB:"):
                        raise SystemExit(
                            f"{n_ctx}: non-GENE_OR_PROTEIN node ({ntype}) cannot use "
                            f"UniProtKB: grounding {grounding!r}"
                        )
                    if ntype == "CHEMICAL":
                        if grounding and not CHEBI_ID_PATTERN.match(grounding):
                            raise SystemExit(
                                f"{n_ctx}: CHEMICAL grounding {grounding!r} "
                                f"must match CHEBI_ID_PATTERN"
                            )
                    elif grounding.startswith("CHEBI:"):
                        raise SystemExit(
                            f"{n_ctx}: non-CHEMICAL node ({ntype}) cannot use "
                            f"CHEBI: grounding {grounding!r}"
                        )
                    if ntype in ("BIOLOGICAL_PROCESS", "MOLECULAR_FUNCTION", "CELLULAR_COMPONENT"):
                        if grounding and not GO_ID_PATTERN.match(grounding):
                            raise SystemExit(
                                f"{n_ctx}: {ntype} grounding {grounding!r} "
                                f"must match GO_ID_PATTERN"
                            )
                    elif grounding.startswith("GO:") and not GO_ID_PATTERN.match(grounding):
                        raise SystemExit(
                            f"{n_ctx}: invalid GO grounding {grounding!r}; "
                            f"must match GO_ID_PATTERN"
                        )
                    raw_ndesc = node.get("description")
                    if raw_ndesc is not None and (
                        not isinstance(raw_ndesc, str) or not raw_ndesc.strip()
                    ):
                        raise SystemExit(
                            f"{n_ctx}: requires non-empty string 'description' when present"
                        )
                    raw_xrefs = node.get("xrefs")
                    if raw_xrefs is not None:
                        if not isinstance(raw_xrefs, list):
                            raise SystemExit(f"{n_ctx}: 'xrefs' must be a list")
                        seen_xrefs: set[str] = set()
                        for xr in raw_xrefs:
                            xr_str = xr.strip() if isinstance(xr, str) else ""
                            if not CURIE_PATTERN.match(xr_str):
                                raise SystemExit(f"{n_ctx}: invalid xref CURIE {xr!r}")
                            if xr_str in seen_xrefs or (grounding and xr_str == grounding):
                                raise SystemExit(f"{n_ctx}: duplicate xref {xr_str!r}")
                            seen_xrefs.add(xr_str)

            edges = graph.get("edges")
            if edges is not None:
                if not isinstance(edges, list) or not edges:
                    raise SystemExit(f"{g_ctx}: 'edges' must be a non-empty list")
                seen_edge_ids: set[str] = set()
                seen_edge_triples: set[tuple[str, str, str]] = set()
                seen_pred_by_id: dict[str, str] = {}
                seen_id_by_pred: dict[str, str] = {}
                seen_expressed_objects: set[str] = set()
                connected_node_ids: set[str] = set()
                for edge in edges:
                    if not isinstance(edge, dict):
                        raise SystemExit(f"{g_ctx}: each edge must be a mapping")
                    eid = (edge.get("edge_id") or "").strip() if isinstance(edge.get("edge_id"), str) else ""
                    if not eid:
                        raise SystemExit(f"{g_ctx}: edge missing 'edge_id'")
                    if not EDGE_ID_PATTERN.match(eid):
                        raise SystemExit(f"{g_ctx}: invalid edge_id {eid!r}")
                    if eid in seen_edge_ids:
                        raise SystemExit(f"{g_ctx}: duplicate edge_id {eid!r}")
                    seen_edge_ids.add(eid)
                    e_ctx = f"{g_ctx} edge {eid!r}"
                    unknown_e_keys = sorted(set(edge) - CAUSAL_EDGE_KEYS)
                    if unknown_e_keys:
                        raise SystemExit(f"{e_ctx}: unexpected CausalEdge keys: {unknown_e_keys}")
                    subj = (edge.get("subject") or "").strip() if isinstance(edge.get("subject"), str) else ""
                    raw_pred = edge.get("predicate")
                    pred = (raw_pred or "").strip() if isinstance(raw_pred, str) else ""
                    obj = (edge.get("object") or "").strip() if isinstance(edge.get("object"), str) else ""
                    if not subj or not pred or not obj:
                        raise SystemExit(f"{e_ctx}: requires non-empty 'subject', 'predicate', and 'object'")
                    if subj == obj:
                        raise SystemExit(f"{e_ctx}: self-loop subject == object {subj!r} is not allowed")
                    raw_pred_id = edge.get("predicate_id")
                    pred_id = ""
                    if raw_pred_id is not None:
                        pred_id = raw_pred_id.strip() if isinstance(raw_pred_id, str) else ""
                        if not CURIE_PATTERN.match(pred_id):
                            raise SystemExit(f"{e_ctx}: invalid 'predicate_id' CURIE {raw_pred_id!r}")
                    triple_key = (subj, pred_id or pred, obj)
                    if triple_key in seen_edge_triples:
                        raise SystemExit(f"{e_ctx}: duplicate parallel edge {triple_key!r}")
                    seen_edge_triples.add(triple_key)
                    if pred_id:
                        if pred_id in seen_pred_by_id and seen_pred_by_id[pred_id] != pred:
                            raise SystemExit(
                                f"{e_ctx}: predicate_id {pred_id!r} mapped to inconsistent "
                                f"predicate {pred!r} != {seen_pred_by_id[pred_id]!r}"
                            )
                        if pred in seen_id_by_pred and seen_id_by_pred[pred] != pred_id:
                            raise SystemExit(
                                f"{e_ctx}: predicate {pred!r} mapped to inconsistent "
                                f"predicate_id {pred_id!r} != {seen_id_by_pred[pred]!r}"
                            )
                        seen_pred_by_id[pred_id] = pred
                        seen_id_by_pred[pred] = pred_id
                    if nodes is not None:
                        if subj not in seen_node_ids:
                            raise SystemExit(
                                f"{e_ctx}: subject {subj!r} does not reference a defined node_id"
                            )
                        if obj not in seen_node_ids:
                            raise SystemExit(
                                f"{e_ctx}: object {obj!r} does not reference a defined node_id"
                            )
                        if node_types_by_id.get(obj) == "TAXON":
                            raise SystemExit(
                                f"{e_ctx}: object {obj!r} cannot target a TAXON node"
                            )
                        if pred_id == "RO:0002292":
                            if node_types_by_id.get(obj) != "GENE_OR_PROTEIN":
                                raise SystemExit(
                                    f"{e_ctx}: RO:0002292 (expresses) object {obj!r} "
                                    f"must be a GENE_OR_PROTEIN node"
                                )
                            if node_types_by_id.get(subj) == "TAXON":
                                if obj in seen_expressed_objects:
                                    raise SystemExit(
                                        f"{e_ctx}: duplicate RO:0002292 (expresses) edge targeting {obj!r}"
                                    )
                                seen_expressed_objects.add(obj)
                        connected_node_ids.add(subj)
                        connected_node_ids.add(obj)
                    ev_list = edge.get("evidence")
                    if not isinstance(ev_list, list) or not ev_list:
                        raise SystemExit(f"{e_ctx}: requires non-empty 'evidence' list")
                    seen_ev_refs: set[str] = set()
                    for ev in ev_list:
                        if not isinstance(ev, dict):
                            raise SystemExit(f"{e_ctx}: each evidence item must be a mapping")
                        unknown_ev_keys = sorted(set(ev) - EVIDENCE_ITEM_KEYS)
                        if unknown_ev_keys:
                            raise SystemExit(f"{e_ctx}: unexpected EvidenceItem keys: {unknown_ev_keys}")
                        ref = (
                            (ev.get("reference") or "").strip()
                            if isinstance(ev.get("reference"), str)
                            else ""
                        )
                        if not ref:
                            raise SystemExit(f"{e_ctx}: each evidence item requires non-empty 'reference'")
                        if not EVIDENCE_REFERENCE_PATTERN.match(ref):
                            raise SystemExit(f"{e_ctx}: invalid evidence reference {ref!r}")
                        if ref in seen_ev_refs:
                            raise SystemExit(f"{e_ctx}: duplicate evidence reference {ref!r}")
                        seen_ev_refs.add(ref)
                        for ev_field in ("snippet", "notes"):
                            raw_ev_val = ev.get(ev_field)
                            if raw_ev_val is not None and (
                                not isinstance(raw_ev_val, str) or not raw_ev_val.strip()
                            ):
                                raise SystemExit(
                                    f"{e_ctx}: evidence item requires non-empty string "
                                    f"{ev_field!r} when present"
                                )
                        raw_supports = ev.get("supports")
                        if "supports" in ev and (
                            not isinstance(raw_supports, str)
                            or raw_supports not in EVIDENCE_SUPPORT_LEVELS
                        ):
                            raise SystemExit(
                                f"{e_ctx}: invalid EvidenceItem 'supports' value {raw_supports!r}"
                            )
                        raw_ev_src = ev.get("evidence_source")
                        if "evidence_source" in ev and (
                            not isinstance(raw_ev_src, str)
                            or raw_ev_src not in EVIDENCE_SOURCE_VALUES
                        ):
                            raise SystemExit(
                                f"{e_ctx}: invalid EvidenceItem 'evidence_source' value "
                                f"{raw_ev_src!r}"
                            )
                if nodes is not None:
                    orphan_nodes = sorted(seen_node_ids - connected_node_ids)
                    if orphan_nodes:
                        raise SystemExit(
                            f"{g_ctx}: disconnected node_id(s) not referenced by any edge: {orphan_nodes}"
                        )


def validate_causal_graph_proteins(
    graphs_by_taxon: dict[str, list[dict[str, Any]]],
    *,
    uniprot_proteins: dict[str, dict[str, str]] | None = None,
    taxa: dict[str, dict[str, str]] | None = None,
    strains: dict[str, list[dict[str, str]]] | None = None,
) -> None:
    """Validate GENE_OR_PROTEIN nodes against pinned UniProtKB metadata, NCBI Taxonomy lineage,
    and BacDive strain inventory."""
    strain_taxa: dict[str, set[str]] | None = None
    if strains is not None:
        strain_taxa = defaultdict(set)
        for s_tid, s_rows in strains.items():
            for s_row in s_rows:
                sid = (s_row.get("strain_id") or "").strip()
                if sid:
                    strain_taxa[sid].add(s_tid)
    for tid, graphs in sorted(graphs_by_taxon.items()):
        if not NCBITAXON_ID_PATTERN.match(tid):
            raise SystemExit(f"invalid causal-graph taxon identifier {tid!r}")
        if taxa is not None:
            if tid not in taxa:
                raise SystemExit(f"{tid}: record taxon {tid} is absent from ncbitaxon_taxa.tsv")
            if not _taxon_is_species_or_below(taxa, tid):
                raise SystemExit(f"{tid}: record taxon {tid} must be species-or-below")
        for graph in graphs:
            gid = graph.get("graph_id", "<unnamed>")
            seen_protein_groundings: set[str] = set()
            for node in graph.get("nodes") or []:
                if not isinstance(node, dict):
                    continue
                if node.get("node_type") == "TAXON":
                    t_grounding = (
                        (node.get("grounding") or "").strip()
                        if isinstance(node.get("grounding"), str)
                        else ""
                    )
                    if t_grounding and taxa is not None:
                        t_ctx = f"{tid} graph {gid!r} node {node.get('node_id', '<unnamed>')!r}"
                        if t_grounding not in taxa:
                            raise SystemExit(
                                f"{t_ctx}: TAXON grounding {t_grounding} is absent from ncbitaxon_taxa.tsv"
                            )
                        if not _taxa_lineage_compatible(taxa, t_grounding, tid):
                            raise SystemExit(
                                f"{t_ctx}: TAXON grounding {t_grounding} is not lineage-consistent with {tid}"
                            )
                    continue
                if node.get("node_type") != "GENE_OR_PROTEIN":
                    continue
                nid = node.get("node_id", "<unnamed>")
                ctx = f"{tid} graph {gid!r} node {nid!r}"
                raw_grounding = node.get("grounding")
                grounding = (raw_grounding or "").strip() if isinstance(raw_grounding, str) else ""
                if not grounding.startswith("UniProtKB:"):
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN grounding must start with 'UniProtKB:'")
                if not UNIPROT_ID_PATTERN.match(grounding):
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN invalid 'grounding' {raw_grounding!r}")
                if grounding in seen_protein_groundings:
                    raise SystemExit(
                        f"{ctx}: duplicate GENE_OR_PROTEIN grounding {grounding!r} in graph {gid!r}"
                    )
                seen_protein_groundings.add(grounding)
                org_tid = (
                    (node.get("organism_taxon_id") or "").strip()
                    if isinstance(node.get("organism_taxon_id"), str)
                    else ""
                )
                if not NCBITAXON_ID_PATTERN.match(org_tid):
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN missing valid 'organism_taxon_id'")
                raw_strain_id = node.get("strain_id")
                strain_id = ""
                if raw_strain_id is not None:
                    strain_id = raw_strain_id.strip() if isinstance(raw_strain_id, str) else ""
                    if not BACDIVE_STRAIN_ID_PATTERN.match(strain_id):
                        raise SystemExit(f"{ctx}: GENE_OR_PROTEIN invalid 'strain_id' {raw_strain_id!r}")
                status = node.get("entry_status")
                if status not in ("SWISS_PROT", "TREMBL"):
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN invalid 'entry_status' {status!r}")
                gene_symbol = (node.get("gene_symbol") or "").strip() if node.get("gene_symbol") else ""
                locus_tag = (node.get("locus_tag") or "").strip() if node.get("locus_tag") else ""
                if not (gene_symbol or locus_tag):
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN requires 'gene_symbol' or 'locus_tag'")
                proteome_id = (node.get("proteome_id") or "").strip() if node.get("proteome_id") else ""
                if proteome_id and not PROTEOME_ID_PATTERN.match(proteome_id):
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN invalid 'proteome_id' {proteome_id!r}")
                seq_len = node.get("sequence_length")
                if not isinstance(seq_len, int) or isinstance(seq_len, bool) or seq_len <= 0:
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN requires positive integer 'sequence_length'")
                crc64 = node.get("sequence_crc64")
                if not isinstance(crc64, str) or not CRC64_PATTERN.match(crc64):
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN requires 16-hex 'sequence_crc64'")
                seq_ver = node.get("sequence_version")
                if not isinstance(seq_ver, int) or isinstance(seq_ver, bool) or seq_ver <= 0:
                    raise SystemExit(f"{ctx}: GENE_OR_PROTEIN requires positive integer 'sequence_version'")
                node_ecs = [
                    x for x in (node.get("xrefs") or []) if isinstance(x, str) and x.startswith("EC:")
                ]
                for ec in node_ecs:
                    if not EC_NUMBER_PATTERN.match(ec):
                        raise SystemExit(f"{ctx}: invalid EC xref {ec!r}")

                if uniprot_proteins is not None:
                    ref = uniprot_proteins.get(grounding)
                    if ref is None:
                        raise SystemExit(
                            f"{ctx}: {grounding} is not registered in curation/uniprot_proteins.tsv"
                        )
                    if status != ref["entry_status"]:
                        raise SystemExit(
                            f"{ctx}: entry_status {status!r} != {ref['entry_status']!r} for {grounding}"
                        )
                    if org_tid != ref["organism_taxon_id"]:
                        expected_org = ref["organism_taxon_id"]
                        raise SystemExit(
                            f"{ctx}: organism_taxon_id {org_tid!r} != {expected_org!r} for {grounding}"
                        )
                    if proteome_id != ref["proteome_id"]:
                        raise SystemExit(
                            f"{ctx}: proteome_id {proteome_id!r} != {ref['proteome_id']!r} for {grounding}"
                        )
                    if locus_tag != ref["locus_tag"]:
                        raise SystemExit(
                            f"{ctx}: locus_tag {locus_tag!r} != {ref['locus_tag']!r} for {grounding}"
                        )
                    ref_gene = ref["gene_symbol"]
                    allowed_genes = {ref_gene} if ref_gene else {"", ref["locus_tag"]}
                    if gene_symbol not in allowed_genes:
                        raise SystemExit(
                            f"{ctx}: gene_symbol {gene_symbol!r} != {ref_gene!r} for {grounding}"
                        )
                    if seq_len != int(ref["sequence_length"]):
                        raise SystemExit(
                            f"{ctx}: sequence_length {seq_len} != {ref['sequence_length']} for {grounding}"
                        )
                    if crc64 != ref["sequence_crc64"]:
                        raise SystemExit(
                            f"{ctx}: sequence_crc64 {crc64!r} != {ref['sequence_crc64']!r} for {grounding}"
                        )
                    if seq_ver != int(ref["sequence_version"]):
                        raise SystemExit(
                            f"{ctx}: sequence_version {seq_ver} != {ref['sequence_version']} for {grounding}"
                        )
                    ref_ecs = split(ref["ec_numbers"])
                    if any(ec not in ref_ecs for ec in node_ecs):
                        raise SystemExit(
                            f"{ctx}: EC xrefs {node_ecs} do not match reference {ref_ecs} for {grounding}"
                        )

                if taxa is not None:
                    if org_tid not in taxa:
                        raise SystemExit(
                            f"{ctx}: organism_taxon_id {org_tid} is absent from ncbitaxon_taxa.tsv"
                        )
                    if not _taxon_is_species_or_below(taxa, org_tid):
                        raise SystemExit(
                            f"{ctx}: organism_taxon_id {org_tid} must be species-or-below"
                        )
                    org_lineage = _taxon_lineage(taxa, org_tid)
                    tid_lineage = _taxon_lineage(taxa, tid)
                    lineage_ok = (
                        org_tid == tid
                        or tid in org_lineage
                        or (org_tid in tid_lineage and _taxon_is_species_or_below(taxa, org_tid))
                    )
                    if not lineage_ok:
                        raise SystemExit(
                            f"{ctx}: organism_taxon_id {org_tid} is not lineage-consistent with {tid}"
                        )

                if strain_id and strain_taxa is not None:
                    linked_tids = strain_taxa.get(strain_id)
                    if not linked_tids:
                        raise SystemExit(
                            f"{ctx}: strain_id {strain_id!r} is absent from bacdive_strains.tsv"
                        )
                    if taxa is not None:
                        strain_lineage_ok = any(
                            s_tid in taxa
                            and (s_tid == tid or tid in _taxon_lineage(taxa, s_tid))
                            and _taxa_lineage_compatible(taxa, s_tid, org_tid)
                            for s_tid in linked_tids
                        )
                        if not strain_lineage_ok:
                            raise SystemExit(
                                f"{ctx}: strain_id {strain_id!r} (taxa {sorted(linked_tids)}) "
                                f"is not lineage-consistent with {tid} and {org_tid}"
                            )


def validate_causal_graph_events(
    events_by_taxon: dict[str, list[dict[str, Any]]],
) -> None:
    """Validate CurationEvent mappings in causal-graph overlay curation_history."""
    for tid, events in sorted(events_by_taxon.items()):
        prev_ts = ""
        for idx, event in enumerate(events):
            ctx = f"{tid} curation_history[{idx}]"
            if not isinstance(event, dict):
                raise SystemExit(f"{ctx}: event must be a mapping")
            unknown_keys = sorted(set(event) - CURATION_EVENT_KEYS)
            if unknown_keys:
                raise SystemExit(f"{ctx}: unexpected CurationEvent keys: {unknown_keys}")
            raw_ts = event.get("timestamp")
            ts = (raw_ts or "").strip() if isinstance(raw_ts, str) else ""
            if not ts or not ISO_UTC_TIMESTAMP_PATTERN.match(ts):
                raise SystemExit(f"{ctx}: invalid ISO-8601 UTC timestamp {raw_ts!r}")
            if ts < prev_ts:
                raise SystemExit(
                    f"{ctx}: timestamp {ts!r} precedes previous event {prev_ts!r}"
                )
            prev_ts = ts
            for req_field in ("curator", "action", "changes"):
                raw_val = event.get(req_field)
                val = (raw_val or "").strip() if isinstance(raw_val, str) else ""
                if not val:
                    raise SystemExit(f"{ctx}: requires non-empty {req_field!r}")
            if "llm_assisted" in event and not isinstance(event["llm_assisted"], bool):
                raise SystemExit(f"{ctx}: 'llm_assisted' must be a boolean")


def load_causal_graphs(
    path: Path = CAUSAL_GRAPHS_DIR,
    *,
    uniprot_path: Path | None = None,
    taxa: dict[str, dict[str, str]] | None = None,
    strains: dict[str, list[dict[str, str]]] | None = None,
) -> tuple[dict[str, list[dict[str, Any]]], dict[str, list[dict[str, Any]]]]:
    """Read maintained causal-graph overlays from ``curation/causal_graphs/*.yaml``.

    Returns ``(graphs_by_taxon, events_by_taxon)`` keyed by ``TaxonRecord.identifier``.
    Overlays survive ``just seed-apply --force`` and ``just verify-corpus`` because
    ``build_document()`` merges them deterministically into ``doc["causal_graphs"]``
    and appends any declared ``curation_history`` events.
    """
    if not path.exists():
        return {}, {}
    graphs_by_taxon: dict[str, list[dict[str, Any]]] = {}
    events_by_taxon: dict[str, list[dict[str, Any]]] = {}
    allowed_top_keys = {"identifier", "causal_graphs", "curation_history"}
    for overlay_file in sorted(path.glob("*.yaml")):
        data = yaml.safe_load(overlay_file.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise SystemExit(f"{overlay_file}: causal-graph overlay must be a YAML mapping")
        unknown = set(data) - allowed_top_keys
        if unknown:
            raise SystemExit(
                f"{overlay_file}: unexpected top-level keys in causal-graph overlay: {sorted(unknown)}"
            )
        identifier = (data.get("identifier") or "").strip() if isinstance(data.get("identifier"), str) else ""
        if not identifier:
            raise SystemExit(f"{overlay_file}: missing or invalid 'identifier'")
        if identifier in graphs_by_taxon:
            raise SystemExit(f"{overlay_file}: duplicate causal-graph overlay for {identifier}")
        graphs = data.get("causal_graphs")
        if not isinstance(graphs, list) or not graphs:
            raise SystemExit(f"{overlay_file}: 'causal_graphs' must be a non-empty list")
        seen_graph_ids: set[str] = set()
        for graph in graphs:
            if not isinstance(graph, dict):
                raise SystemExit(f"{overlay_file}: each causal_graphs entry must be a mapping")
            gid = (graph.get("graph_id") or "").strip() if isinstance(graph.get("graph_id"), str) else ""
            if not gid:
                raise SystemExit(f"{overlay_file}: causal_graphs entry missing 'graph_id'")
            if gid in seen_graph_ids:
                raise SystemExit(f"{overlay_file}: duplicate graph_id {gid!r} for {identifier}")
            seen_graph_ids.add(gid)
        graphs_by_taxon[identifier] = graphs
        events = data.get("curation_history")
        if events is not None:
            if not isinstance(events, list) or any(not isinstance(e, dict) for e in events):
                raise SystemExit(f"{overlay_file}: 'curation_history' must be a list of event mappings")
            events_by_taxon[identifier] = events
    for tid, graphs in sorted(graphs_by_taxon.items()):
        for graph in graphs:
            gid = (graph.get("graph_id") or "").strip() if isinstance(graph.get("graph_id"), str) else ""
            title = (graph.get("title") or "").strip() if isinstance(graph.get("title"), str) else ""
            if not title:
                raise SystemExit(f"{tid} graph {gid!r}: requires non-empty 'title'")
            nodes = graph.get("nodes")
            if not isinstance(nodes, list) or not nodes:
                raise SystemExit(f"{tid} graph {gid!r}: 'nodes' must be a non-empty list")
            edges = graph.get("edges")
            if not isinstance(edges, list) or not edges:
                raise SystemExit(f"{tid} graph {gid!r}: 'edges' must be a non-empty list")
    validate_causal_graph_structure(graphs_by_taxon)
    validate_causal_graph_events(events_by_taxon)
    resolved_uniprot_path = uniprot_path
    if resolved_uniprot_path is None and UNIPROT_PROTEINS_PATH.exists():
        resolved_uniprot_path = UNIPROT_PROTEINS_PATH
    uniprot_proteins = (
        load_uniprot_proteins(resolved_uniprot_path, taxa=taxa) if resolved_uniprot_path else None
    )
    validate_causal_graph_proteins(
        graphs_by_taxon,
        uniprot_proteins=uniprot_proteins,
        taxa=taxa,
        strains=strains,
    )
    return graphs_by_taxon, events_by_taxon


def load_inventory() -> Inventory:
    taxa = {r["taxon_id"]: r for r in read_tsv("ncbitaxon_taxa.tsv")}
    gtdb: dict[str, list[dict[str, str]]] = defaultdict(list)
    for r in read_tsv("gtdb_mappings.tsv"):
        gtdb[r["ncbitaxon_id"]].append(r)
    lpsn = {r["lpsn_id"]: r for r in read_tsv("lpsn_names.tsv")}
    lpsn_by_taxon: dict[str, list[str]] = defaultdict(list)
    for lid, r in lpsn.items():
        for tid in split(r["ncbitaxon_ids"]):
            lpsn_by_taxon[tid].append(lid)
    strains: dict[str, list[dict[str, str]]] = defaultdict(list)
    for r in read_tsv("bacdive_strains.tsv"):
        for tid in split(r["taxon_ids"]):
            strains[tid].append(r)
    cc_strains: dict[str, list[str]] = defaultdict(list)
    for r in read_tsv("culture_collection_strains.tsv"):
        for tid in split(r["taxon_ids"]):
            cc_strains[tid].append(r["strain_id"])
    media = {r["taxon_id"]: r for r in read_tsv("mediadive_taxa.tsv")}
    gold = {r["taxon_id"]: int(r["organism_count"]) for r in read_tsv("gold_organisms.tsv")}
    madin = {r["taxon_id"]: int(r["assertion_count"]) for r in read_tsv("madin_taxa.tsv")}
    bacto = {r["taxon_id"]: int(r["assertion_count"]) for r in read_tsv("bactotraits_taxa.tsv")}
    strain_assemblies: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in read_tsv("strain_assemblies.tsv"):
        strain_assemblies[r["strain_id"]].append(r)
    strain_genome_records: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in read_tsv("strain_genome_records.tsv"):
        strain_genome_records[r["strain_id"]].append(r)
    for strain_id, records in atb.genome_records(ATB_DIR).items():
        strain_genome_records[strain_id].extend(records)
    strain_related_records: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in read_tsv("strain_related_records.tsv"):
        strain_related_records[r["strain_id"]].append(r)
    # The converter validates the committed overlay and requires its manifest;
    # missing source evidence must not silently seed a partial production corpus.
    si_assemblies, si_related = straininfo.record_links(STRAININFO_DIR)
    for strain_id, records in si_assemblies.items():
        strain_assemblies[strain_id].extend(records)
    for strain_id, records in si_related.items():
        strain_related_records[strain_id].extend(records)
    causal_graphs, causal_graph_events = load_causal_graphs(CAUSAL_GRAPHS_DIR)
    validate_causal_graph_proteins(
        {tid: graphs for tid, graphs in causal_graphs.items() if tid in taxa},
        taxa=taxa,
        strains=strains if set(causal_graphs) <= set(taxa) else None,
    )
    return Inventory(taxa, gtdb, lpsn, lpsn_by_taxon, strains, cc_strains, media, gold, madin, bacto,
                     strain_assemblies, strain_genome_records, strain_related_records,
                     causal_graphs, causal_graph_events)


# ---------------------------------------------------------------------------
# Scope
# ---------------------------------------------------------------------------

def scope_retirement(row: dict[str, str]) -> str:
    """A retained identifier is not a current NCBI taxon."""
    successor = row.get("retired_into")
    if not successor:
        return ""
    status = "deleted by NCBI" if successor == "deleted" else f"merged into {successor}"
    return f"retained as DEPRECATED ({status})"


def load_scope(path: Path = SCOPE_PATH) -> dict[str, dict[str, str]]:
    """The committed corpus scope: identifier -> {added, reason}."""
    if not path.exists():
        return {}
    scope: dict[str, dict[str, str]] = {}
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for line_no, row in enumerate(reader, start=2):
            identifier = (row.get("identifier") or "").strip()
            if not identifier:
                raise SystemExit(f"{path}:{line_no}: blank identifier")
            if identifier in scope:
                raise SystemExit(f"{path}:{line_no}: duplicate identifier {identifier}")
            scope[identifier] = {"added": row.get("added") or "", "reason": row.get("reason") or ""}
    return scope


# ---------------------------------------------------------------------------
# Concepts
# ---------------------------------------------------------------------------

@dataclass
class Concept:
    identifier: str
    label: str
    rank: str
    domain: str
    row: dict[str, str]
    sources: set[str] = field(default_factory=set)
    scope_reason: str = ""


def build_concepts(inv: Inventory, identifiers: list[str]) -> list[Concept]:
    concepts = []
    for tid in identifiers:
        row = inv.taxa.get(tid)
        if row is None:
            raise SystemExit(f"{tid} is not in data/raw/ncbitaxon_taxa.tsv; re-extract or fix the scope")
        if not inv.is_species_or_below(tid):
            raise SystemExit(
                f"{tid} ({row['label']}, rank {row['rank'] or 'NO_RANK'}) is above species level. "
                "TaxonMech records are species and strains only; higher taxa appear as lineage entries. "
                "Remove it from curation/seed_scope.tsv."
            )
        c = Concept(tid, row["label"], row["rank"] or "NO_RANK", inv.domain(tid), row)
        c.sources = set(split(row["attested_by"]))
        if inv.gtdb.get(tid):
            c.sources.add("gtdb")
        concepts.append(c)
    return concepts


def _bool(value: str) -> bool | None:
    return {"1": True, "0": False}.get(value)


def build_document(concept: Concept, inv: Inventory) -> dict[str, Any]:
    tid = concept.identifier
    row = concept.row
    doc: dict[str, Any] = {
        "identifier": tid,
        "label": concept.label,
        "rank": concept.rank,
        "taxon_domain": concept.domain,
    }
    if row.get("parent_id"):
        doc["parent_taxon"] = row["parent_id"]
    lineage = inv.lineage(tid)
    if lineage:
        doc["lineage"] = [
            {"taxon_id": a, "taxon_label": inv.taxa[a]["label"], "rank": inv.taxa[a]["rank"] or "NO_RANK"}
            for a in lineage
        ]
    doc["grounding_status"] = "EXACT"
    doc["mapping_status"] = "DEPRECATED" if row.get("retired_into") else "SEEDED"
    if not hasattr(inv, "_replaces"):
        inv._replaces = defaultdict(list)
        for old, old_row in inv.taxa.items():
            successor = old_row.get("retired_into", "")
            if successor.startswith("NCBITaxon:"):
                inv._replaces[successor].append(old)
    if inv._replaces.get(tid):
        doc["replaces"] = sorted(inv._replaces[tid], key=id_key)

    # --- synonyms -----------------------------------------------------------
    synonyms: dict[tuple[str, str, str], dict[str, str]] = {}

    def add_syn(text: str, kind: str, source: str, source_id: str = "") -> None:
        if not text or text == concept.label:
            return
        key = (text, kind, source)
        if key not in synonyms:
            entry = {"synonym_text": text, "synonym_type": kind, "source": source}
            if source_id:
                entry["source_id"] = source_id
            synonyms[key] = entry

    for kind, column in (("EXACT_SYNONYM", "exact_synonyms"), ("RELATED_SYNONYM", "related_synonyms"),
                         ("BROAD_SYNONYM", "broad_synonyms")):
        for text in split(row.get(column, "")):
            add_syn(text, kind, "NCBITaxon")

    # --- nomenclature (LPSN) ---------------------------------------------------
    nomenclature = []
    xrefs: set[str] = set()
    type_strain_ids: set[str] = set()
    for lid in sorted(inv.lpsn_by_taxon.get(tid, []), key=lambda x: int(x.split(":")[1])):
        name = inv.lpsn[lid]
        entry: dict[str, Any] = {"source": "LPSN", "name_id": lid, "name": name["name"]}
        if name.get("rank"):
            entry["rank"] = name["rank"]
        if name.get("authority"):
            entry["authority"] = name["authority"]
        if name.get("status"):
            entry["nomenclatural_status"] = name["status"]
        for key in ("validly_published", "legitimate", "is_correct_name"):
            flag = _bool(name.get(key, ""))
            if flag is not None:
                entry[key] = flag
        if name.get("url"):
            entry["url"] = name["url"]
        designations = split(name.get("type_strain_ids", ""))
        if designations:
            entry["type_strain_designations"] = designations
            type_strain_ids.update(designations)
        # LPSN cites DOIs as `doi:`; the Mech family writes references as `DOI:`.
        pubs = sorted({("DOI:" + p[4:]) if p.startswith("doi:") else p
                       for p in split(name.get("publications", ""))})
        if pubs:
            entry["publications"] = pubs
        seqs = split(name.get("sequence_accessions", ""))
        if seqs:
            entry["sequence_accessions"] = seqs
        if name.get("deprecated") == "1":
            entry["notes"] = "LPSN marks this name deprecated (a synonym of a later correct name)."
        nomenclature.append(entry)
        if name.get("is_correct_name") == "1" and name.get("deprecated") != "1":
            xrefs.add(lid)
        current = name.get("is_correct_name") == "1" and name.get("deprecated") != "1"
        if name["name"] != concept.label:
            # A name LPSN lists as a synonym is usually heterotypic (a
            # different type strain), which is not an exact synonym (#7).
            add_syn(name["name"], "EXACT_SYNONYM" if current else "RELATED_SYNONYM", "LPSN", lid)
        # Names LPSN links with same_as, in either direction: kg-microbe
        # points the edge from the synonym to the correct name (#3).
        for other in split(name.get("synonyms", "")) + split(name.get("synonym_of", "")):
            other_row = inv.lpsn.get(other)
            if other_row and other_row["name"]:
                add_syn(other_row["name"], "RELATED_SYNONYM", "LPSN", other)
    if nomenclature:
        doc["nomenclature"] = nomenclature

    # --- taxonomy mappings (GTDB) ----------------------------------------------
    identity_id, identity_note = inv.gtdb_identity(concept)
    if identity_id:
        xrefs.add(identity_id)
    mappings = []
    for m in inv.gtdb.get(tid, []):
        identity = m["gtdb_id"] == identity_id
        entry: dict[str, Any] = {
            "source": "GTDB",
            "source_id": m["gtdb_id"],
            "source_label": m["gtdb_label"],
            "mapping_predicate": m["predicate"],
            "genome_count": int(m["genome_count"]),
        }
        if identity:
            entry["notes"] = identity_note
        elif m["predicate"] == "skos:broadMatch":
            entry["notes"] = "Pooled GTDB classification of genomes labelled with this NCBI taxon."
        else:
            entry["notes"] = "Species identity is unresolved for this mapping."
        mappings.append(entry)
        if identity and gtdb_label(m["gtdb_label"]) == gtdb_label(m["gtdb_id"].removeprefix("GTDB:")):
            spelling = gtdb_label(m["gtdb_label"]).removeprefix("s__")
            kind = "EXACT_SYNONYM" if NAMED_SPECIES.fullmatch(spelling) else "RELATED_SYNONYM"
            add_syn(spelling, kind, "GTDB", m["gtdb_id"])
    mappings.sort(key=lambda m: (m["source_id"] != identity_id, -m["genome_count"], m["source_id"]))
    if mappings:
        doc["taxonomy_mappings"] = mappings

    if synonyms:
        doc["synonyms"] = sorted(synonyms.values(), key=lambda s: (s["synonym_text"], s["source"]))
    if xrefs:
        doc["xrefs"] = sorted(xrefs)
    if row.get("genetic_code"):
        doc["genetic_code"] = int(row["genetic_code"])

    # --- strains (BacDive) ------------------------------------------------------
    # BacDive files a type strain under a strain-level taxon ("Acinetobacter
    # baumannii ATCC 19606 = CIP 70.34") at least as often as under the
    # species, so a record gathers the strains of its whole NCBI subtree.
    # Every record is species-level or below, so the subtree is small.
    strain_sources: list[tuple[str, dict[str, str]]] = [(tid, s) for s in inv.strains.get(tid, [])]
    descendant_taxa: list[str] = []
    for desc in inv.descendants(tid):
        rows = inv.strains.get(desc, [])
        if rows:
            descendant_taxa.append(desc)
            strain_sources.extend((desc, s) for s in rows)
    seen_strains: set[str] = set()
    strain_rows = []
    entries = []
    for filed_under, s in strain_sources:
        if s["strain_id"] in seen_strains:
            continue
        seen_strains.add(s["strain_id"])
        strain_rows.append(s)
        ccs = split(s.get("culture_collection_ids", ""))
        entry: dict[str, Any] = {
            "strain_id": s["strain_id"],
            "source": "BACDIVE",
            "source_id": f"bacdive:{s['bacdive_id']}",
        }
        if s.get("designation"):
            entry["designation"] = s["designation"]
        if filed_under != tid:
            entry["classified_as"] = filed_under
        if ccs:
            entry["culture_collection_ids"] = ccs
        if type_strain_ids & set(ccs):
            entry["is_type_strain"] = True
        if s.get("medium_count") and int(s["medium_count"]):
            entry["medium_count"] = int(s["medium_count"])
        assemblies = inv.strain_assemblies.get(s["strain_id"], [])
        if assemblies:
            entry["genome_assemblies"] = [
                {key: value for key, value in assembly.items() if key != "strain_id" and value}
                for assembly in assemblies
            ]
        genome_records = inv.strain_genome_records.get(s["strain_id"], [])
        if genome_records:
            entry["genome_records"] = [
                {key: value for key, value in genome.items() if key != "strain_id" and value}
                for genome in genome_records
            ]
        related_records = inv.strain_related_records.get(s["strain_id"], [])
        if related_records:
            entry["related_records"] = [
                {key: value for key, value in related.items() if key != "strain_id" and value}
                for related in related_records
            ]
        entries.append(entry)
    # Type strains first, then the best-deposited, then by BacDive id.
    entries.sort(key=lambda e: (
        not e.get("is_type_strain", False),
        -len(e.get("culture_collection_ids") or []),
        int(e["source_id"].split(":")[1]),
    ))
    doc["strain_count"] = len(entries)
    if entries:
        doc["strains"] = entries[:STRAIN_LISTING_CAP]

    # --- source attestations ----------------------------------------------------
    attestations: list[dict[str, Any]] = [{
        "source": "NCBITAXON",
        "source_id": tid,
        "source_label": concept.label,
        "assertion_count": 1,
        "assertion_unit": "NAME",
    }]
    if row.get("taxonomy_snapshot"):
        attestations[0]["notes"] = f"NCBI taxonomy snapshot: {row['taxonomy_snapshot']}."
    if row.get("retired_into"):
        successor = row["retired_into"]
        attestations[0]["notes"] = (
            "Retired NCBI identifier; "
            f"{'merged into ' + successor if successor != 'deleted' else 'deleted by NCBI'}. "
            f"Prior taxonomy values retained from {row.get('taxonomy_snapshot', 'the preceding inventory')}."
        )
    if nomenclature:
        correct = [n for n in nomenclature if n.get("is_correct_name")]
        chosen = correct[0] if correct else nomenclature[0]
        attestations.append({
            "source": "LPSN",
            "source_id": chosen["name_id"],
            "source_label": chosen["name"],
            "mapping_predicate": "skos:closeMatch",
            "assertion_count": len(nomenclature),
            "assertion_unit": "NAME",
        })
    if mappings:
        primary = mappings[0]
        if primary["source_id"] == identity_id:
            attestation = {
                "source": "GTDB", "source_id": identity_id, "source_label": primary["source_label"],
                "mapping_predicate": primary["mapping_predicate"],
                "assertion_count": primary["genome_count"], "assertion_unit": "GENOME",
            }
            if len(mappings) > 1:
                extra = len(mappings) - 1
                noun = "classification" if extra == 1 else "classifications"
                attestation["notes"] = f"See {extra} additional source {noun} in taxonomy_mappings."
        else:
            attestation = {"source": "GTDB", "source_label": "GTDB species mappings",
                           "notes": "See taxonomy_mappings for the source clusters and their genome counts."}
            if len(mappings) > 1:
                # Without an identified cluster the mappings are sorted by decreasing size.
                largest = primary["genome_count"]
                unit = "genome" if largest == 1 else "genomes"
                attestation["notes"] = (
                    f"The largest of {len(mappings)} mapped GTDB clusters has {largest} {unit}. "
                    f"See the other {len(mappings) - 1} in taxonomy_mappings."
                )
        attestations.append(attestation)
    if strain_rows or inv.cc_strains.get(tid):
        deposits = {c for s in strain_rows for c in split(s.get("culture_collection_ids", ""))}
        cc_only = [c for c in inv.cc_strains.get(tid, []) if c not in deposits]
        notes = []
        if descendant_taxa:
            from_desc = sum(1 for e in entries if e.get("classified_as"))
            notes.append(f"{from_desc} strains are filed under {len(descendant_taxa)} descendant "
                         "NCBI taxa (see classified_as).")
        if cc_only:
            notes.append(f"{len(cc_only)} further culture-collection deposits are classified here "
                         "without a BacDive entry of their own.")
        attestations.append({
            "source": "BACDIVE",
            "source_id": tid,
            "source_label": concept.label,
            "assertion_count": len(strain_rows),
            "assertion_unit": "STRAIN",
            **({"notes": " ".join(notes)} if notes else {}),
        })
    # These counts are direct-only: unlike strains, records filed under
    # descendant taxa are not gathered (#8; see docs/HARMONIZATION.md).
    direct = ({"notes": "Records filed directly under this taxon; descendant taxa are not gathered."}
              if inv.descendants(tid) else {})
    for source, table, unit, value in (
        ("MEDIADIVE", inv.media, "MEDIUM", lambda r: int(r["medium_count"])),
        ("GOLD", inv.gold, "ORGANISM", lambda n: n),
        ("MADIN", inv.madin, "TRAIT_ASSERTION", lambda n: n),
        ("BACTOTRAITS", inv.bacto, "TRAIT_ASSERTION", lambda n: n),
    ):
        if tid in table:
            attestations.append({
                "source": source,
                "source_id": tid,
                "source_label": concept.label,
                "assertion_count": value(table[tid]),
                "assertion_unit": unit,
                **direct,
            })
    doc["source_attestations"] = attestations

    sources = sorted({a["source"] for a in attestations})
    # Core proposals capture a count at admission. Report the current, deduplicated count.
    reason = concept.scope_reason or "--all."
    if reason.startswith("core rule: "):
        reason = re.sub(r"(?<=, )[0-9]+(?= BacDive strains,)", str(doc["strain_count"]), reason)
    record_curation_event(
        doc,
        curator=SEED_CURATOR,
        action="SEEDED_FROM_SOURCES",
        changes=(
            "Seeded from data/raw/, data/atb/ and data/straininfo/ inventories; "
            f"attested by {', '.join(sources)}. In scope: {reason}"
        ),
        timestamp=SEED_TIMESTAMP,
    )
    overlay_graphs = inv.causal_graphs.get(tid)
    if overlay_graphs:
        doc["causal_graphs"] = [copy.deepcopy(g) for g in overlay_graphs]
        for event in inv.causal_graph_events.get(tid, []):
            record_curation_event(
                doc,
                curator=event.get("curator") or "curate-causal-graphs",
                action=event.get("action") or "ADDED_CAUSAL_GRAPHS",
                changes=event.get("changes"),
                llm_assisted=bool(event.get("llm_assisted", False)),
                timestamp=event.get("timestamp") or SEED_TIMESTAMP,
            )
    return doc


SEED_TIMESTAMP = _seed_timestamp()


# ---------------------------------------------------------------------------
# Filenames
# ---------------------------------------------------------------------------

def load_lockfile(path: Path = PATHS_LOCKFILE) -> dict[str, str]:
    """Read the committed identifier -> slug assignments.

    Missing file is not an error: the first seed of a fresh corpus mints every
    slug. Malformed or unsafe slugs ARE an error — the file is hand-editable,
    and a slug containing a path separator would write outside the corpus.
    """
    if not path.exists():
        return {}
    lock: dict[str, str] = {}
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for line_no, row in enumerate(reader, start=2):
            identifier = (row.get("identifier") or "").strip()
            slug = (row.get("slug") or "").strip()
            if not identifier or not slug:
                raise SystemExit(f"{path}:{line_no}: blank identifier or slug")
            if not SLUG_PATTERN.match(slug):
                raise SystemExit(
                    f"{path}:{line_no}: unsafe slug {slug!r} — slugs must match "
                    f"{SLUG_PATTERN.pattern} so they cannot escape {TAXA_DIR.name}/"
                )
            if identifier in lock:
                raise SystemExit(f"{path}:{line_no}: duplicate identifier {identifier}")
            lock[identifier] = slug
    taken: dict[str, str] = {}
    for identifier, slug in lock.items():
        if slug in taken:
            raise SystemExit(f"{path}: slug {slug!r} claimed by both {taken[slug]} and {identifier}")
        taken[slug] = identifier
    return lock


def write_lockfile(assignments: dict[str, str], path: Path = PATHS_LOCKFILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["identifier", "slug"], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for identifier in sorted(assignments):
            writer.writerow({"identifier": identifier, "slug": assignments[identifier]})


def assign_paths(concepts: list[Concept], lockfile: dict[str, str] | None = None
                 ) -> tuple[dict[str, Path], dict[str, str]]:
    """Map each concept to its output file. Returns (paths, slug assignments).

    Filenames are pinned by ``data/taxa/PATHS.tsv``: a concept already in the
    lockfile keeps its slug, always; a new concept takes ``slugify(label)``, or
    ``<base>__<id hash>`` when that is taken (NCBI has homonyms across
    kingdoms, and the corpus will grow around every record). Slugs are unique
    corpus-wide, so a record moving between domain directories cannot collide.
    Renaming a record is a deliberate edit to PATHS.tsv followed by a re-seed.
    """
    lockfile = lockfile or {}
    assignments: dict[str, str] = {}
    taken: set[str] = set()
    ordered = sorted(concepts, key=lambda c: c.identifier)
    for concept in ordered:
        slug = lockfile.get(concept.identifier)
        if slug is not None:
            assignments[concept.identifier] = slug
            taken.add(slug)
    for concept in ordered:
        if concept.identifier in assignments:
            continue
        base = slugify(concept.label)
        if base not in taken:
            slug = base
        else:
            suffix = hashlib.sha1(concept.identifier.encode()).hexdigest()[:8]
            slug = f"{base}__{suffix}"
            if slug in taken:
                raise SystemExit(f"slug collision for {concept.identifier}: both {base!r} and {slug!r} "
                                 f"are taken. Resolve by hand in {PATHS_LOCKFILE}.")
        assignments[concept.identifier] = slug
        taken.add(slug)
    paths = {c.identifier: TAXA_DIR / c.domain.lower() / f"{assignments[c.identifier]}.yaml" for c in ordered}
    return paths, assignments


def find_stale_files(expected: set[Path]) -> list[Path]:
    return sorted(p for p in TAXA_DIR.rglob("*.yaml") if p not in expected)


# ---------------------------------------------------------------------------
# Corpus
# ---------------------------------------------------------------------------

@dataclass
class Corpus:
    concepts: list[Concept]
    inventory: Inventory
    scope: dict[str, dict[str, str]]


def build_corpus(*, everything: bool = False) -> Corpus:
    inv = load_inventory()
    scope = load_scope()
    if everything:
        identifiers = sorted(
            (
                t
                for t, r in inv.taxa.items()
                if inv.is_species_or_below(t)
                and (r.get("attested_by") or inv.has_attested_descendant(t))
            ),
            key=id_key,
        )
    else:
        identifiers = sorted(scope, key=id_key)
    concepts = build_concepts(inv, identifiers)
    for c in concepts:
        c.scope_reason = scope.get(c.identifier, {}).get("reason", "")
    return Corpus(concepts, inv, scope)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--apply", action="store_true", help="Write files (default is a dry-run report).")
    parser.add_argument("--force", action="store_true", help="Overwrite records that already exist.")
    parser.add_argument("--prune", action="store_true",
                        help="Delete record files the current assignment does not account for. "
                             "Ignored on --only/--limit runs, whose path set is not authoritative.")
    parser.add_argument("--only", nargs="*", metavar="IDENTIFIER",
                        help="Seed only these identifiers (they must be in scope, or pass --all). "
                             "Use for the one-record canary before a bulk run.")
    parser.add_argument("--limit", type=int, help="Seed at most N records (after sorting by identifier).")
    parser.add_argument("--all", action="store_true",
                        help="Seed every attested species-or-below taxon in the inventory, "
                             "not just curation/seed_scope.tsv.")
    args = parser.parse_args(argv)

    corpus = build_corpus(everything=args.all)
    concepts = corpus.concepts
    inv = corpus.inventory

    print("=== scope ===")
    print(f"  taxa in inventory:     {len(inv.taxa)} "
          f"({sum(1 for r in inv.taxa.values() if r.get('attested_by'))} attested)")
    print(f"  taxa in scope:         {len(concepts)}" + (" (--all)" if args.all else
          f" (from {SCOPE_PATH.relative_to(REPO_ROOT)})"))
    for concept in concepts:
        if note := scope_retirement(concept.row):
            print(f"  {concept.identifier} {note}")
    print("\n=== domain ===")
    for domain, count in Counter(c.domain for c in concepts).most_common():
        print(f"  {domain:12s} {count:6d}")
    print("\n=== rank ===")
    for rank, count in Counter(c.rank for c in concepts).most_common():
        print(f"  {rank:16s} {count:6d}")
    print("\n=== sources per record ===")
    for n, count in sorted(Counter(len(c.sources | {"ncbitaxon"}) for c in concepts).items()):
        print(f"  {n} source(s)        {count:6d}")

    selected = concepts
    if args.only:
        wanted = set(args.only)
        selected = [c for c in concepts if c.identifier in wanted]
        missing = wanted - {c.identifier for c in selected}
        if missing:
            print(f"\nERROR: --only identifiers not in scope: {', '.join(sorted(missing))}", file=sys.stderr)
            return 2
    if args.limit:
        selected = sorted(selected, key=lambda c: c.identifier)[: args.limit]

    lockfile = load_lockfile()
    paths, assignments = assign_paths(concepts, lockfile)
    full_run = not args.only and not args.limit
    inherited = sum(1 for i in assignments if i in lockfile)
    stale = find_stale_files(set(paths.values())) if TAXA_DIR.exists() else []

    print("\n=== filename assignment ===")
    print(f"  pinned by {PATHS_LOCKFILE.relative_to(REPO_ROOT)}: {inherited}")
    print(f"  newly minted:                 {len(assignments) - inherited}")
    if stale:
        print(f"  stale files (record left scope, or moved domain): {len(stale)}")
        for path in stale[:5]:
            print(f"    {path.relative_to(REPO_ROOT)}")
        if not full_run:
            print("    (partial run — not pruning; re-run a full seed to reconcile)")
        elif not args.prune:
            print("    (pass --prune to delete them)")

    if not args.apply:
        print(f"\n--dry-run: would write {len(selected)} record(s) under {TAXA_DIR.relative_to(REPO_ROOT)}")
        for concept in sorted(selected, key=lambda c: c.identifier)[:5]:
            print(f"  {concept.identifier:24s} -> {paths[concept.identifier].relative_to(REPO_ROOT)}")
        if len(selected) > 5:
            print(f"  ... and {len(selected) - 5} more")
        print("\nRun with --apply to write. Seed one record first: --apply --only <IDENTIFIER>")
        return 0

    written = skipped = failed = 0
    for concept in sorted(selected, key=lambda c: c.identifier):
        path = paths[concept.identifier]
        if path.exists() and not args.force:
            skipped += 1
            continue
        doc = build_document(concept, inv)
        try:
            write_validated_taxon(doc, path)
        except ValidationFailedError as exc:
            failed += 1
            print(f"\nFAILED {concept.identifier} -> {path}", file=sys.stderr)
            print(exc.summary(), file=sys.stderr)
            if failed >= 5:
                print("\naborting after 5 validation failures", file=sys.stderr)
                return 1
            continue
        written += 1

    if full_run:
        write_lockfile(assignments)
        print(f"wrote {PATHS_LOCKFILE.relative_to(REPO_ROOT)} ({len(assignments)} assignments)")
    else:
        print(f"partial run — {PATHS_LOCKFILE.relative_to(REPO_ROOT)} left unchanged")

    pruned = 0
    if stale and full_run and args.prune:
        for path in stale:
            path.unlink()
            pruned += 1
        for directory in sorted(TAXA_DIR.rglob("*"), reverse=True):
            if directory.is_dir() and not any(directory.iterdir()):
                directory.rmdir()
        print(f"pruned {pruned} stale record file(s)")

    print(f"\nwrote {written}, skipped {skipped} (already present; --force to overwrite), failed {failed}")
    if stale and not pruned:
        print(f"WARNING: {len(stale)} stale file(s) remain on disk.", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
