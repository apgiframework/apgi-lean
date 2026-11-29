"""TC-26 ninth slice (round 86): the remaining tables of the locked OSF record as cell registers, and the cross-checks
they make possible.

Registered here: OSF Tables 1 (reduced model), 2 (research questions), 4 (stage alignment), 5-11 (the per-protocol prediction tables), 14 (discordance decision
matrix), 18 (protocol summary), 20-22 (Appendices A-C) and 23 (Appendix D glossary), 169 rows, each verified cell for
cell against the sha256-pinned SRC-OSF text layer by extract_sources.verify_table; and three short prose registers that
close the last gaps between §4 and Appendix E (OSF-G5a: the §5 heading and lead-in; OSF-G6a: the §6 heading; OSF-GDa:
the Appendix D heading). With them every table of the record from Table 3 to Table 23 is registered, and §3 to
Appendix E is registered without a gap. A second pass registers the front matter and §1-§2 (OSF-G0a, OSF-G1a, OSF-G2a,
255 records) and Tables 1 and 2 (16 rows), so the locked record is registered from its first page to the end of
Appendix E (hypotheses.json `sections`: OSF-S0-2, OSF-S3-4, OSF-S5-6, OSF-S7, OSF-S-APX-AC, OSF-S-APX-DE). Not
registered: the References.

Cross-checks (read literally from the locked record; a disagreement is reported, never resolved here):
- Tables 5-11 hold, protocol by protocol, exactly the Table 19 codes in Table 19's order and exactly the Table 15 codes.
- Each code's numeric criteria in Tables 5-11 are compared with Table 19's; every number Table 19 does not state is
  pinned below, with the code, as either
  a difference of detail (same rule) or a finding (F46-F50; answered by the Amendment 2 errata A2-E9 to A2-E29,
  checked in test_errata_f46_f52.py). A new difference fails the test.
- Table 14 partitions the (p, BF₁₀) plane and assigns the scenario the §3.5.2 prose assigns (test_methods.py).
- Tables 3, 4, 18 and 19 name the same eight protocols; Table 4 stages each protocol once.
- Table 23 states the registry's θ₀ band and default, θ_floor, γ_sig and τ_θ ranges and the α_psy floor; its typical
  bands for Πᵉ, Πⁱ and β_SM lie inside the registry ranges; its κ band is the registry's κ_syn band (F51).
- Table 20's composite band is the Pred 6.D band of Table 10; Table 21's θ₀ prior is Table 23's.

extract_sources.table_segments gained two cases this round (both exercised by Tables 5 and 14 and tested on synthetic
pages below): a caption alone at the foot of the first page, and an end anchor that opens the last page.
"""
from __future__ import annotations

import copy
import json
import re
from fractions import Fraction

import pytest

import registry
from extract_sources import apply_errata, draft_table_rows, register_hash, squash, table_segments, verify_table

H = registry.load("hypotheses.json")
REG = {g["table"]["id"]: g for g in H["registers"]}
SEC = {s["id"]: s for s in H["sections"]}
NUMS = (1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 14, 18, 20, 21, 22, 23)
NEW = [f"OSF-T{n}" for n in NUMS]
PROSE = ["OSF-G5a", "OSF-G6a", "OSF-GDa"]
FRONT = ["OSF-G0a", "OSF-G1a", "OSF-G2a"]
SIZES = {1: 8, 2: 8, 4: 4, 5: 6, 6: 7, 7: 4, 8: 3, 9: 5, 10: 5, 11: 7, 14: 2, 18: 8, 20: 8, 21: 7, 22: 15, 23: 72}
PAGES = {1: (8, 9), 2: (9, 11), 4: (23, 24), 5: (25, 28), 6: (28, 29), 7: (29, 30), 8: (30, 31), 9: (31, 33), 10: (33, 35), 11: (35, 38),
         14: (51, 52), 18: (71, 72), 20: (136, 136), 21: (136, 137), 22: (138, 139), 23: (143, 147)}
REPORT = registry.ROOT / "verification" / "reports" / "extraction.json"
CODE = re.compile(r"^Pred (\d)\.([A-H])\b")
T19 = {f"{m[1]}.{m[2]}": r for r in REG["OSF-T19"]["rows"] if (m := CODE.match(r["code"]))}
T15 = {c: p for p in H["predictions"] for c in p["codes"]}
PARAM = {p["id"]: p for p in registry.load("parameters.json")["parameters"]}


def rows(tid):
    return {r["id"]: r for r in REG[tid]["rows"]}


def code(r) -> str:
    m = CODE.match(r["code"])
    return f"{m[1]}.{m[2]}"


def last_row_anchor(g: dict) -> str:
    last = g["rows"][-1]
    ev = last["evidence"]
    cells = ev[-1]["cells"] if len(ev) == 2 else [last[c] for c in g["table"]["columns"]]
    return " ".join(c for c in cells if c)


def joined(g: dict) -> str:
    return "".join(squash("".join(r[c] for c in g["table"]["columns"])) for r in g["rows"])


# ------------------------------------------------------------ the record --
def test_round86_registers_are_verified_against_the_locked_record():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))["hypotheses"]["registers"]
    for tid in NEW + PROSE + FRONT:
        g, got = REG[tid], rep[tid]
        assert got["table"]["status"] == "verified", (tid, got["table"]["problems"])
        for r in g["rows"]:
            e = got["rows"][r["id"]]
            assert e["status"] == "verified" and e["record_hash"] == register_hash(r, tuple(g["table"]["columns"])), r["id"]


def test_round86_register_shapes():
    for n in NUMS:
        g = REG[f"OSF-T{n}"]
        t = g["table"]
        assert t["source"] == "SRC-OSF" and t.get("shape") is None
        assert t["start_after"].startswith(f"Table {n}. ")
        assert (t["first_page"], t["last_page"]) == PAGES[n]
        assert len(g["rows"]) == SIZES[n], n
        assert [r["id"] for r in g["rows"]] == [f"T{n}-{i}" for i in range(1, SIZES[n] + 1)]
        assert all(set(t["columns"]) <= set(r) for r in g["rows"])
        firsts = [r["evidence"][0]["page"] for r in g["rows"]]
        assert firsts == sorted(firsts) and t["first_page"] <= firsts[0] and firsts[-1] <= t["last_page"]
        for r in g["rows"]:
            ev = r["evidence"]
            assert len(ev) in (1, 2) and (len(ev) == 1 or ev[1]["page"] == ev[0]["page"] + 1)
    assert sum(SIZES.values()) == 169
    assert sum(len(r["evidence"]) == 2 for n in NUMS for r in REG[f"OSF-T{n}"]["rows"]) == 13
    assert [len(REG[t]["rows"]) for t in FRONT] == [123, 15, 117]
    for tid in PROSE + FRONT:
        assert REG[tid]["table"]["shape"] == "prose" and REG[tid]["table"]["columns"] == ["heading", "marker", "label", "text"]
    assert [r["heading"] for r in REG["OSF-G5a"]["rows"]] == ["5. Protocol Summary Table", "", ""]
    assert [r["heading"] for r in REG["OSF-G6a"]["rows"]] == ["6. Predictions: All Protocols"]
    assert [r["heading"] for r in REG["OSF-GDa"]["rows"]] == ["Appendix D: Notation and Symbol Glossary"]


def test_every_table_of_the_record_is_registered():
    ids = {g["table"]["id"] for g in H["registers"]} | {H["table"]["id"]}
    assert {f"OSF-T{n}" for n in range(1, 24)} <= ids
    draft = registry.ROOT / REG["OSF-T1"]["table"]["draft"]["file"]
    if draft.exists():                              # the draft has no table beyond Table 23
        nums = [int(m[1]) for m in re.finditer(r"^\*\*Table (\d+)\\\.", draft.read_text(encoding="utf-8"), re.M)]
        assert nums == list(range(1, 24))
    assert not [e for s in H["sections"] for e in s["registers"] if e.startswith("Table ")]


def test_sections_run_from_section3_to_appendix_e_without_a_gap():
    order = ["OSF-S0-2", "OSF-S3-4", "OSF-S5-6", "OSF-S7", "OSF-S-APX-AC", "OSF-S-APX-DE"]
    assert [s["id"] for s in H["sections"]] == order          # in document order
    get = lambda e: {"table": H["table"], "rows": H["predictions"]} if e == "OSF-T15" else REG[e]
    seq = [e for sid in order for e in SEC[sid]["registers"]]
    assert len(seq) == len(set(seq))
    pages = [get(e)["table"]["first_page"] for e in seq]
    assert pages == sorted(pages)
    # the joins this round added
    assert seq[0] == "OSF-G0a" and REG["OSF-G0a"]["table"]["start_after"] == "" and pages[0] == 1
    assert REG["OSF-G0a"]["rows"][0]["heading"] == "APGI Framework OSF Pre-Registration"
    assert seq[-1] == "OSF-AE" and REG["OSF-AE"]["table"]["end_before"] == "References"
    assert REG["OSF-G2a"]["table"]["end_before"] == REG["OSF-G3a"]["rows"][0]["heading"]
    assert REG["OSF-G2a"]["rows"][-1]["text"].endswith(REG["OSF-G3a"]["table"]["start_after"])
    for a, t, b in (("OSF-G0a", "OSF-T1", "OSF-G1a"), ("OSF-G1a", "OSF-T2", "OSF-G2a")):
        assert REG[a]["table"]["end_before"] == REG[t]["table"]["start_after"]
        assert joined(REG[b]).startswith(squash(REG[t]["table"]["end_before"]))
        assert REG[b]["table"]["start_after"] == last_row_anchor(REG[t])
    assert REG["OSF-R432"]["table"]["end_before"] == REG["OSF-G5a"]["rows"][0]["heading"]
    assert REG["OSF-R432"]["rows"][-1]["rule"].endswith(REG["OSF-G5a"]["table"]["start_after"])
    assert REG["OSF-G5a"]["table"]["end_before"] == REG["OSF-T18"]["table"]["start_after"]
    assert REG["OSF-T18"]["table"]["end_before"] == REG["OSF-G6a"]["rows"][0]["heading"]
    assert REG["OSF-G6a"]["table"]["start_after"] == last_row_anchor(REG["OSF-T18"])
    assert REG["OSF-G6a"]["table"]["end_before"] == REG["OSF-T19"]["table"]["start_after"]
    assert REG["OSF-T19"]["table"]["end_before"] == REG["OSF-M0a"]["rows"][0]["heading"]
    gca = REG["OSF-GCa"]
    assert gca["table"]["end_before"] == REG["OSF-GDa"]["rows"][0]["heading"]
    assert REG["OSF-GDa"]["table"]["start_after"] == gca["rows"][-2]["text"] + " " + gca["rows"][-1]["text"]
    assert REG["OSF-GDa"]["table"]["end_before"] == REG["OSF-T23"]["table"]["start_after"]
    assert REG["OSF-T23"]["table"]["end_before"] == REG["OSF-AE"]["table"]["start_after"]
    # each new table sits between two prose registers anchored on its caption and its last row
    for n in (4, 5, 6, 7, 8, 9, 10, 11, 14, 20, 21, 22):
        sid = "OSF-S3-4" if n < 20 else "OSF-S-APX-AC"
        o = SEC[sid]["registers"]
        i = o.index(f"OSF-T{n}")
        a, t, b = REG[o[i - 1]], REG[o[i]], REG[o[i + 1]]
        assert a["table"]["end_before"] == t["table"]["start_after"], n
        assert joined(b).startswith(squash(t["table"]["end_before"])), n
        assert b["table"]["start_after"] == last_row_anchor(t), n


# ------------------------------------------------------- the cross-checks --
@pytest.mark.parametrize("p", range(1, 8))
def test_prediction_table_holds_table19_codes_in_order_and_table15_codes(p):
    got = [code(r) for r in REG[f"OSF-T{4 + p}"]["rows"]]
    assert got == [c for c in T19 if c.startswith(f"{p}.")]
    assert sorted(got) == sorted(c for c in T15 if c.startswith(f"{p}."))
    assert len(got) == len(set(got))


NUM = re.compile(r"(?<![\w.])[−-]?\d+(?:\.\d+)?")
CRIT = ("threshold", "falsified_if", "confirming", "falsifying")
# Every code whose Table 5-11 row states a number its Table 19 row does not, with the reading (numbers compared as
# exact fractions, so 0.20 and 0.2 are one number; Table 19 restating fewer particulars is the common case). 'detail': the same
# rule, stated with more or fewer particulars; F46-F50: the rules differ in the locked text (answered in test_errata_f46_f52.py).
DIFF = {"1.F": "detail", "1.B": "F46", "2.C": "F49", "2.D": "detail", "2.G": "detail", "3.C": "detail", "3.D": "detail", "5.A": "F48", "5.B": "F48", "5.E": "detail", "6.C": "F50",
        "7.B": "F47", "7.C": "F50", "7.E": "detail"}

ONLY_IN_TABLES_5_11 = {"1.F": ["1/5"], "1.B": ["3/20"], "2.C": ["0", "1000", "20", "3/10", "5", "6", "95"],
                       "2.D": ["1/100", "10000"], "2.G": ["95"], "3.C": ["1/5"], "3.D": ["2000", "4000"],
                       "5.A": ["-3/20", "3/20", "5"], "5.B": ["20", "30"], "5.E": ["5", "95"],
                       "6.C": ["1/100", "20", "40", "60"], "7.B": ["3/10"], "7.C": ["3/50"], "7.E": ["1952", "1954"]}


def _nums(s: str) -> set[str]:
    return {str(Fraction(x.replace("−", "-"))) for x in NUM.findall(s.replace(",", ""))}


def test_numeric_criteria_of_tables_5_to_11_against_table19_differ_only_where_pinned():
    seen = {}
    for p in range(1, 8):
        for r in REG[f"OSF-T{4 + p}"]["rows"]:
            c = code(r)
            a = _nums(" ".join(r[k] for k in CRIT if k in r))
            t = T19[c]
            b = _nums(" ".join((t["claim"], t["confirming"], t["falsifying"])))
            if a - b:
                seen[c] = sorted(a - b)
    assert set(seen) == set(DIFF), {k: v for k, v in seen.items() if k not in DIFF}
    assert seen == ONLY_IN_TABLES_5_11


def test_f46_pred_1b_nonsignificance_falsifies_in_table5_and_section7_but_is_indeterminate_in_table19():
    t5 = next(r for r in REG["OSF-T5"]["rows"] if code(r) == "1.B")
    assert "(interaction p > 0.15)" in t5["falsified_if"]
    assert "A nonsignificant interaction alone is indeterminate." in T19["1.B"]["falsifying"]
    body = rows("OSF-B1c")["B1c-18"]["text"]
    assert body.startswith("uniform detection across cardiac phases (interaction p > 0.15)")


def test_f47_pred_7b_is_one_estimand_in_tables_11_15_and_section7_and_two_in_table19():
    t11 = next(r for r in REG["OSF-T11"]["rows"] if code(r) == "7.B")
    assert t11["threshold"] == "r_PCI > 0.50 AND r_HEP < 0.20" and "MCS" not in json.dumps(t11, ensure_ascii=False)
    assert T15["7.B"]["construct"] == "DMN↔PCI vs. DMN↔HEP dissociation"
    assert rows("OSF-B7b")["B7b-23"]["text"] == "Pred 7.B: DMN integrity and dissociable systems"
    assert T19["7.B"]["confirming"].startswith("HEP amplitude MCS > VS/UWS (p < 0.05, d > 0.5)")
    assert T19["7.B"]["falsifying"].startswith("No significant HEP difference between MCS and VS/UWS (primary falsifier)")


def test_f48_pred_5ab_falsifiers_differ_across_tables_9_12_19_and_section7():
    t9 = {code(r): r for r in REG["OSF-T9"]["rows"]}
    assert t9["5.B"]["falsified_if"] == "Either reduction < 10%" and t9["5.A"]["falsified_if"].startswith("PCI change < 5%")
    assert T19["5.B"]["falsifying"] == "Uniform suppression of both P3b streams; or HEP equally reduced by dlPFC"
    assert rows("OSF-T12")["T12-H11"]["falsifier"].startswith("No dissociation (uniform site effects)")
    body = rows("OSF-B5b")["B5b-12"]["text"]                 # §7 states the union of the three
    assert "reduction < 10%" in body and "95% HDI of d wholly outside the ROPE" in body and "no dissociation" in body


def test_f49_pred_2c_confirmatory_statistic_differs_between_tables_6_15_and_19():
    t6 = next(r for r in REG["OSF-T6"]["rows"] if code(r) == "2.C")
    assert "Kendall τ > 0.3" in t6["threshold"] and "is a separate within-seed summary" in t6["threshold"]
    assert T15["2.C"]["classification_standard"].endswith("Kendall τ > 0.3")
    assert T19["2.C"]["confirming"] == "Cross-correlation peak at negative lag (M̂ leads by ≥ 1 trial in ≥ 75% of events)"


def test_f50_pred_6c_and_7c_criteria_differ_between_tables_10_11_and_19():
    t10 = next(r for r in REG["OSF-T10"]["rows"] if code(r) == "6.C")
    assert t10["threshold"].startswith("Quadratic RT fit p < 0.01") and "RT" not in T19["6.C"]["confirming"]
    assert "carries no discriminating weight" in rows("OSF-B6c")["B6c-15"]["text"]
    t11 = next(r for r in REG["OSF-T11"]["rows"] if code(r) == "7.C")
    assert t11["falsified_if"].startswith("No differential effect (η² < 0.06)")
    assert T19["7.C"]["falsifying"].startswith("No significant PCI change post-stimulation in MCS")


def _bf_interval(h: str) -> tuple[Fraction, bool, Fraction | None, bool]:
    """(lo, lo_closed, hi, hi_closed) of a Table 14 column header on the BF₁₀ axis."""
    q = lambda s: Fraction(s)
    if m := re.fullmatch(r"BF₁₀ ≥ (\S+)", h):
        return q(m[1]), True, None, False
    if m := re.fullmatch(r"(\S+) ≤ BF₁₀ < (\S+)", h):
        return q(m[1]), True, q(m[2]), False
    if m := re.fullmatch(r"(\S+) < BF₁₀ < (\S+)", h):
        return q(m[1]), False, q(m[2]), False
    if m := re.fullmatch(r"BF₀₁ ≥ (\S+) \(BF₁₀ ≤ (\S+)\)", h):
        assert q(m[2]) == 1 / q(m[1])
        return Fraction(0), False, q(m[2]), True
    raise AssertionError(h)


def test_table14_partitions_the_plane_as_the_section_3_5_2_scenarios():
    t = REG["OSF-T14"]
    labels = ["BF₁₀ ≥ 100", "3 ≤ BF₁₀ < 100", "1/6 < BF₁₀ < 3", "BF₀₁ ≥ 6 (BF₁₀ ≤ 1/6)"]
    assert squash(t["table"]["header"]) == squash(" ".join(labels))
    iv = sorted((_bf_interval(h) for h in labels), key=lambda x: x[0])
    assert iv[0][0] == 0 and iv[-1][2] is None
    for (lo, lc, hi, hc), (lo2, lc2, _, _) in zip(iv, iv[1:]):
        assert hi == lo2 and hc != lc2            # adjacent, no gap, no overlap
    grid = {(r["frequentist"], k): r[k].split()[0] for r in t["rows"]
            for k in ("bf_ge_100", "bf_3_100", "bf_inconclusive", "bf01_ge_6")}
    assert [r["frequentist"] for r in t["rows"]] == ["p < α", "p ≥ α"]
    assert grid == {("p < α", "bf_ge_100"): "A", ("p < α", "bf_3_100"): "B", ("p < α", "bf_inconclusive"): "C",
                    ("p < α", "bf01_ge_6"): "C", ("p ≥ α", "bf_ge_100"): "D", ("p ≥ α", "bf_3_100"): "F",
                    ("p ≥ α", "bf_inconclusive"): "F", ("p ≥ α", "bf01_ge_6"): "E"}
    # the §3.5.2 prose (OSF-G3l, test_methods.py) defines the same scenarios
    g = rows("OSF-G3l")
    assert "p < α and BF₁₀ < 3." in g["G3l-14"]["label"] + " " + g["G3l-14"]["text"]
    assert "1/6 < BF₁₀ < 100" in g["G3l-27"]["label"] + g["G3l-27"]["text"]


PROTOCOLS = ["Protocol 0 (HEP Proxy Validation)", "Protocol 1 (Cardiac-EEG)", "Protocol 2 (Somatic-AgentSim)",
             "Protocol 3 (Anticipation-fMRI)", "Protocol 4 (Metabolic-State Crossover)", "Protocol 5 (Insula-TMS)",
             "Protocol 6 (Ignition-iEEG)", "Protocol 7 (DoC-Biomarker)"]


def test_tables_3_4_18_and_19_name_the_same_eight_protocols():
    assert [r["protocol"] for r in REG["OSF-T18"]["rows"]] == PROTOCOLS
    assert [r["protocol"] for r in REG["OSF-T3"]["rows"]] == PROTOCOLS
    assert [r["protocol"] for r in REG["OSF-T19"]["rows"] if r["protocol"]] == PROTOCOLS
    staged = [p for r in REG["OSF-T4"]["rows"] for p in re.findall(r"Protocol \d \([^)]*\)", r["protocols"])]
    assert sorted(staged) == PROTOCOLS                      # every protocol staged exactly once
    assert [r["phase"].split()[1] for r in REG["OSF-T4"]["rows"]] == ["0", "1", "2", "3"]
    for n, p in zip(range(5, 12), PROTOCOLS[1:]):           # Tables 5-11 are titled by their protocol
        assert REG[f"OSF-T{n}"]["table"]["start_after"] == f"Table {n}. {p} Predictions"


def test_table2_poses_one_question_per_protocol_and_table1_lists_the_eight_reduced_model_parameters():
    assert [r["protocol"] for r in REG["OSF-T2"]["rows"]] == PROTOCOLS
    syms = [r["parameter"].split(":")[0] for r in REG["OSF-T1"]["rows"]]
    assert syms == ["θ₀", "η_Π", "τ_θ", "γ_sig", "ρ_Π", "Πⁱ", "Πᵉ", "β_SM"]
    reg = {p["symbol"] for p in PARAM.values()}
    assert {"θ₀", "τ_θ", "γ_sig", "β_SM"} <= reg and not {"η_Π", "ρ_Π"} & reg     # F52: no registry symbol


def test_f52_osf_reduced_precision_equation_differs_from_ssot_eq_prec_ode_1_by_the_restoring_target():
    """OSF Table 1: dΠⁱ/dt = η_Π·(|εⁱ| − Πⁱ) + ρ_Π·(Πⁱ_opt − Πⁱ). SSOT EQ-PREC-ODE-1 (one level, no coupling):
    dΠ/dt = −Π/τ_Π + α_Π·|ε|. With α_Π = η_Π and 1/τ_Π = η_Π + ρ_Π the two agree for every Π and |ε| only if
    ρ_Π·Πⁱ_opt = 0: the OSF form carries a constant restoring drive the SSOT form lacks (F52; answered by the note A2-E35)."""
    t1 = rows("OSF-T1")["T1-2"]["equations"]
    assert t1 == "η_Π in dΠⁱ/dt = η_Π·(|εⁱ| − Πⁱ) + ρ_Π·(Πⁱ_opt − Πⁱ)"
    osf = lambda P, e, eta, rho, opt: eta * (e - P) + rho * (opt - P)
    ssot = lambda P, e, alpha, tau: -P / tau + alpha * e
    for eta, rho in ((Fraction(1, 10), Fraction(1, 2)), (Fraction(1, 5), Fraction(3, 4))):
        alpha, tau = eta, 1 / (eta + rho)
        for P in (Fraction(1, 2), Fraction(2)):
            for e in (Fraction(0), Fraction(3, 2)):
                assert osf(P, e, eta, rho, 0) == ssot(P, e, alpha, tau)               # equal when Πⁱ_opt = 0
                assert osf(P, e, eta, rho, 1) - ssot(P, e, alpha, tau) == rho          # differ by ρ_Π·Πⁱ_opt
    assert any(r["symbol"] == "Πⁱ_opt" for r in REG["OSF-T23"]["rows"])


def test_table23_states_the_registry_values():
    t = {r["symbol"]: r["units_range"] for r in REG["OSF-T23"]["rows"]}
    assert len(t) == 72                                       # every symbol once
    th = PARAM["theta_baseline"]
    assert f"registered band [{th['range']['lo']}, {th['range']['hi']}]" in t["θ₀"] and f"prior mean {th['value']}" in t["θ₀"]
    assert f"θ_floor = {PARAM['theta_floor']['value']} is applied" in t["θ(t)"]
    g = PARAM["gamma_sig"]["range"]
    assert t["γ_sig"].startswith(f"Canonical [{g['lo']}, {g['hi']}]")
    tt = PARAM["tau_theta"]["range"]
    assert t["τ_θ"].startswith(f"Seconds; canonical range {tt['lo']}–{tt['hi']} s")
    assert t["α_psy"] == f"Dimensionless; confirmatory floor ≥ {PARAM['alpha_psy']['value']}"
    lo, hi = float(PARAM["pi_min"]["value"]), float(PARAM["pi_max"]["value"])
    for s in ("Πᵉ", "Πⁱ"):
        a, b = map(float, re.search(r"typically (\S+)–(\S+)", t[s]).groups())
        assert lo <= a < b <= hi, s
    b_sm = PARAM["beta_SM"]["range"]
    a, b = map(float, re.search(r"typically (\S+)–(\S+) ", t["β_SM"]).groups())
    assert float(b_sm["lo"]) <= a < b <= float(b_sm["hi"])
    # Table 21 and Table 23 state the same θ₀ prior
    t21 = rows("OSF-T21")["T21-3"]
    assert t21["prior"] == "Normal(μ = 0.35, σ = 0.2)" and "Normal(0.35, 0.2) prior" in t["θ(t)"]


def test_f51_table23_kappa_band_is_the_ssot_kappa_syn_band():
    """The locked record (Tables 13, 17, 23) attaches the [10, 10⁴] ATP/bit band to κ; SSOT v1.2 attaches it to κ_syn
    (R12) and gives κ the sensitivity span 3 × 10³ to 10⁹. F51; answered by the clarifications A2-E30 to A2-E34."""
    k = next(r for r in REG["OSF-T23"]["rows"] if r["symbol"] == "κ")
    assert k["units_range"] == "ATP·bit⁻¹; conditional consistency band [10, 10⁴]"
    assert (PARAM["kappa_syn"]["range"]["lo"], PARAM["kappa_syn"]["range"]["hi"]) == ("10", "1e4")
    assert (PARAM["kappa"]["range"]["lo"], PARAM["kappa"]["range"]["hi"]) == ("3e3", "1e9")


def test_table20_composite_band_is_the_pred_6d_band():
    bands = {r["band"]: r["range"] for r in REG["OSF-T20"]["rows"]}
    assert bands["Beta/gamma composite (Pred 6.D)"] == "15–80 Hz"
    t10 = next(r for r in REG["OSF-T10"]["rows"] if code(r) == "6.D")
    assert t10["hypothesis"].startswith("Beta/gamma coherence (15–80 Hz)")
    edges = [tuple(map(float, re.findall(r"[\d.]+", bands[b]))) for b in ("Delta", "Theta", "Alpha")]
    assert edges[0][1] == edges[1][0] and edges[1][1] == edges[2][0]     # delta | theta | alpha share their edges


# ------------------------------------------------- extraction, new cases --
def _t(first, last):
    return {"id": "X", "first_page": first, "last_page": last, "start_after": "Table 9. Cap", "header": "A B",
            "end_before": "Next heading", "columns": ["a", "b"]}


def test_table_segments_caption_alone_at_the_foot_of_the_first_page():
    pages = [squash(s) for s in ("intro Table 9. Cap", "A B x1 y1 x2 y2 Next heading more")]
    seg, probs = table_segments(_t(1, 2), pages)
    assert not probs and seg == {1: "", 2: "x1y1x2y2"}
    pages[0] = squash("intro Table 9. Cap stray")                 # a cell on the caption page is not skipped
    assert table_segments(_t(1, 2), pages)[1]


def test_table_segments_end_anchor_opening_the_last_page():
    pages = [squash(s) for s in ("Table 9. Cap A B x1 y1", "A B x2 y2", "Next heading more")]
    seg, probs = table_segments(_t(1, 3), pages)
    assert not probs and seg == {1: "x1y1", 2: "x2y2", 3: ""}
    pages[2] = squash("stray Next heading")                       # text before the anchor is not a table row
    assert table_segments(_t(1, 3), pages)[1]


def _synthetic(tid: str) -> tuple[dict, list[dict], list[str]]:
    """Raw pages rebuilt from a register (title, header, rows, end anchor), so verify_table can be run on mutations."""
    g = copy.deepcopy(REG[tid])
    t, rs = g["table"], g["rows"]
    t.pop("text_layer_map", None)
    body = {n: [] for n in range(t["first_page"], t["last_page"] + 1)}
    for r in rs:
        ev = r["evidence"]
        if len(ev) == 1:
            body[ev[0]["page"]].append(" ".join(r[c] for c in t["columns"]))
        else:
            for e in ev:
                body[e["page"]].append(" ".join(e["cells"]))
    raw = [""] * (t["last_page"] + 1)
    for n, parts in body.items():
        pre = t["start_after"] if n == t["first_page"] else ""
        hdr = t["header"] if parts or n == t["first_page"] and n == t["last_page"] else ""
        post = t["end_before"] if n == t["last_page"] else ""
        raw[n - 1] = " ".join(x for x in (pre, hdr, *parts, post) if x)
    return t, rs, raw


@pytest.mark.parametrize("tid", ["OSF-T5", "OSF-T14", "OSF-T23"])
def test_planted_faults_on_a_synthetic_text_layer_are_caught(tid):
    t, rs, raw = _synthetic(tid)
    ok = verify_table(t, rs, None, raw) if t.get("text_layer_map") else verify_table(t, rs, [squash(p) for p in raw], None)
    assert ok["table"]["status"] == "verified", ok["table"]["problems"]
    run = lambda rr, pp: verify_table(t, rr, [squash(p) for p in pp], None)["table"]["status"]
    single = next(i for i, r in enumerate(rs) if len(r["evidence"]) == 1)
    col = next(c for c in t["columns"] if re.search(r"\d", rs[single][c])) if any(
        re.search(r"\d", rs[single][c]) for c in t["columns"]) else t["columns"][-1]
    bad = copy.deepcopy(rs)                                         # a number changed in the record
    bad[single][col] = re.sub(r"\d", lambda m: str((int(m[0]) + 1) % 10), bad[single][col], count=1) \
        if re.search(r"\d", bad[single][col]) else bad[single][col] + " x"
    assert run(bad, raw) == "failed"
    assert run(rs[:single] + rs[single + 1:], raw) == "failed"     # a row dropped
    inv = copy.deepcopy(rs)
    inv.insert(single + 1, {**copy.deepcopy(rs[single]), "id": "X-new"})   # a row invented (duplicated)
    assert run(inv, raw) == "failed"
    if len(rs) > 2:                                                  # two rows swapped
        sw = copy.deepcopy(rs)
        sw[single], sw[single + 1] = sw[single + 1], sw[single]
        if sw[single]["evidence"] == rs[single]["evidence"]:
            assert run(sw, raw) == "failed"
    if tid == "OSF-T14":                                            # a cell planted on the caption-only page
        pp = list(raw)
        pp[50] += " A Confirmed"
        assert run(rs, pp) == "failed"
    if tid == "OSF-T5":                                             # text planted before the anchor on p. 28
        pp = list(raw)
        pp[27] = "Pred 1.G " + pp[27]
        assert run(rs, pp) == "failed"


# ---------------------------------------------------- the v1.2 draft --
@pytest.mark.parametrize("n", NUMS)
def test_v12_draft_tables_equal_the_registered_cells(n):
    g = REG[f"OSF-T{n}"]
    f = registry.ROOT / g["table"]["draft"]["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    got = draft_table_rows(f, g["table"]["draft"]["table_heading"])[1:]
    fixed = [r for r in apply_errata(f"OSF-T{n}", g["rows"]) if "note" not in r]   # Amendment 2 errata applied (round 87)
    assert got == [[r[c] for c in g["table"]["columns"]] for r in fixed]


def test_v12_draft_front_matter_and_sections_1_2_hold_every_front_register_in_order():
    d = REG["OSF-G0a"]["table"]["draft"]
    f = registry.ROOT / d["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    lines = f.read_text(encoding="utf-8").split("\n")
    i, j = lines.index(d["section"]), lines.index(d["until"])
    body = "\n".join("●" + x[2:] if x.startswith("* ") else re.sub(r"^#{1,6} ", "", x) for x in lines[i:j])
    body = re.sub(r"\[([^\]]*)\]\((?:[^()]|\([^)]*\))*\)", r"\1", body)
    sec, at = squash(re.sub(r"\\(.)", r"\1", body).replace("**", "")), 0
    for tid in FRONT:
        want = joined(REG[tid])
        k = sec.find(want, at)
        assert k >= 0, tid
        at = k + len(want)


@pytest.mark.parametrize("tid", PROSE)
def test_v12_draft_holds_the_round86_prose_registers(tid):
    g = REG[tid]
    d = g["table"]["draft"]
    f = registry.ROOT / d["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    lines = f.read_text(encoding="utf-8").split("\n")
    i = lines.index(d["section"])
    j = next(k for k in range(i, len(lines)) if lines[k].startswith(d["until"]))
    body = squash(re.sub(r"^#{1,6} ", "", "\n".join(lines[i:j]), flags=re.M).replace("**", "").replace("\\", ""))
    assert body == joined(g), tid
