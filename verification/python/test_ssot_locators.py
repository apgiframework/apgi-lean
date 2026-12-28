"""F26: every SSOT section locator in the registry and in the hand-written sources resolves against the numbered
SSOT (D3), and anchored locators point at the section that holds the record (ssot_locators.py)."""
from __future__ import annotations

import copy
import json

import pytest

import registry
import ssot_locators as L


def test_ssot_index_is_current():
    p = L.live_ssot()
    if p is None:
        pytest.skip("SSOT draft not present (untracked); CI resolves against the committed index")
    built = L.normalise(L.build_index(p.read_text(encoding="utf-8")))
    assert json.loads(L.INDEX_PATH.read_text(encoding="utf-8")) == built, "run ssot_locators.py --write"


def test_committed_index_describes_the_pinned_draft():
    """Runs in CI too: the committed index was built from the draft that SRC-SSOT-V12D records
    as the source of the published PDF (draft_sha256)."""
    src = next(s for s in registry.load("source-manifest.json")["sources"] if s["id"] == "SRC-SSOT-V12D")
    index = json.loads(L.INDEX_PATH.read_text(encoding="utf-8"))
    assert index["ssot_sha256"] == src["draft_sha256"], "index and SRC-SSOT-V12D describe different drafts"


def test_index_sees_the_numbered_ssot():
    secs = L.load_index()["sections"]
    assert {"1", "10", "10.1", "24", "25.3", "32"} <= set(secs)
    assert secs["10"]["title"] == "Canonical computational pipeline"
    assert secs["10.1"]["title"] == "Prohibited implementation shortcuts"
    assert [f"TC-{i:02d}" for i in range(1, 27)] == secs["24"]["tc"]
    assert "EQ-ALLO-1" in secs["8.2"]["eq"] and ["EQ-ERR-1", "EQ-ALLO-1"] in secs["11"]["ranges"]


def test_every_registry_ssot_locator_resolves():
    data = L.load_registry()
    assert len(L.locators(data)) >= 230
    assert L.problems(data, L.load_index()) == []


def test_every_source_ssot_locator_resolves():
    assert L.source_problems(registry.ROOT, L.load_index()) == []


def test_planted_stale_locators_are_caught():
    """The pre-D3 numberings (offset −1 and −2) and an invented section are each detected."""
    data = copy.deepcopy(L.load_registry())
    eqs = {q["id"]: q for q in data["equations.json"]["equations"]}
    eqs["EQ-ERR-1"]["locator"] = "SSOT §5.1"            # offset −2: §5.1 is now Notation rules
    eqs["EQ-RESET-1"]["locator"] = "SSOT §8.5"           # offset −1: §8.5 is the unified threshold
    eqs["EQ-LEAK-1"]["status_basis"] = "SSOT §40 minimal core"
    reqs = {r["id"]: r for r in data["requirements.json"]["requirements"]}
    reqs["REQ-TC-05"]["ssot"] = "§23 TC-05"             # §23 is the disorders-of-consciousness extension
    reqs["REQ-CUSP"]["ssot"] = "§8 EQ-CUSP-1/2"           # §8 is the threshold dynamics
    cl = next(c for c in data["epistemic-claims.json"]["claims"] if c["id"] == "CL-1")
    cl["status_basis"] = "listed in the SSOT §24.3 claim register"
    found = "\n".join(L.problems(data, L.load_index()))
    for needle in ("EQ-ERR-1 locator", "EQ-RESET-1 locator", "§40 does not exist",
                   "REQ-TC-05 ssot: no cited section defines TC-05", "REQ-CUSP ssot: no cited section holds EQ-CUSP-1",
                   "CL-1 status_basis"):
        assert needle in found, needle


def test_planted_stale_source_locator_is_caught(tmp_path):
    (tmp_path / "Apgi").mkdir()
    (tmp_path / "Apgi" / "X.lean").write_text("-- (SSOT §23 TC-13) and (SSOT §8 step 4) and SSOT §41\n", encoding="utf-8")
    found = "\n".join(L.source_problems(tmp_path, L.load_index()))
    assert "does not define TC-13" in found and "pipeline steps are SSOT §10, not §8" in found
    assert "SSOT §41 does not exist" in found
