#!/usr/bin/env python3
"""Rebuild the identity rollout from committed inventories. Never fetch or publish.

Run with --canary first. --full requires a clean, complete checkout and the
trusted pre-rollout commit in RECORD_REVIEW_BASE. Inspect the resulting diff
before committing. The script prints its undo command before the first record write.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
import subprocess
import sys
import tempfile
import time
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from taxonmech import seed  # noqa: E402
from taxonmech.validation.write_validated import emit_taxon_yaml, validate_taxon  # noqa: E402

CANARY = tuple(f"NCBITaxon:{n}" for n in (
    197, 206, 303, 545, 562, 573, 632, 633, 644, 1280, 1423, 1773, 2173, 2234, 2376, 28101, 28901, 48296,
    58290, 59201, 81464, 84156, 100055, 100056, 100057, 108150, 224325, 317018, 375574, 387631, 388051,
    406552, 502800, 572546, 583357, 693661, 694059, 714537, 1093141, 1172566, 1316941, 1344584, 1765967,
    1820007, 1867749, 1872626, 1906665, 1924988, 2250530, 2598861, 2608262, 2720023, 2821359, 2997294,
    3107146, 3121792,
))


def wait_for_load():
    while os.getloadavg()[0] >= 20:
        time.sleep(5)


def git(*args, **kwargs):
    return subprocess.check_output(["git", *args], cwd=ROOT, **kwargs)


def run(*args):
    wait_for_load()
    print("+", *args, flush=True)
    subprocess.run([sys.executable, *args], cwd=ROOT, check=True)


def borrowed_inventory(source, scratch):
    """For a sparse canary only, link missing inputs after checking each against HEAD."""
    inputs = ("data/raw", "data/atb", "data/straininfo", "curation/causal_graphs",
              "curation/uniprot_proteins.tsv", "conf/straininfo.yaml", *seed.straininfo.INPUT_PATHS)
    tree = git("ls-tree", "-r", "--format=%(objectname)%x09%(path)", "HEAD", "--", *inputs)
    for line in tree.decode().splitlines():
        oid, name = line.split("\t", 1)
        if name.endswith(".md"):
            continue
        path = ROOT / name
        if not path.is_file():
            path = source / name
        if not path.is_file() or git("hash-object", str(path)).decode().strip() != oid:
            raise SystemExit(f"missing or changed canary input: {name}")
        link = scratch / name
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(path)

    seed.RAW_DIR = scratch / "data/raw"
    seed.ATB_DIR = scratch / "data/atb"
    seed.STRAININFO_DIR = scratch / "data/straininfo"
    seed.CAUSAL_GRAPHS_DIR = scratch / "curation/causal_graphs"
    seed.UNIPROT_PROTEINS_PATH = scratch / "curation/uniprot_proteins.tsv"
    seed.straininfo.record_links = partial(seed.straininfo.record_links, root=scratch)
    if seed._seed_timestamp() != seed.SEED_TIMESTAMP:
        raise SystemExit("source dates differ from the checkout")
    return seed.load_inventory()


def rebuild(preview, borrow=None, *, start=None):
    """Use the seeder's locked paths and validated writer without changing scope."""
    wait_for_load()
    lock = seed.load_lockfile()
    if preview:
        with seed.SCOPE_PATH.open(newline="", encoding="utf-8") as f:
            scope = {r["identifier"]: r for r in csv.DictReader(f, delimiter="\t")
                     if r["identifier"] in CANARY}
        if len(scope) != 56 or not scope.keys() <= lock.keys():
            raise SystemExit("canary identifiers are missing from scope or PATHS.tsv")
    else:
        scope = seed.load_scope()
        if not lock or scope.keys() != lock.keys():
            raise SystemExit("unexpected scope or filename change")
    if borrow:
        with tempfile.TemporaryDirectory(dir=preview) as links:
            inv = borrowed_inventory(borrow, Path(links))
    else:
        inv = seed.load_inventory()

    def proposal(tid):
        wait_for_load()
        concept, = seed.build_concepts(inv, [tid])
        concept.scope_reason = scope[tid]["reason"]
        paths, _ = seed.assign_paths([concept], lock)
        path = paths[tid]
        if not preview and (path.resolve() != path or not path.is_file()):
            raise SystemExit(f"missing or unsafe record: {path.relative_to(ROOT)}")
        return path, seed.build_document(concept, inv)

    changed = []
    for tid in sorted(scope):
        path, doc = proposal(tid)
        if preview:
            relative = path.relative_to(ROOT)
            old = git("show", f"HEAD:{relative}")
            dest = preview / relative
            seed.write_validated_taxon(doc, dest)
            different = old != dest.read_bytes()
            print(tid, "changed" if different else "identical", relative, flush=True)
        else:
            different = path.read_bytes() != emit_taxon_yaml(doc).encode()
            if different and (errors := validate_taxon(doc)):
                raise seed.ValidationFailedError(path, errors)
        if different:
            changed.append(tid)
    print(f"Compared {len(scope)} records, {len(changed)} changed", flush=True)
    if preview:
        return

    # Keep IDs only. Rebuild from the same loaded inputs after the read-only pass.
    check_clean(start)
    parent = ROOT / ".temp"
    parent.mkdir(exist_ok=True)
    journal = Path(tempfile.mkdtemp(prefix="taxon-undo-", dir=parent))
    (journal / "start").write_text(start)
    print(f"Undo before committing: uv run python scripts/adhoc/rebuild_taxon_identity.py "
          f"--undo {journal.relative_to(ROOT)}", flush=True)
    with (journal / "records").open("x", buffering=1) as written:
        for tid in changed:
            path, doc = proposal(tid)
            relative = path.relative_to(ROOT)
            try:
                seed.write_validated_taxon(doc, path)
            except (OSError, KeyboardInterrupt):
                # A failed write can leave a truncated file.
                if git("diff", "--name-only", "HEAD", "--", str(relative)):
                    print(relative, file=written)
                raise
            print(relative, file=written)
    return journal


def check_clean(start):
    if (start != git("rev-parse", "HEAD").decode().strip()
            or git("status", "--porcelain", "--untracked-files=all")):
        raise SystemExit("checkout changed during preflight")


def undo(journal):
    """Restore just the recorded output. A clean index must still represent the starting commit."""
    start = (journal / "start").read_text()
    if start != git("rev-parse", "HEAD").decode().strip():
        raise SystemExit("HEAD moved since the rebuild")
    git("diff", "--cached", "--quiet", "HEAD")
    records = (journal / "records").read_text().splitlines()
    if not all(re.fullmatch(r"data/taxa/[a-z]+/[a-z0-9_]+\.yaml", p) for p in records):
        raise SystemExit("invalid record path in undo list")

    def page_paths(name):
        listing = journal / name
        names = listing.read_bytes().split(b"\0") if listing.exists() else []
        paths = [os.fsdecode(p) for p in names if p]
        if any(not p.startswith("pages/") or (ROOT / p).resolve() != ROOT / p for p in paths):
            raise SystemExit("unsafe page path in undo list")
        return paths

    tracked = records + page_paths("pages")
    added = page_paths("new-pages")
    if (journal / "stats").exists():
        readme = ROOT / "README.md"
        if readme.is_symlink():
            raise SystemExit("cannot restore a symlinked README")
        original = git("show", "HEAD:README.md")
        current = readme.read_bytes()
        begin = b"<!-- BEGIN GENERATED CORPUS STATS -->"
        end = b"<!-- END GENERATED CORPUS STATS -->"
        for data in (current, original):
            if data.count(begin) != 1 or data.count(end) != 1 or data.index(begin) > data.index(end):
                raise SystemExit("cannot identify the generated README block")
        block = original[original.index(begin):original.index(end) + len(end)]
        readme.write_bytes(current[:current.index(begin)] + block + current[current.index(end) + len(end):])
    if tracked:
        # Literal names from stdin avoid a huge pathspec and never stage other edits.
        git("checkout-index", "--force", "-z", "--stdin",
            input=b"".join(os.fsencode(p) + b"\0" for p in tracked))
    for path in added:
        (ROOT / path).unlink(missing_ok=True)


def full():
    if git("config", "--bool", "--default", "false", "core.sparseCheckout").strip() == b"true":
        raise SystemExit("full mode requires a complete checkout")
    if git("status", "--porcelain", "--untracked-files=all"):
        raise SystemExit("full mode requires a clean checkout")
    # render_pages replaces pages/ wholesale. Protect even ignored local files.
    if (ROOT / "pages").is_symlink() or git("ls-files", "--others", "--ignored",
                                             "--exclude-standard", "--", "pages"):
        raise SystemExit("unsafe or ignored files under pages/")
    start = git("rev-parse", "HEAD").decode().strip()
    base = os.environ.get("RECORD_REVIEW_BASE")
    if not base or len(base) != 40 or any(c not in "0123456789abcdef" for c in base):
        raise SystemExit("supply the trusted review base in RECORD_REVIEW_BASE")
    git("merge-base", "--is-ancestor", base, start)
    run("scripts/check_provenance.py")
    run("scripts/corpus_review_inventory.py", "--check")
    run("-m", "pytest", "-q", "tests/test_record_review_contract.py")
    run("scripts/build_source_catalog.py", "--check")
    git("diff", "--exit-code", "HEAD", "--", "data/catalog/MANIFEST.json")
    run("scripts/seed_from_sources.py")  # dry run
    run("scripts/adhoc/rebuild_taxon_identity.py", "--canary")
    check_clean(start)
    journal = rebuild(None, start=start)
    try:
        run("scripts/render_pages.py")
    finally:
        (journal / "pages").write_bytes(git("ls-files", "--modified", "-z", "--", "pages"))
        (journal / "new-pages").write_bytes(git("ls-files", "--others", "-z", "--", "pages"))
    (journal / "stats").touch()
    run("scripts/check_docs.py", "--write")
    run("scripts/run_qc.py")
    if start != git("rev-parse", "HEAD").decode().strip():
        raise SystemExit("HEAD moved during the rebuild")
    print("Checks passed. Inspect the working tree before committing.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--canary", action="store_true", help="validate only the 56 selected records")
    mode.add_argument("--full", action="store_true", help="rebuild tracked records, pages and statistics")
    mode.add_argument("--undo", type=Path, help="restore the outputs listed in a rollout journal")
    parser.add_argument("--borrow-inputs", type=Path, help="existing source of missing canary inputs only")
    args = parser.parse_args()
    os.environ["PYTHON_CPU_COUNT"] = "1"
    os.environ["RAYON_NUM_THREADS"] = "1"
    os.environ["PYTEST_ADDOPTS"] = "-x"
    wait_for_load()
    if args.borrow_inputs and not args.canary:
        parser.error("--borrow-inputs is restricted to --canary")
    if args.undo:
        undo(args.undo)
    elif args.full:
        full()
    else:
        parent = ROOT / ".temp"
        parent.mkdir(exist_ok=True)
        preview = Path(tempfile.mkdtemp(prefix="taxon-canary-", dir=parent))
        print(f"Canary output {preview.relative_to(ROOT)}", flush=True)
        rebuild(preview, args.borrow_inputs.resolve() if args.borrow_inputs else None)


if __name__ == "__main__":
    main()
