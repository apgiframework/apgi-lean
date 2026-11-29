"""Round 87: the answers to F46-F52 (Amendment 2 errata A2-E9 ... A2-E35, adopted at the author's instruction).

The locked records stay as extracted (test_tables.py still pins each finding to the words that state it). Here,
with the errata applied, each disagreement must be gone and the corrected statements must agree with each other:

- F46 Pred 1.B: Table 5 and §7 falsify only under Scenario E; a nonsignificant interaction is indeterminate (Table 19).
- F47 Pred 7.B: one estimand (the DMN dissociation) in Tables 11, 15, 19 and §7; Table 19's falsifier is Table 11's.
- F48 Pred 5.A/5.B: one 5.B falsifier (the §7 union) in Tables 9, 12, 17, 19; point cutoffs read by the interval rule.
- F49 Pred 2.C: the median within-seed τ > 0.3 is the confirmatory statistic in Tables 6, 15, 19 and §7.
- F50 Pred 6.C: AC1 decides, RT is the behavioral tier; Pred 7.C: Tables 11 and 19 state one Scenario E falsifier.
- F51: every κ band statement of the record names κ_syn, the registry's [10, 10⁴] band.
- F52: a note after Table 1 states the OSF precision equation as a named variant of EQ-PREC-ODE-1, proved in Lean.
"""
from __future__ import annotations

import re
from fractions import Fraction

import pytest

import check_consistency as CC
import registry
from extract_sources import MD_ESCAPE, apply_errata, draft_table_rows, errata

H = registry.load("hypotheses.json")
REG = {g["table"]["id"]: g for g in H["registers"]}
ERR = {e["id"]: e for e in errata()}
NEW = {k: e for k, e in ERR.items() if 9 <= int(k.split("E")[1]) <= 35}  # round 88 adds A2-E36 on (test_errata_r88.py)
FIX = {tid: {r["id"]: r for r in apply_errata(tid, g["rows"])} for tid, g in REG.items()}
PARAM = {p["id"]: p for p in registry.load("parameters.json")["parameters"]}
CODE = re.compile(r"^Pred (\d)\.([A-H])\b")


def by_code(tid: str) -> dict:
    return {f"{m[1]}.{m[2]}": r for r in FIX[tid].values() if "code" in r and (m := CODE.match(r["code"]))}


T19 = by_code("OSF-T19")


def test_every_answer_is_bound_to_the_locked_words_and_owned():
    assert CC.erratum_check() == []
    assert list(NEW) == [f"A2-E{i}" for i in range(9, 36)]
    assert sorted({e["finding"] for e in NEW.values()}) == ["F46", "F47", "F48", "F49", "F50", "F51", "F52"]
    for e in NEW.values():
        assert e["decision_owner"] == "Uxod" and e["decision_date"] == "2026-11-29" and "§A2.6" in e["amendment"]
        assert e["record_status"] == "Proposed" and e["approval_date"] is None and "round 87" in e["decided_by"]
        assert e["reason"]


def test_f46_pred_1b_falsifies_only_under_scenario_e():
    t5 = by_code("OSF-T5")["1.B"]["falsified_if"]
    b1 = FIX["OSF-B1c"]["B1c-18"]["text"]
    for s in (t5, b1):
        assert "p > 0.15" not in s and "Scenario E, §3.5.2: p ≥ α and BF₀₁ ≥ 6" in s
        assert "a nonsignificant interaction alone is indeterminate" in s
    assert "A nonsignificant interaction alone is indeterminate." in T19["1.B"]["falsifying"]


def test_f47_pred_7b_is_one_estimand_everywhere():
    t11 = by_code("OSF-T11")["7.B"]
    t19 = T19["7.B"]
    assert "MCS" not in t19["claim"] and "MCS" not in t19["confirming"]
    assert "r > 0.50 AND DMN–HEP amplitude r < 0.20" in t19["confirming"]
    assert t19["falsifying"].startswith("DMN–PCI r ≤ 0.30, or DMN–HEP r > 0.35")
    assert "values between these bounds are indeterminate" in t19["falsifying"] and "adjudicate no code" in t19["falsifying"]
    assert t11["falsified_if"].startswith("r_PCI ≤ 0.30, or r_HEP > 0.35")


B5 = NEW["A2-E16"]["corrected"]


def test_f48_pred_5b_has_one_falsifier_in_tables_9_12_17_19_and_section7():
    assert by_code("OSF-T9")["5.B"]["falsified_if"] == B5
    assert FIX["OSF-T12"]["T12-H11"]["falsifier"] == B5
    assert FIX["OSF-T17"]["T17-tms"]["falsifying"] == B5
    assert T19["5.B"]["falsifying"] == B5
    body = FIX["OSF-B5b"]["B5b-12"]["text"]
    assert "reduction < 10% (95% interval of the reduction wholly below 10%)" in body and "reduction < 10% (95% interval" in B5
    assert "wholly outside" in body and "BF₀₁ < 3 alone, is indeterminate" in B5


def test_f48_pred_5a_reads_its_point_cutoff_and_hep_clause_under_the_registered_rules():
    t9, t19 = by_code("OSF-T9")["5.A"]["falsified_if"], T19["5.A"]["falsifying"]
    for s in (t9, t19):
        assert "wholly below 5%" in s and "wholly outside [−0.15, +0.15]; Pred 5.E rule" in s
    assert "vertex sham" in t19                                # the non-specificity check (c) is kept


def test_f49_pred_2c_confirms_on_the_median_within_seed_tau():
    t6 = by_code("OSF-T6")["2.C"]["threshold"]
    assert "The confirmatory statistic is the median τ" in t6
    assert "median within-seed Kendall τ > 0.3" in T19["2.C"]["confirming"] and "not a decision criterion" in T19["2.C"]["confirming"]
    assert "median within-seed Kendall τ > 0.3 across n = 1,000 seeds as the confirmatory statistic" in FIX["OSF-B2b"]["B2b-14"]["text"]


def test_f50_pred_6c_is_decided_by_ac1():
    t10 = by_code("OSF-T10")["6.C"]
    assert t10["threshold"].startswith("AC1 Kendall τ ≥ 0.40 (decision criterion)")
    assert t10["falsified_if"].startswith("Behavioral tier (reported; does not adjudicate Pred 6.C)")
    assert "Pred 6.C is falsified by AC1: Kendall τ < 0.20 with the null supported at BF₀₁ ≥ 3." in t10["falsified_if"]
    assert "both required" not in FIX["OSF-B6c"]["B6c-13"]["text"]
    assert FIX["OSF-B6c"]["B6c-42"]["text"].endswith("does not by itself falsify Pred 6.C)")
    assert "RT" not in T19["6.C"]["confirming"]


def test_f50_pred_7c_has_one_scenario_e_falsifier_in_tables_11_and_19():
    assert by_code("OSF-T11")["7.C"]["falsified_if"] == T19["7.C"]["falsifying"] == NEW["A2-E28"]["corrected"]
    assert T19["7.C"]["falsifying"].count("Scenario E") == 2


def test_f51_every_band_statement_names_kappa_syn():
    syn = PARAM["kappa_syn"]["range"]
    assert (syn["lo"], syn["hi"]) == ("10", "1e4")
    t23 = next(r for r in FIX["OSF-T23"].values() if r.get("symbol") == "κ")["units_range"]
    assert t23.endswith("band [10, 10⁴] for κ_syn (synaptic estimator level, declared before calibration; SSOT v1.2 R12)")
    h7 = FIX["OSF-T13"]["T13-H7"]["status_reason"]
    assert "calibrated κ_syn (synaptic" in h7 and "κ_syn in (10³, 10⁴]" in h7 and "κ in (" not in h7
    k = FIX["OSF-T17"]["T17-kappa"]
    assert "calibrated κ_syn (synaptic" in k["confirming"] and k["falsifying"].startswith("Calibrated κ_syn estimates")


def test_f52_note_states_the_variant_and_names_proved_theorems():
    fixed = apply_errata("OSF-T1", REG["OSF-T1"]["rows"])
    assert [r["id"] for r in fixed][-2:] == ["T1-8", "A2-E35"]
    note = fixed[-1]["note"]
    assert "EQ-PREC-ODE-1 exactly when ρ_Π·Πⁱ_opt = 0" in note and "is not set to 0" in note
    lean = (registry.ROOT / "Apgi" / "Coverage.lean").read_text(encoding="utf-8")
    for n in re.findall(r"Apgi\.(\w+)", NEW["A2-E35"]["reason"]):
        assert re.search(rf"^theorem {n}\b", lean, re.M), n
        assert f"#print axioms Apgi.{n}" in lean, n
    # float64 twin of osfPrecRate_decompose / _equilibrium / osfPrecEq_between (exact fractions)
    rate = lambda P, e, eta, rho, opt: eta * (abs(e) - P) + rho * (opt - P)
    ode = lambda P, e, alpha, tau: -P / tau + alpha * abs(e)
    for eta, rho, opt in ((Fraction(1, 10), Fraction(1, 2), Fraction(3, 2)), (Fraction(0), Fraction(1, 4), Fraction(1, 2))):
        for e in (Fraction(-3, 2), Fraction(0), Fraction(2)):
            assert rate(Fraction(1), e, eta, rho, opt) == ode(Fraction(1), e, eta, 1 / (eta + rho)) + rho * opt
            eq = (eta * abs(e) + rho * opt) / (eta + rho)
            assert rate(eq, e, eta, rho, opt) == 0 and min(abs(e), opt) <= eq <= max(abs(e), opt)


NUM = re.compile(r"(?<![\w.§])[−-]?\d+(?:\.\d+)?")
CRIT = ("threshold", "falsified_if", "confirming", "falsifying")


def _nums(s: str) -> set[str]:
    s = re.sub(r"§\s*\d+(?:\.\d+)*", "", s).replace(",", "")
    return {str(Fraction(x.replace("−", "-"))) for x in NUM.findall(s)}


def test_after_the_errata_tables_5_to_11_and_table19_differ_only_by_detail_on_the_answered_codes():
    """test_tables.py pins, on the locked text, the numbers each of Tables 5-11 states that Table 19 does not. With
    the errata applied, the rule-changing numbers are gone: 1.B's 0.15, 7.B's 0.30 and 7.C's 0.06 leave, and 2.C's
    τ = 0.3, n = 1,000 and 95% CI now appear in Table 19. What remains is detail: 1.B's BF₀₁ ≥ 6 (Table 19 names the
    registered null-support criterion without the number), 2.C's estimator particulars (lag 0, ±5-trial window, the
    n = 20 iEEG comparison), 5.A's 'BF₀₁ < 3 alone' sentence, 5.B's Table 9 effect sizes, and 6.C's behavioral tier
    (RT p < 0.01, 40-60%, n = 20; '6' is the code '6.C' named in the corrected cell)."""
    seen = {}
    for p in range(1, 8):
        for r in FIX[f"OSF-T{4 + p}"].values():
            m = CODE.match(r["code"])
            c = f"{m[1]}.{m[2]}"
            a = _nums(" ".join(r[k] for k in CRIT if k in r))
            t = T19[c]
            extra = a - _nums(" ".join((t["claim"], t["confirming"], t["falsifying"])))
            if extra and c in ("1.B", "2.C", "5.A", "5.B", "6.C", "7.B", "7.C"):
                seen[c] = sorted(extra)
    assert seen == {"1.B": ["6"], "2.C": ["0", "20", "5", "6"], "5.A": ["3"], "5.B": ["20", "30"],
                    "6.C": ["1/100", "20", "40", "6", "60"]}


def test_after_the_errata_table15_numbers_for_2c_appear_in_table19():
    num = re.compile(r"\d+(?:\.\d+)?")
    have = set(num.findall(" ".join(T19["2.C"][k] for k in ("claim", "confirming", "falsifying"))))
    std = next(p for p in H["predictions"] if "2.C" in p["codes"])["classification_standard"]
    assert set(num.findall(std)) <= have


# ------------------------------------------------------------ the v1.2 draft --
def _draft():
    f = registry.ROOT / REG["OSF-T1"]["table"]["draft"]["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    return f


def test_v12_draft_carries_the_f52_note_after_table1():
    f = _draft()
    lines = f.read_text(encoding="utf-8").split("\n")
    rows = draft_table_rows(f, REG["OSF-T1"]["table"]["draft"]["table_heading"])
    assert rows[-1][0].startswith("β_SM")
    k = max(i for i, line in enumerate(lines) if line.startswith("| **β\\_SM: somatic modulation gain**"))
    assert lines[k + 1] == "" and MD_ESCAPE.sub(r"\1", lines[k + 2]) == NEW["A2-E35"]["corrected"]


@pytest.mark.parametrize("eid", [k for k, e in NEW.items() if e["register"].startswith("OSF-B")])
def test_v12_draft_section7_carries_the_corrected_words(eid):
    text = MD_ESCAPE.sub(r"\1", _draft().read_text(encoding="utf-8")).replace("**", "")
    e = NEW[eid]
    assert e["corrected"] in text and e["registered"] not in text.replace(e["corrected"], "")
