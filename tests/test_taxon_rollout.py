"""Check the rollout boundaries without starting a bulk job."""

import subprocess

import pytest

from scripts.adhoc import rebuild_taxon_identity as rollout


def test_preview_never_selects_an_extra_record(tmp_path, monkeypatch):
    assert len(set(rollout.CANARY)) == len(rollout.CANARY) == 56
    monkeypatch.setattr(rollout, "wait_for_load", lambda: None)
    monkeypatch.setattr(rollout.seed, "load_lockfile", lambda: dict.fromkeys(rollout.CANARY))
    scope = tmp_path / "scope.tsv"
    scope.write_text("identifier\treason\nNCBITaxon:1\toutside\n" +
                     "".join(f"{tid}\tcanary\n" for tid in rollout.CANARY))
    monkeypatch.setattr(rollout.seed, "SCOPE_PATH", scope)
    monkeypatch.setattr(rollout.seed, "load_inventory", lambda: None)
    visited = []

    def concept(inv, ids):
        visited.extend(ids)
        return [type("Concept", (), {})()]

    monkeypatch.setattr(rollout.seed, "build_concepts", concept)
    monkeypatch.setattr(rollout.seed, "assign_paths", lambda *args: (
        {tid: rollout.ROOT / "data/taxa" / tid for tid in rollout.CANARY}, {}))
    monkeypatch.setattr(rollout.seed, "build_document", lambda *args: {})
    monkeypatch.setattr(rollout, "git", lambda *args: b"old")
    writes = []

    def writer(doc, dest):
        assert dest.is_relative_to(tmp_path)
        dest.parent.mkdir(exist_ok=True, parents=True)
        dest.touch()
        writes.append(dest)

    monkeypatch.setattr(rollout.seed, "write_validated_taxon", writer)
    rollout.rebuild(tmp_path)
    assert visited == sorted(rollout.CANARY)
    assert len(writes) == 56


@pytest.mark.parametrize("blocked", ["sparse", "dirty", "ignored", "gate", "moved"])
def test_preflight_stops_before_bulk_writes(monkeypatch, blocked):
    commands = []
    monkeypatch.setenv("RECORD_REVIEW_BASE", "a" * 40)

    def git(*args):
        if args[0] == "config":
            return b"true" if blocked == "sparse" else b"false"
        if args[0] == "status" and blocked == "dirty":
            return b" M tracked"
        if args[0] == "ls-files" and blocked == "ignored":
            return b"pages/private"
        if args[0] == "rev-parse":
            return b"b" * 40 if commands and blocked == "moved" else b"a" * 40
        return b""

    def run(*args):
        commands.append(args)
        if blocked == "gate":
            raise subprocess.CalledProcessError(1, args)

    monkeypatch.setattr(rollout, "git", git)
    monkeypatch.setattr(rollout, "run", run)
    monkeypatch.setattr(rollout, "rebuild", lambda *args: pytest.fail("unexpected bulk write"))
    with pytest.raises(subprocess.CalledProcessError if blocked == "gate" else SystemExit):
        rollout.full()
    if blocked == "gate":
        assert commands == [("scripts/check_provenance.py",)]
    elif blocked == "moved":
        assert commands[-1][-1] == "--canary"
    else:
        assert not commands


@pytest.fixture
def tiny_rollout(tmp_path, monkeypatch):
    """Two changes and one byte-identical record, in a disposable Git fixture."""
    seed = rollout.seed
    monkeypatch.setattr(rollout, "ROOT", tmp_path)
    monkeypatch.setattr(rollout, "wait_for_load", lambda: None)
    monkeypatch.setattr(seed, "TAXA_DIR", tmp_path / "data/taxa")
    ids = {f"NCBITaxon:{n}": f"example_{n}" for n in range(1, 4)}
    monkeypatch.setattr(seed, "load_lockfile", lambda: ids)
    monkeypatch.setattr(seed, "load_scope", lambda: {tid: {"reason": "example"} for tid in ids})
    monkeypatch.setattr(seed, "load_inventory", lambda: None)
    monkeypatch.setattr(seed, "build_concepts", lambda inv, selected: [
        seed.Concept(tid, "Example", "SPECIES", "BACTERIA", {}) for tid in selected])
    docs = {tid: {
        "identifier": tid, "label": slug, "rank": "SPECIES", "taxon_domain": "BACTERIA",
        "grounding_status": "EXACT", "mapping_status": "SEEDED",
        "source_attestations": [{"source": "NCBITAXON", "source_id": tid, "source_label": slug}],
    } for tid, slug in ids.items()}
    monkeypatch.setattr(seed, "build_document", lambda concept, inv: docs[concept.identifier])
    monkeypatch.setattr(rollout, "run", lambda *args: None)
    paths = [seed.TAXA_DIR / "bacteria" / f"{slug}.yaml" for slug in ids.values()]
    paths[0].parent.mkdir(parents=True)
    for tid, path in zip(ids, paths, strict=True):
        seed.write_validated_taxon(docs[tid], path)
    docs["NCBITaxon:1"]["label"] = "First change"
    docs["NCBITaxon:3"]["label"] = "Last change"
    for name in ("data/taxa/PATHS.tsv", "data/catalog/MANIFEST.json", "pages/a", "pages/b"):
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("original\n")
    (tmp_path / "README.md").write_text(
        "intro\n<!-- BEGIN GENERATED CORPUS STATS -->\nold\n<!-- END GENERATED CORPUS STATS -->\nend\n")
    (tmp_path / ".gitignore").write_text(".temp/\n")
    rollout.git("init", "-q")
    rollout.git("add", ".")
    rollout.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                "commit", "-qm", "Synthetic inputs")
    monkeypatch.setenv("RECORD_REVIEW_BASE", rollout.git("rev-parse", "HEAD").decode().strip())
    return paths, docs


@pytest.mark.parametrize("fault", ["missing", "invalid"])
def test_late_failure_never_reaches_record_writer(tiny_rollout, monkeypatch, fault):
    paths, docs = tiny_rollout
    writes = []
    writer = rollout.seed.write_validated_taxon

    def observe(doc, path):
        writes.append(path)
        writer(doc, path)

    monkeypatch.setattr(rollout.seed, "write_validated_taxon", observe)
    if fault == "missing":
        rollout.seed.load_lockfile()["NCBITaxon:3"] = "missing_example_3"
    else:
        del docs["NCBITaxon:3"]["label"]
    first = paths[0].read_bytes()
    with pytest.raises((SystemExit, rollout.seed.ValidationFailedError),
                       match="example_3.yaml"):
        rollout.full()
    assert writes == []
    assert paths[0].read_bytes() == first


@pytest.mark.parametrize("drift", ["head", "dirty"])
def test_checkout_rechecked_after_validation(tiny_rollout, monkeypatch, drift):
    paths, _ = tiny_rollout
    initial = paths[0].read_bytes()
    build = rollout.seed.build_document
    git = rollout.git
    moved = False

    def proposal(concept, inv):
        nonlocal moved
        if concept.identifier == "NCBITaxon:3":
            if drift == "head":
                moved = True
            else:
                paths[1].write_text("concurrent edit\n")
        return build(concept, inv)

    def current(*args, **kwargs):
        return b"0" * 40 if moved and args[0] == "rev-parse" else git(*args, **kwargs)

    monkeypatch.setattr(rollout.seed, "build_document", proposal)
    monkeypatch.setattr(rollout, "git", current)
    with pytest.raises(SystemExit, match="checkout changed"):
        rollout.full()
    assert paths[0].read_bytes() == initial


def test_undo_restores_only_generated_output(tiny_rollout, tmp_path, monkeypatch):
    paths, _ = tiny_rollout
    original = [p.read_bytes() for p in paths]
    readme = tmp_path / "README.md"
    pages = tmp_path / "pages"
    commands = []

    def run(script, *args):
        commands.append((script, *args))
        if script == "scripts/render_pages.py":
            (pages / "a").write_text("generated")
            (pages / "b").unlink()
            (pages / "new").write_text("new")
        if script == "scripts/check_docs.py":
            readme.write_text(readme.read_text().replace("old", "regenerated"))

    monkeypatch.setattr(rollout, "run", run)
    rollout.full()
    assert ("scripts/build_source_catalog.py", "--check") in commands
    assert [p.read_bytes() != old for p, old in zip(paths, original, strict=True)] == [True, False, True]
    journal, = (tmp_path / ".temp").glob("taxon-undo-*")
    assert (journal / "records").read_text().splitlines() == [
        "data/taxa/bacteria/example_1.yaml", "data/taxa/bacteria/example_3.yaml"]
    protected = [paths[1], tmp_path / "data/taxa/PATHS.tsv", tmp_path / "data/catalog/MANIFEST.json",
                 pages / "added-later"]
    for path in protected:
        path.write_text("mine\n")
    readme.write_text(readme.read_text().replace("intro", "my intro").replace("end\n", "my end\n"))
    rollout.undo(journal)
    assert all(p.read_text() == "mine\n" for p in protected)
    assert paths[0].read_bytes() == original[0] and paths[2].read_bytes() == original[2]
    assert (pages / "a").read_text() == (pages / "b").read_text() == "original\n"
    assert not (pages / "new").exists()
    assert readme.read_text() == (
        "my intro\n<!-- BEGIN GENERATED CORPUS STATS -->\nold\n<!-- END GENERATED CORPUS STATS -->\nmy end\n")


def test_undo_includes_a_partially_written_record(tiny_rollout, tmp_path, monkeypatch):
    paths, _ = tiny_rollout
    original = [p.read_bytes() for p in paths]
    writer = rollout.seed.write_validated_taxon

    def interrupted(doc, path):
        if path == paths[2]:
            path.write_text("partial")
            raise OSError("write interrupted")
        writer(doc, path)

    monkeypatch.setattr(rollout.seed, "write_validated_taxon", interrupted)
    with pytest.raises(OSError, match="write interrupted"):
        rollout.full()
    journal, = (tmp_path / ".temp").glob("taxon-undo-*")
    rollout.undo(journal)
    assert [p.read_bytes() for p in paths] == original
