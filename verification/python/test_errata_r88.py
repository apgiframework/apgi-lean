"""Round 88: the answers to F38, F39 and F37 and the F50 follow-up (Amendment 2 errata A2-E36 ... A2-E41).

The locked records stay as extracted (test_falsification_criteria.py and test_prediction_protocols.py still pin
F38 and F39 on the locked words). Here, with the errata applied:

- F50 follow-up: Table 10's Pred 6.C direction cell no longer reads as a conjunction of RT and AC1 (A2-E36).
- F38: every Table 17 row's severity equals the Table 15 tier of the code whose falsifier it states (A2-E37 to
  A2-E39); the ignition row's grade follows A2.3 (Pred 1.E becomes B; Pred 1.G carries A once registered).
- F39: a note after Table 19 lists exactly the Table 15 criteria Table 19 omits, and each is Table 15's own words.
- F37: Table 1 maps the registration's u(t) to SSOT S_inst(t) (EQ-DRIVE-1) and names SSOT's u(t) as urgency.
"""
from __future__ import annotations

import re

import pytest

import check_consistency as CC
import registry
from extract_sources import MD_ESCAPE, apply_errata, errata

H = registry.load("hypotheses.json")
REG = {g["table"]["id"]: g for g in H["registers"]}
ERR = {e["id"]: e for e in errata()}
NEW = {k: e for k, e in ERR.items() if 36 <= int(k.split("E")[1]) <= 41}  # round 92 adds A2-E42 on (test_errata_r92.py)
FIX = {tid: {r["id"]: r for r in apply_errata(tid, g["rows"])} for tid, g in REG.items()}
TIER = {c: p["severity_tier"] for p in H["predictions"] for c in p["codes"]}
PRED = re.compile(r"(?:Pred )?(\d)\.([A-G])(?:–(?:\d)\.([A-G]))?|(MS-H\d)")


def codes(cell: str) -> list[str]:
    out = []
    for m in PRED.finditer(cell):
        if m.group(4):
            out.append(m.group(4))
            continue
        out += [f"{m.group(1)}.{chr(k)}" for k in range(ord(m.group(2)), ord(m.group(3) or m.group(2)) + 1)]
    return out


def test_every_answer_is_bound_and_owned():
    assert CC.erratum_check() == []
    assert list(NEW) == [f"A2-E{i}" for i in range(36, 42)]
    assert {e["finding"] for e in NEW.values()} == {"F37", "F38", "F39", "F50"}
    for e in NEW.values():
        assert e["decision_owner"] == "Uxod" and e["decision_date"] == "2026-11-29" and "§A2.6" in e["amendment"]
        assert e["record_status"] == "Proposed" and e["approval_date"] is None and "round 88" in e["decided_by"]
        assert e["reason"]


def test_f50_direction_cell_names_ac1_as_the_decision_criterion():
    r = FIX["OSF-T10"]["T10-3"]
    assert "Both measures" not in r["direction"]
    assert r["direction"].startswith("AC1 shows critical slowing (decision criterion)")
    # the three Pred 6.C cells of Table 10 now agree: AC1 decides, RT is the behavioral tier
    for col in ("direction", "threshold"):
        assert "behavioral tier" in r[col] and "AC1" in r[col]
    assert "Pred 6.C is falsified by AC1" in r["falsified_if"]


def test_f38_every_table17_row_carries_the_tier_of_its_falsifier():
    """With A2-E37 and A2-E38, no row's severity disagrees with Table 15 except through the stated A2.3 dependency."""
    rows = FIX["OSF-T17"]
    assert rows["T17-intero-precision"]["tier_severity"] == "T2 / Severity B: operational" and TIER["1.F"] == "B"
    ign = rows["T17-ignition"]["tier_severity"]
    assert "until then Severity B" in ign and "Pred 1.G" in ign and "A2.3" in ign and "B: CE" in ign
    assert TIER["1.E"] == "A" and TIER["6.A"] == TIER["6.B"] == TIER["6.C"] == "B"  # locked Table 15; A2.3 changes 1.E
    # every other coded row: its letter equals the Table 15 tier of each cross-referenced code
    for rid, r in rows.items():
        if rid in ("T17-ignition", "T17-intero-precision") or "note" in r:
            continue
        m = re.search(r"Severity ([AB])", r["tier_severity"])
        for c in codes(r["osf_crossref"]):
            assert m and TIER[c] == m.group(1), (rid, c)
    note = rows["A2-E39"]["note"]
    assert note.startswith("Note. The severity of a row is the Table 15 tier of the code whose pre-registered falsifying")
    assert list(rows)[-1] == "A2-E39"


NUM = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)*(?!\w)")   # as test_prediction_protocols.py (F39)


def test_f39_note_lists_exactly_the_table15_criteria_table19_omits():
    note = FIX["OSF-T19"]["A2-E40"]["note"]
    t15 = {p["id"]: p["classification_standard"] for p in H["predictions"]}
    # each listed criterion is Table 15's own wording (or its number) for that code
    assert "≥ 2 failures" in t15["T15-0-A-0-C"] and "≥ 2-failure demotion rule" in note
    assert "Permutation p < 0.01, 10,000 permutations" == t15["T15-2-D"] and "p < 0.01 with 10,000 permutations" in note
    assert "Incremental R² > 0.02" in t15["T15-3-A"] and "incremental R² > 0.02 (Pred 3.A)" in note
    assert "contrast null p > 0.20" in t15["T15-3-C"] and "contrast null p > 0.20 (Pred 3.C)" in note
    assert "BF₁₀ ≥ 100" in t15["T15-4-A-4-C"] and "BF₁₀ ≥ 100 (Pred 4.A–4.C)" in note
    # the omission set, recomputed on the corrected Table 19: every number missing is one the note supplies
    by_code = {r["code"].removeprefix("Pred "): r for r in FIX["OSF-T19"].values() if "code" in r}
    missing = set()
    for p in H["predictions"]:
        cs = [c for c in p["codes"] if c in by_code]
        if not cs:
            continue
        have = set()
        for c in cs:
            have |= set(NUM.findall(" ".join(by_code[c][k] for k in ("claim", "confirming", "falsifying"))))
        missing |= {(p["id"], x) for x in set(NUM.findall(p["classification_standard"])) - have}
    assert missing == {("T15-0-A-0-C", "2"), ("T15-2-D", "0.01"), ("T15-2-D", "10,000"),
                       ("T15-3-A", "0.02"), ("T15-3-C", "0.20"), ("T15-4-A-4-C", "100")}  # 2.C closed by A2-E21
    for _, x in missing:
        assert x in note
    assert list(FIX["OSF-T19"])[-1] == "A2-E40"


def test_f37_table1_maps_u_to_the_ssot_drive():
    r = FIX["OSF-T1"]["T1-6"]["equations"]
    assert "written S_inst(t) in SSOT v1.2 (EQ-DRIVE-1)" in r and "urgency read-out" in r and "EQ-URG-1" in r
    eq = {e["id"] for e in registry.load("equations.json")["equations"]}
    assert {"EQ-DRIVE-1", "EQ-URG-1"} <= eq
    sym = {p["id"] for p in registry.load("parameters.json")["parameters"]}
    assert "u_max" in sym  # the urgency amplitude the SSOT registers


def _draft():
    f = registry.ROOT / REG["OSF-T19"]["table"]["draft"]["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    return MD_ESCAPE.sub(r"\1", f.read_text(encoding="utf-8")).replace("**", "")


@pytest.mark.parametrize("eid", [f"A2-E{i}" for i in range(36, 42)])
def test_v12_draft_carries_each_answer(eid):
    text, e = _draft(), NEW[eid]
    assert e["corrected"] in text
    if e["kind"] != "note":
        assert e["registered"] not in text.replace(e["corrected"], "") or eid in ("A2-E37", "A2-E38", "A2-E41")
