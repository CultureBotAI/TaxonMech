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
