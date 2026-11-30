"""Round 92: B-16 tasks 23 and 25 (release_repin.py)."""
import json

import pytest

import registry
import release_repin as R


def test_report_is_current():
    rep = R.build()
    if not all(rep["drafts_present"].values()):
        pytest.skip("v1.2 drafts not present (untracked; local check)")
    assert json.loads(R.REPORT.read_text(encoding="utf-8")) == json.loads(json.dumps(rep, ensure_ascii=False))
    assert R.DOC.read_text(encoding="utf-8") == R.render(rep)


def test_task23_every_deposit_identical_pin_names_its_deposit_file():
    rep = R.build()
    assert rep["task23_open"] == []
    assert {x["source"] for x in rep["task23"]} == {"SRC-NOTATION", "SRC-MATHSPEC", "SRC-DYN", "SRC-OSF",
                                                    "SRC-PRED-REG", "SRC-PAPER1"}
    for x in rep["task23"]:
        assert "Version 1.0" not in x["file"]


def test_task23_hashes_are_unchanged():
    """Renaming is cosmetic: every renamed pin still equals its v1.1 deposit file byte for byte."""
    sums = R.parse_sums(R.SUMS.read_text(encoding="utf-8"))
    for s in registry.load("source-manifest.json")["sources"]:
        if s.get("corpus_file"):
            assert sums[s["file"]] == s["sha256"], s["id"]


def test_task25_every_pin_has_a_v12_target_or_a_reason():
    for p in R.build()["task25_pins"]:
        assert p["v12_deposit_file"] or p["basis"], p["source"]
    targets = {p["source"]: p["v12_deposit_file"] for p in R.build()["task25_pins"]}
    assert targets["SRC-SSOT-V12D"] == "APGI-Single-Source-of-Truth.pdf"
    assert targets["SRC-MATHSPEC-V12D"] == "APGI-Mathematical-Specifications.pdf"
    assert targets["SRC-ADVANCES"] is None          # the 23-page v1.0 file, not a deposit file (F31)


def test_task25_rows_cover_every_ssot_only_row():
    rows = {r["id"] for r in R.build()["task25_rows"]}
    want = {p["id"] for p in registry.load("parameters.json")["parameters"]
            if {e.get("source") for e in p.get("evidence", [])} == {"SRC-SSOT-V12D"}}
    assert rows == want and len(rows) == 44


def test_symbol_forms():
    assert R.symbols_of("η_pred,e, η_pred,i") == ["η_pred,e", "η_pred,i"]
    assert R.symbols_of("w_ℓ, w_res") == ["w_ℓ", "w_res"]
    assert R.symbols_of("C_down·τ_Π") == ["C_down·τ_Π"]
