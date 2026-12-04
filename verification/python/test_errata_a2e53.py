"""Round 102: Amendment 2 note A2-E53 (F64), adopted by the author on 2026-12-03.

The registered somatic-marker form Πⁱ_eff = Πⁱ_baseline·exp(β_SM·M̂) (OSF §1.5, record G0a-87, p. 5) and SSOT v1.2
EQ-PREC-SM-1, clamp(g_NE·Πⁱ_baseline·exp(β_SM·M̂)), agree when g_NE = 1 inside the clamp band; otherwise the
registered baseline stands for the product g_NE·Πⁱ_baseline. The Lean statements are in Apgi/Coverage.lean
(section A2-E53); the functions below are their float64 twins.
"""
import math
import random
import re

import registry
from extract_sources import apply_errata, errata

ERR = {e["id"]: e for e in errata()}
LEAN = (registry.ROOT / "Apgi" / "Coverage.lean").read_text(encoding="utf-8")
EQ = {e["id"]: e for e in registry.load("equations.json")["equations"]}
REG = {g["table"]["id"]: g for g in registry.load("hypotheses.json")["registers"]}
LOCKED = "Πⁱ_eff = Πⁱ_baseline·exp(β_SM·M̂(c,a)) is the somatic-marker-modulated interoceptive precision"


def test_a2e53_is_a_note_bound_to_the_locked_form():
    e = ERR["A2-E53"]
    assert (e["kind"], e["register"], e["after_row"], e["finding"]) == ("note", "OSF-G0a", "G0a-87", "F64")
    row = next(r for r in REG["OSF-G0a"]["rows"] if r["id"] == "G0a-87")
    assert any(LOCKED in "".join(ev.get("cells", [])) for ev in row["evidence"])
    ids = [r["id"] for r in apply_errata("OSF-G0a", REG["OSF-G0a"]["rows"])]
    assert ids[ids.index("G0a-87") + 1] == "A2-E53"
    note = e["corrected"]
    assert note.startswith("Note (no equation changes).") and "g_NE = 1" in note and "A2.2" in note
    assert e["decision_date"] == "2026-12-03" and "adopted by the author" in e["decided_by"]


def test_a2e53_names_proved_audited_theorems_linked_to_eq_prec_sm_1():
    names = re.findall(r"Apgi\.(\w+)", ERR["A2-E53"]["reason"])
    assert len(names) == 6
    for n in names:
        assert re.search(rf"^theorem {n}\b", LEAN, re.M) or n == "gain_product_not_injective", n
    for n in names[:5]:
        assert f"#guard_msgs in\n#print axioms Apgi.{n}" in LEAN, n
        assert f"Apgi.{n}" in EQ["EQ-PREC-SM-1"]["lean"], n


def osf(pb, b, m):
    return pb * math.exp(b * m)


def v12(g, pb, b, m, lo=0.1, hi=10.0):
    return max(lo, min(hi, g * pb * math.exp(b * m)))


def test_twin_forms_agree_at_unit_gain_inside_the_clamp():
    rng = random.Random(53)
    n = 0
    for _ in range(2000):
        pb, b, m = rng.uniform(0.1, 10), rng.uniform(0.1, 1.2), rng.uniform(-2, 2)
        if 0.1 <= osf(pb, b, m) <= 10:
            assert math.isclose(v12(1.0, pb, b, m), osf(pb, b, m), rel_tol=1e-12)
            n += 1
    assert n > 500


def test_twin_gain_is_absorbed_into_the_baseline():
    rng = random.Random(64)
    for _ in range(2000):
        g, pb, b, m = rng.uniform(0.5, 1.5), rng.uniform(0.1, 10), rng.uniform(0.1, 1.2), rng.uniform(-2, 2)
        assert math.isclose(v12(g, pb, b, m), v12(1.0, g * pb, b, m), rel_tol=1e-12)
        if g != 1 and 0.1 < osf(pb, b, m) < 10 and 0.1 < osf(g * pb, b, m) < 10:
            assert not math.isclose(v12(g, pb, b, m), osf(pb, b, m), rel_tol=1e-9)
