"""Round 92: the answers to F57-F60 (Amendment 2 errata A2-E42 ... A2-E51, decided at the author's instruction).

The round-91 cross-check (osf_crosscheck.py) found four disagreements inside the locked OSF record. The locked
records stay as extracted; here, with the errata applied:

- F57 (Pred 4.A): Table 12 H6 states the A2.4 falsifier, so the one Δηₚ² left for Pred 4.A is Table 17's
  covariate reduction (≥ 0.02); no "Δηₚ² < 0.02" remains in any corrected statement of the code.
- F58 (Pred 5.C): every statement of Protocol 5's interaction floor (5.C and 5.D, Tables 9 and 19, §7) is strict.
- F59 (Pred 7.G): Table 12 H14 states the Pred 7.G criterion of Tables 11, 15 and 19 under its own code, and keeps
  Pred 7.A's.
- F60 (Pred 6.A, 6.B): Tables 10 and 19 state Pred 6.A as §8 does (ΔBIC > 10, bootstrap LRT, dip test) and place the
  occipital specificity test under Pred 6.B; no corrected cell lets a nonsignificant occipital dip test confirm.
"""
from __future__ import annotations

import re

import pytest

import check_consistency as CC
import registry
from extract_sources import MD_ESCAPE, apply_errata, draft_table_rows, errata

H = registry.load("hypotheses.json")
REG = {g["table"]["id"]: g for g in H["registers"]}
ERR = {e["id"]: e for e in errata()}
NEW = {k: e for k, e in ERR.items() if 42 <= int(k.split("E")[1]) <= 51}
FIX = {tid: {r["id"]: r for r in apply_errata(tid, g["rows"])} for tid, g in REG.items()}
LOCKED = {tid: {r["id"]: r for r in g["rows"]} for tid, g in REG.items()}
B = {r["id"]: r["text"] for tid in ("OSF-B5b", "OSF-B6a", "OSF-B6c") for r in REG[tid]["rows"]}
T15 = {c: p for p in H["predictions"] for c in p["codes"]}


def test_every_answer_is_bound_and_owned():
    assert CC.erratum_check() == []
    assert list(NEW) == [f"A2-E{i}" for i in range(42, 52)]
    assert {e["finding"] for e in NEW.values()} == {"F57", "F58", "F59", "F60"}
    for e in NEW.values():
        assert e["decision_owner"] == "Uxod" and e["decision_date"] == "2026-11-30" and "§A2.6" in e["amendment"]
        assert e["record_status"] == "Proposed" and e["approval_date"] is None and "round 92" in e["decided_by"]
        assert e["kind"] == "erratum" and e["reason"]
        # each registered phrase occurs once in its locked cell, so the erratum names one place
        assert LOCKED[e["register"]][e["row"]][e["column"]].count(e["registered"]) == 1


def test_f57_pred_4a_has_one_delta_eta():
    h6 = FIX["OSF-T12"]["T12-H6"]["falsifier"]
    assert "Δηₚ² < 0.02" not in h6 and "A2.4" in h6
    assert "reduction Δηₚ² ≥ 0.02 after covariate adjustment" in h6
    assert "reduction Δηₚ² ≥ 0.02 after covariate adjustment" in FIX["OSF-T17"]["T17-allostatic"]["falsifying"]
    # Scenario E, as Tables 8 and 19 state it
    assert "p ≥ 0.05 and BF₀₁ ≥ 6" in h6
    assert "p ≥ 0.05 AND BF₀₁ ≥ 6" in FIX["OSF-T19"]["T19-4.A"]["falsifying"]
    for tid, rid, col in (("OSF-T8", "T8-1", "falsifying"), ("OSF-T19", "T19-4.A", "falsifying"),
                          ("OSF-T17", "T17-allostatic", "falsifying"), ("OSF-T12", "T12-H6", "falsifier")):
        assert "Δηₚ² <" not in FIX[tid][rid][col]


def test_f58_protocol5_interaction_floor_is_strict_everywhere():
    stated = [FIX["OSF-T9"]["T9-3"]["threshold"], FIX["OSF-T9"]["T9-4"]["threshold"],
              FIX["OSF-T19"]["T19-5.C"]["confirming"], FIX["OSF-T19"]["T19-5.D"]["confirming"], B["B5b-23"]]
    for s in stated:
        assert "η² > 0.10" in s and "η² ≥ 0.10" not in s
    assert FIX["OSF-T9"]["T9-3"]["falsified_if"] == "η² < 0.04"          # falsifier unchanged


def test_f59_h14_states_each_codes_criterion():
    b, f = FIX["OSF-T12"]["T12-H14"]["benchmark"], FIX["OSF-T12"]["T12-H14"]["falsifier"]
    a7, g7 = b.split("Pred 7.G (confirmatory primary):")
    assert a7.startswith("Pred 7.A:") and "ΔR² ≥ 0.05" in a7 and "BCa CI lower bound > 0" in a7
    assert "LRT p < 0.048" in g7 and "smallest effect of interest ΔR² = 0.05" in g7
    # the Pred 7.G rule is the one Tables 11, 15 and 19 state
    for s in (FIX["OSF-T11"]["T11-7"]["threshold"], FIX["OSF-T19"]["T19-7.G"]["confirming"],
              T15["7.G"]["classification_standard"]):
        assert "LRT p < 0.048" in s and "0.05" in s
    assert f.startswith("Pred 7.A: cross-validated joint-model R²")
    fg = f.split("Pred 7.G:")[1]
    assert "90% CI for ΔR² lies wholly below 0.05 and BF₀₁ ≥ 6" in fg
    assert "90% CI for ΔR² lies wholly below 0.05 and BF₀₁ ≥ 6" in FIX["OSF-T19"]["T19-7.G"]["falsifying"]


def test_f60_pred_6a_and_6b_criteria_agree_with_section8():
    a10, a19 = FIX["OSF-T10"]["T10-1"], FIX["OSF-T19"]["T19-6.A"]
    for s in (a10["threshold"], a19["confirming"], B["B6c-3"]):
        assert "ΔBIC > 10" in s and "likelihood-ratio test p < 0.05" in s and "p < 0.05" in s
    assert "occipital" not in a19["confirming"] and "p > 0.20 occipital" not in a10["threshold"]
    assert "Pred 6.B" in a10["threshold"] and "Pred 6.B's" in a10["falsified_if"]
    assert "ΔBIC < 2" in a10["falsified_if"] and "ΔBIC < 2" in a19["falsifying"] and "ΔBIC < 2" in B["B6c-40"]
    b10, b19 = FIX["OSF-T10"]["T10-2"], FIX["OSF-T19"]["T19-6.B"]
    spec = ("positive model evidence for the registered occipital one-component alternative and a direct "
            "frontoparietal-versus-occipital contrast under the fixed model-comparison procedure")
    assert spec in b10["threshold"] and spec in b19["confirming"] and spec in B["B6c-8"]   # §8's own words
    assert "specificity contrast" in b10["falsified_if"] and "occipital control" in b19["falsifying"]
    # no corrected confirming cell lets a nonsignificant occipital dip test confirm (B6c-9)
    assert "alone is indeterminate" in b19["confirming"]
    for s in (a10["threshold"], b10["threshold"], a19["confirming"]):
        assert not re.search(r"p > 0\.20 (in )?occipital", s)


def _draft():
    f = registry.ROOT / REG["OSF-T12"]["table"]["draft"]["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    return f


@pytest.mark.parametrize("tid", ["OSF-T9", "OSF-T10", "OSF-T12", "OSF-T19"])
def test_v12_draft_tables_carry_the_corrected_cells(tid):
    f = _draft()
    rows = draft_table_rows(f, REG[tid]["table"]["draft"]["table_heading"])
    text = {c for r in rows for c in r}
    for e in NEW.values():
        if e["register"] == tid:
            cell = FIX[tid][e["row"]][e["column"]]
            assert cell in text, (e["id"], cell)
