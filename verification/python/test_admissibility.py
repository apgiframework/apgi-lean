"""TC-26 (seventh slice, round 84): the exclusion and data-admissibility rules of the locked pre-registration.

specification/hypotheses.json `registers` holds, from SRC-OSF (v1.1, Amendment 1), OSF Table 3 (protocol-specific
sample sizes, pp. 18-22, with its Exclusion criteria column; 8 rows, three split by page breaks) and seven prose-rule
registers (table `shape` "prose", empty header), one record per sentence, per bullet (§4.2.1, row_prefixes '●') or
per lettered clause (§4.3.2):

- OSF-R421   §4.2.1, the last two bullets: trial-level artifact rejection and the participant gate (p. 67)
- OSF-R432   §4.3.2 outlier and influential-observation policy, lead-in and clauses (a)-(e) (p. 71)
- OSF-R-ADM1 Protocol 1, Data-Admissibility Gate (p. 91; its end anchor opens p. 92)
- OSF-R-TRT1 Protocol 1, trial rejection threshold (p. 97)
- OSF-R-AG4  Protocol 4, artifact gating (p. 110)
- OSF-R-ADM6 Protocol 6, Data-Admissibility Gate (p. 122)
- OSF-R-EXC6 Protocol 6, exclusion thresholds (p. 125)

extract_sources.py --corpus verifies every record against the sha256-pinned PDF and that the records reproduce each
passage from its start anchor to its end anchor, so no rule is dropped or added.

These tests check the committed report; the shapes and split rows; that Table 3's protocols and sample sizes agree
with Tables 12 and 19; that every power statement of Table 3 recomputes under the textbook design named beside it
(osf_power.py); that the trial- and participant-level thresholds agree across all eight registers; that the rules'
cross-references resolve; the divergences the round found in the locked record (F40-F45, author items, pinned here
so that a change in the record is noticed) and the author's answers to them (round 85: hypotheses.json `errata`,
Amendment 2 §A2.6); planted faults on a synthetic text layer; and, where the untracked v1.2 draft exists, that its
passages equal the records with those errata applied.
"""
from __future__ import annotations

import copy
import json
import re

import pytest

import check_consistency as CC
import osf_power as P
import registry
from extract_sources import MD_ESCAPE, apply_errata, draft_table_rows, errata, register_hash, squash, verify_table

H = registry.load("hypotheses.json")
REG = {g["table"]["id"]: g for g in H["registers"]}
PROSE = ["OSF-R421", "OSF-R432", "OSF-R-ADM1", "OSF-R-TRT1", "OSF-R-AG4", "OSF-R-ADM6", "OSF-R-EXC6"]
ROUND84 = ["OSF-T3"] + PROSE
T3 = REG["OSF-T3"]
T3R = {r["id"]: r for r in T3["rows"]}
REC = {r["id"]: r for t in PROSE for r in REG[t]["rows"]}
REPORT = registry.ROOT / "verification" / "reports" / "extraction.json"


def text(r: dict, cols) -> str:
    return " ".join(r[c] for c in cols if r[c])


TXT = {rid: text(r, REG[next(t for t in PROSE if r in REG[t]["rows"])]["table"]["columns"]) for rid, r in REC.items()}


# ------------------------------------------------------------ the record --
def test_round84_registers_are_verified_against_the_locked_record():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))["hypotheses"]["registers"]
    pages = {"OSF-T3": [18, 22], "OSF-R421": [67, 67], "OSF-R432": [71, 71], "OSF-R-ADM1": [91, 92],
             "OSF-R-TRT1": [97, 97], "OSF-R-AG4": [110, 110], "OSF-R-ADM6": [122, 122], "OSF-R-EXC6": [125, 125]}
    for tid in ROUND84:
        g, got = REG[tid], rep[tid]
        assert got["table"]["status"] == "verified", (tid, got["table"]["problems"])
        assert got["table"]["pages"] == pages[tid] and got["table"]["rows"] == len(g["rows"])
        for r in g["rows"]:
            e = got["rows"][r["id"]]
            assert e["status"] == "verified", (r["id"], e["detail"])
            assert e["record_hash"] == register_hash(r, g["table"]["columns"]), f"{r['id']} changed since extraction"
    assert CC.hypothesis_check() == []


def test_shapes_ids_and_pages():
    assert [r["id"] for r in T3["rows"]] == [f"T3-P{k}" for k in range(8)]
    assert T3["table"]["columns"] == ["protocol", "population", "n_target", "power_basis", "exclusion_criteria"]
    counts = {"OSF-R421": 2, "OSF-R432": 6, "OSF-R-ADM1": 3, "OSF-R-TRT1": 3, "OSF-R-AG4": 2, "OSF-R-ADM6": 3,
              "OSF-R-EXC6": 2}
    for tid in PROSE:
        t, rows = REG[tid]["table"], REG[tid]["rows"]
        assert t["shape"] == "prose" and t["header"] == "" and t["source"] == "SRC-OSF"
        assert len(rows) == counts[tid]
        short = tid.replace("OSF-R-", "R-").replace("OSF-R", "R")
        assert [r["id"] for r in rows] == [f"{short}-{k}" for k in range(1, len(rows) + 1)]
        assert all(len(r["evidence"]) == 1 and r["evidence"][0]["page"] == t["first_page"] for r in rows)
    assert REG["OSF-R421"]["table"]["row_prefixes"] == ["●"]
    assert [r["clause"] for r in REG["OSF-R432"]["rows"]] == ["", "(a)", "(b)", "(c)", "(d)", "(e)"]
    for r in [r for t in ROUND84 for r in REG[t]["rows"]]:
        assert r["record_status"] in CC.RECORD_STATUSES and r["owner"] and "approval_date" in r


def test_table3_split_rows_join_to_the_full_cells():
    cols = T3["table"]["columns"]
    split = [(r["id"], [e["page"] for e in r["evidence"]]) for r in T3["rows"] if len(r["evidence"]) == 2]
    assert split == [("T3-P0", [18, 19]), ("T3-P6", [20, 21]), ("T3-P7", [21, 22])]
    for r in T3["rows"]:
        if len(r["evidence"]) == 2:
            head, tail = (e["cells"] for e in r["evidence"])
            for c, h, t in zip(cols, head, tail):
                assert squash(h + t) == squash(r[c]), (r["id"], c)


# ------------------------------------------------- Table 3 against Tables 12 and 19 --
def test_table3_protocols_are_the_table19_protocols_in_order():
    t19 = [r["protocol"] for r in REG["OSF-T19"]["rows"] if r["protocol"]]
    assert [r["protocol"] for r in T3["rows"]] == list(dict.fromkeys(t19))
    assert [r["protocol"] for r in T3["rows"]] == sorted({p["protocol"] for p in H["predictions"]} - {"Multi-Scale (spectral)"})


# Per protocol: the H numbers of Table 12 whose codes it carries, and the sample sizes both tables state.
SIZES = {"T3-P0": (["H2"], ["115"]), "T3-P1": (["H1", "H3", "H4"], ["62", "48"]), "T3-P3": (["H5"], ["40", "36"]),
         "T3-P4": (["H6"], ["64", "55", "48"]), "T3-P5": (["H11"], ["44", "36"]), "T3-P6": (["H12"], ["20", "12"]),
         "T3-P7": (["H14"], ["110"])}


def test_table3_sample_sizes_are_the_table12_min_n_cells():
    """Each Table 12 Min n cell states the sample sizes of its protocol's Table 3 row (Protocol 2, in silico and
    hierarchical, has no Table 12 row with a Min n of its own)."""
    t12 = {r["h"]: r for r in REG["OSF-T12"]["rows"]}
    num = re.compile(r"(?<![\d.])\d+(?![\d.])")
    for rid, (hs, ns) in SIZES.items():
        have = set(num.findall(T3R[rid]["n_target"]))
        assert set(ns) <= have, (rid, ns, have)
        for h in hs:
            proto = int(T3R[rid]["protocol"].split()[1])
            assert all(c.startswith(f"{proto}.") for c in t12[h]["codes"]), (rid, h)
            assert set(ns) <= set(num.findall(t12[h]["min_n"])), (rid, h, t12[h]["min_n"])


# ------------------------------------------------------- power, recomputed --
# (row, literal phrase in its Power basis or N cell, design read for it, recomputed value, stated value, tolerance)
# Tolerance is half a unit of the stated value's last digit; "≈" statements get one unit.
def _power_cases():
    return [
        ("T3-P0", "N = 115 (90% power, r = 0.35, α = 0.01 two-tailed; Fisher-z n_required = 115)",
         "Fisher z, two-tailed", lambda: P.fisher_n(0.35, 0.01, 0.90), "ceil", 115),
        ("T3-P1", "d = 0.45, α = 0.0125", "one-sample / paired t, two-sided",
         lambda: (P.one_sample(0.45, 58, 0.0125), P.one_sample(0.45, 59, 0.0125)), "first_n", 59),
        ("T3-P1", "At N = 48 the design retains power 0.70", "one-sample / paired t",
         lambda: P.one_sample(0.45, 48, 0.0125), 0.005, 0.70),
        ("T3-P1", "at ≈21/tertile, d = 0.45 yields power 0.30 (α = 0.05)", "two-sample t, 21 per group",
         lambda: P.two_sample(0.45, 21, 0.05), 0.005, 0.30),
        ("T3-P1", "and 0.14 (α = 0.0125)", "two-sample t, 21 per group",
         lambda: P.two_sample(0.45, 21, 0.0125), 0.005, 0.14),
        ("T3-P1", "112/tertile would be required for 0.80", "two-sample t, α = 0.0125",
         lambda: (P.two_sample(0.45, 111, 0.0125), P.two_sample(0.45, 112, 0.0125)), "first_n", 112),
        ("T3-P3", "PPI d = 0.50 (paired t, power 0.80 → N ≈ 34 analyzable)", "paired t, α = 0.05",
         lambda: (P.one_sample(0.50, 33, 0.05), P.one_sample(0.50, 34, 0.05)), "first_n", 34),
        ("T3-P3", "r = 0.40 correlation, power ≈ 0.68", "Fisher z, N = 36 analyzable, α = 0.05",
         lambda: P.fisher_power(0.40, 36, 0.05), 0.01, 0.68),
        ("T3-P4", "d = 0.45 for the within-subject interaction contrast, α = 0.0167", "paired t",
         lambda: (P.one_sample(0.45, 54, 0.0167), P.one_sample(0.45, 55, 0.0167)), "first_n", 55),
        ("T3-P4", "the N = 48 minimum retains power 0.74", "paired t",
         lambda: P.one_sample(0.45, 48, 0.0167), 0.005, 0.74),
        ("T3-P5", "paired d = 0.5, α = 0.05: power 0.94 / 0.90 / 0.83", "paired t at N = 52, 44, 36",
         lambda: [P.one_sample(0.5, n, 0.05) for n in (52, 44, 36)], 0.005, [0.94, 0.90, 0.83]),
        ("T3-P7", "f² ≈ 0.077", "f² = ΔR² / (1 − R²_full), R²_full = 0.30 + 0.05",
         lambda: 0.05 / (1 - 0.30 - 0.05), 0.001, 0.077),
        ("T3-P7", "power ≈ 0.68 at α = 0.048 for ΔR² = 0.05", "F(1, N − 3 − 1), λ = f²·N, N = 80",
         lambda: P.f1_power(0.077, 80, 0.048, 3), 0.01, 0.68),
        ("T3-P7", "≈ 0.63 with 10% loss to 3-month follow-up", "as above, N = 72",
         lambda: P.f1_power(0.077, 72, 0.048, 3), 0.01, 0.63),
    ]


@pytest.mark.parametrize("case", _power_cases(), ids=lambda c: f"{c[0]}:{c[1][:30]}")
def test_table3_power_statement_recomputes(case):
    rid, phrase, _design, compute, tol, stated = case
    r = T3R[rid]
    assert phrase in r["power_basis"] or phrase in r["n_target"], (rid, phrase)
    got = compute()
    if tol == "ceil":
        assert stated - 1 < got <= stated, got            # 114.45 → 115
    elif tol == "first_n":
        below, at = got
        assert below < 0.80 <= at, got                    # smallest N reaching power 0.80
    elif isinstance(stated, list):
        assert all(abs(g - s) <= tol for g, s in zip(got, stated)), got
    else:
        assert abs(got - stated) <= tol, got


def test_table3_enrollment_arithmetic():
    """N = 59 needed, 62 enrolled 'to absorb ~5% unusable datasets': 62 × 0.95 = 58.9, which rounds to 59.
    Protocol 3: 36 of 40 analyzable is the stated '≈ 10% motion exclusion'. Protocol 4: 64 enrolled 'to absorb 15%
    attrition' leaves 54.4, below the 55 analyzable (F44: 64 absorbs 14.1%; 65 would absorb 15%)."""
    assert "enrollment targets N = 62 to absorb ~5% unusable datasets" in T3R["T3-P1"]["power_basis"]
    assert round(62 * 0.95) == 59
    assert "N = 40 enrolled / N = 36 analyzable (≈ 10% motion exclusion)" == T3R["T3-P3"]["n_target"]
    assert 1 - 36 / 40 == pytest.approx(0.10)
    assert "power = 0.80 → N = 55 analyzable; N = 64 enrolled to absorb 15% attrition" in T3R["T3-P4"]["power_basis"]
    assert round(64 * 0.85, 1) == 54.4 and 64 * 0.85 < 55 <= 65 * 0.85
    assert "VS/UWS (n=30), MCS (n=30), EMCS (n=20), healthy controls (n=30)" == T3R["T3-P7"]["population"]
    assert 30 + 30 + 20 + 30 == 110 and 30 + 30 + 20 == 80
    assert "in the 80 patients" in T3R["T3-P7"]["power_basis"] and "N = 110 total" in T3R["T3-P7"]["n_target"]


# ------------------------------------------------------ thresholds agree --
PCT = re.compile(r"(\d+)\s?%")
# Every record that states a participant-level (or session-level) trial-rejection threshold, with its reading.
GATE = {"T3-P1": ">30% trial rejection", "T3-P4": ">30% EEG trial rejection", "T3-P6": ">30% trials with interictal discharges",
        "R421-2": "Participants with > 30% rejected trials", "R432-3": "> 30% trial rejection, Data-Admissibility Gate",
        "R-ADM1-2": "Participants with > 30% of trials rejected", "R-TRT1-2": "more than 30% trial rejection",
        "R-TRT1-3": "This 30% value", "R-AG4-2": "A session with > 30% trial rejection",
        "R-ADM6-2": "The 30% participant-level Data-Admissibility Gate", "R-EXC6-1": "more than 30% of trials are excluded"}


def test_participant_gate_is_30_percent_strict_everywhere():
    allt = dict(TXT, **{k: v["exclusion_criteria"] for k, v in T3R.items()})
    for rid, phrase in GATE.items():
        assert phrase in allt[rid], rid
    # completeness: every record of the eight registers that states a percentage of trials is in GATE, or is a
    # non-EEG threshold of Table 3 (Protocol 2 catch-trial errors and task completion, Protocol 3 fMRI volumes)
    other = {"T3-P2": {"25", "80"}, "T3-P3": {"10"}}
    for rid, t in allt.items():
        ps = set(PCT.findall(t))
        if rid in GATE:
            assert ps == {"30"}, (rid, ps)
        else:
            assert ps == other.get(rid, set()), (rid, ps)
    # strict: every stated gate excludes above 30% ('>' or 'more than'), none at 30% itself
    for rid in GATE:
        assert not re.search(r"≥\s?30|at least 30|30\s?% or more", allt[rid]), rid
        assert re.search(r">\s?30%|more than 30%|This 30% value|The 30% participant-level", allt[rid]), rid


def test_trial_level_thresholds_agree():
    uv = {rid: set(re.findall(r"(\d+) µV", t)) for rid, t in TXT.items() if "µV" in t}
    assert uv == {"R421-1": {"150", "200"}, "R432-2": {"150"}, "R-ADM1-1": {"150", "200"}, "R-TRT1-1": {"150"},
                  "R-AG4-1": {"150", "200"}}
    for rid in ("R421-1", "R-ADM1-1", "R-AG4-1"):   # 200 µV is the online monitor, never a rejection criterion
        assert re.search(r"±200 µV[^;.]*(technician alert|online)|technician alert at ±200 µV", TXT[rid]), rid
    assert "not a rejection criterion" in TXT["R421-1"] and "technician alert only" in TXT["R-ADM1-1"]
    assert "ICLabel muscle probability > 0.80" in TXT["R-ADM1-1"] and "ICLabel probability > 0.8)" in TXT["R-TRT1-1"]
    for rid in ("R-ADM6-1", "R-EXC6-1"):
        assert "within ±500 ms of stimulus onset" in TXT[rid]
    assert "|z| > 6" in TXT["R-ADM6-1"] and "|z| > 6" in TXT["R432-2"]
    assert TXT["R-ADM1-3"] == TXT["R-ADM6-3"]   # both gates: rejected trials are not reconstructed


def test_cross_references_resolve():
    """§4.3.2(a) points to §4.2.1 for the 150 µV criterion and to §Protocol 6 for the iEEG rule; the Protocol 1 gate and
    the Protocol 4 gating point to §4.2.1. Each target register states what the pointer says it states."""
    assert "the 150 µV peak-to-peak criterion (§4.2.1)" in TXT["R432-2"]
    assert "threshold of 150 µV" in TXT["R421-1"]
    assert "the interictal-discharge and |z| > 6 rule of §Protocol 6" in TXT["R432-2"]
    assert "interictal epileptiform discharge" in TXT["R-ADM6-1"] and "|z| > 6" in TXT["R-ADM6-1"]
    assert "(§4.2.1)" in TXT["R-ADM1-1"] and "(§4.2.1)" in TXT["R-AG4-1"]
    assert "(series-canonical Data-Admissibility Gate)" in T3R["T3-P1"]["exclusion_criteria"]
    assert "series-canonical threshold defined by the Data-Admissibility Gate" in TXT["R-TRT1-3"]


# ------------------------------------------- divergences in the locked record --
def test_f40_protocol6_gate_counts_different_trials():
    """F40 (author): Table 3 and the Protocol 6 exclusion thresholds count only interictal-discharge trials toward the
    30%, while the Protocol 6 gate rejects trials for a discharge or a channel |z| > 6 and applies the 30% gate to
    rejected trials, as §4.3.2(a) does. A participant with 20% discharge trials and 15% |z| > 6 trials passes the
    first reading (20% ≤ 30%) and fails the second (35% > 30%)."""
    assert ">30% trials with interictal discharges" in T3R["T3-P6"]["exclusion_criteria"]
    assert TXT["R-EXC6-1"].startswith("Trials contaminated by interictal epileptiform discharges")
    assert "|z|" not in TXT["R-EXC6-1"] + T3R["T3-P6"]["exclusion_criteria"]
    assert "or a channel amplitude |z| > 6" in TXT["R-ADM6-1"] and "are excluded from analysis" in TXT["R-ADM6-1"]
    ied, z = 0.20, 0.15
    assert ied <= 0.30 < ied + z


def test_f41_protocol4_gate_is_stated_per_session():
    """F41 (author): Protocol 4 (a crossover) fails a session above 30%; the gate elsewhere is a participant-level rule
    'applied uniformly across all EEG-dependent protocols'. The record does not say what a failed session means for
    the participant."""
    assert TXT["R-AG4-2"] == "A session with > 30% trial rejection fails the Data-Admissibility Gate."
    assert "participant-level threshold is applied uniformly across all EEG-dependent protocols" in TXT["R-ADM1-2"]
    assert "Participant level." == REC["R432-3"]["heading"]
    assert "Crossover" in T3R["T3-P4"]["protocol"]


def test_f42_trial_rejection_threshold_cites_the_discordance_section():
    """F42 (author): the Protocol 1 trial rejection threshold says the gate is defined at §3.5.2; §3.5.2 is the
    Statistical Discordance Resolution Protocol, which presupposes admissible data but does not define the gate
    (locked record p. 50). The gate is defined in the Protocol 1 subsection (OSF-R-ADM1) and §4.2.1 (OSF-R421)."""
    assert "Data-Admissibility Gate (§3.5.2)" in TXT["R-TRT1-3"]
    assert "Participants with > 30% of trials rejected fail the Data-Admissibility Gate" in TXT["R-ADM1-2"]
    draft = registry.ROOT / REG["OSF-R-TRT1"]["table"]["draft"]["file"]
    if draft.exists():
        d = draft.read_text(encoding="utf-8")
        assert "### **3.5.2 Statistical Discordance Resolution Protocol**" in d
        assert "Data-Admissibility Gate (§4.2.1)" in d and "Data-Admissibility Gate (§3.5.2)" not in d   # A2-E4


def test_f43_no_further_trimming_against_the_section_421_rejections():
    """F43 (author): §4.3.2(a) permits no trial-level rejection beyond the 150 µV criterion, the iEEG rule and the RT
    rule, 'unless a protocol body specifies otherwise'. The Protocol 1 gate and threshold are protocol bodies (ICLabel
    muscle > 0.80); §4.2.1 is not, and its artifact-rejection bullet adds muscle detection via high-frequency power
    (> 3 SD). Whether artifact detection counts as 'trimming' is not stated."""
    assert TXT["R432-2"].endswith("No further trial-level trimming is permitted.")
    assert "unless a protocol body specifies otherwise" in TXT["R432-1"]
    assert "muscle artifact detection via high-frequency power (> 3 SD from mean)" in TXT["R421-1"]
    assert "ICLabel" in TXT["R-ADM1-1"] and "ICLabel" in TXT["R-TRT1-1"] and "ICLabel" not in TXT["R432-2"]


def test_f45_table3_names_the_gate_for_protocols_1_4_and_6_only():
    """F45 (author): the gate applies to all EEG-dependent protocols (OSF-R-ADM1), and §4.2.1 makes HEP processing
    binding for Protocols 0, 1, 4, 5 and 7 (locked record p. 66); Table 3's Exclusion criteria cells name the 30% gate
    for Protocols 1, 4 and 6 only (Protocol 7 names 'severe movement artifacts' without a threshold)."""
    named = [rid for rid, r in T3R.items() if "30%" in r["exclusion_criteria"]]
    assert named == ["T3-P1", "T3-P4", "T3-P6"]
    assert "severe movement artifacts" in T3R["T3-P7"]["exclusion_criteria"]


# ------------------------------------------- the author's answers (round 85) --
ERR = {e["id"]: e for e in errata()}
FIXED = {tid: {r["id"]: r for r in apply_errata(tid, REG[tid]["rows"])} for tid in ROUND84 + ["OSF-M4b"]}


def test_every_finding_f40_to_f45_has_an_answer_bound_to_the_locked_text():
    r85 = {f"A2-E{i}" for i in range(1, 9)}                 # round 87 adds A2-E9 onward (F46-F52, test_errata_f46_f52.py)
    assert sorted({e["finding"] for k, e in ERR.items() if k in r85}) == ["F40", "F41", "F42", "F43", "F44", "F45"]
    assert CC.erratum_check() == []
    for k, e in ERR.items():
        n = int(k.split("E")[1])
        day = "2026-12-03" if n >= 53 else "2026-11-30" if n >= 42 else "2026-11-29"   # r92: A2-E42 on; r102: A2-E53
        assert e["decision_owner"] == "Uxod" and e["decision_date"] == day and "§A2.6" in e["amendment"]
        assert e["record_status"] == "Proposed" and e["approval_date"] is None


def test_f40_answer_counts_every_rejected_trial_in_protocol_6():
    """After A2-E1 and A2-E2, the three Protocol 6 statements of the gate name both rejection criteria."""
    for rid, tid, col in (("T3-P6", "OSF-T3", "exclusion_criteria"), ("R-EXC6-1", "OSF-R-EXC6", "rule")):
        t = FIXED[tid][rid][col]
        assert "±500 ms" in t and "|z| > 6" in t, rid
    assert "|z| > 6" in TXT["R-ADM6-1"]
    ied, z = 0.20, 0.15                                   # the F40 participant: now excluded under every statement
    assert ied + z > 0.30


def test_f41_answer_makes_the_protocol4_gate_participant_level():
    t = FIXED["OSF-R-AG4"]["R-AG4-2"]["rule"]
    assert "each of the four sessions" in t and "a participant" in t and "all Protocol 4 confirmatory analyses" in t
    assert "retained for sensitivity analyses" in t and "retained for sensitivity analyses" in TXT["R-TRT1-2"]


def test_f42_answer_cites_the_section_that_defines_the_gate():
    t = FIXED["OSF-R-TRT1"]["R-TRT1-3"]["rule"]
    assert "Data-Admissibility Gate (§4.2.1)" in t and "§3.5.2" not in t
    assert "fail the registered admissibility gate" in TXT["R421-2"]


def test_f43_answer_names_the_421_pipeline_as_the_only_scalp_eeg_trial_rule():
    t = FIXED["OSF-R432"]["R432-2"]["rule"]
    assert "rejected only by the pre-processing rules of §4.2.1" in t and t.endswith("No further trial-level trimming is permitted.")
    assert "muscle artifact detection" in TXT["R421-1"]


def test_f44_answer_keeps_the_sample_sizes_and_states_the_attrition_they_absorb():
    t3 = FIXED["OSF-T3"]["T3-P4"]["power_basis"]
    m4 = FIXED["OSF-M4b"]["M4b-8"]["text"]
    assert "N = 64 enrolled to absorb ≈ 14% attrition" in t3 and "≈ 14% attrition" in m4
    assert "15%" not in t3 + m4
    assert T3R["T3-P4"]["n_target"] == FIXED["OSF-T3"]["T3-P4"]["n_target"]          # 64 / 55 / 48 unchanged
    assert 64 * (1 - 0.14) >= 55 > 64 * (1 - 0.15)


def test_f45_answer_is_a_note_after_table3_naming_every_eeg_protocol():
    n = ERR["A2-E8"]
    assert n["kind"] == "note" and n["after_row"] == "T3-P7"
    assert "Protocols 0, 1, 4, 5, 6 and 7" in n["corrected"] and "> 30% rejected trials; §4.2.1" in n["corrected"]
    assert all(FIXED["OSF-T3"][r]["exclusion_criteria"] == T3R[r]["exclusion_criteria"] for r in ("T3-P0", "T3-P5", "T3-P7"))


# ----------------------------------------------------------- planted faults --
def fake_source(tid: str, rows=None, extra: str = "") -> list[str]:
    """A text layer laid out like the register's pages, generated from its records (one page per evidence page)."""
    t = REG[tid]["table"]
    rows = REG[tid]["rows"] if rows is None else rows
    pre = t.get("row_prefixes") or [""] * len(t["columns"])
    raw = [""] * 155
    body = " ".join(" ".join(p + r[c] for p, c in zip(pre, t["columns"])) for r in rows)
    raw[t["first_page"] - 1] = " ".join(["Preceding text.", t["start_after"], body + extra]
                                        + ([] if t["last_page"] > t["first_page"] else [t["end_before"], "More."]))
    if t["last_page"] > t["first_page"]:
        raw[t["last_page"] - 1] = t["end_before"] + " More."
    return raw


def run(tid, rows=None, raw=None, table=None):
    g = REG[tid]
    return verify_table(table or g["table"], g["rows"] if rows is None else rows, [], raw if raw is not None else fake_source(tid))


@pytest.mark.parametrize("tid", PROSE)
def test_fake_source_verifies(tid):
    res = run(tid)
    assert res["table"]["status"] == "verified", res["table"]["problems"]
    assert all(v["status"] == "verified" for v in res["rows"].values())


def test_planted_threshold_change_fails():
    rows = copy.deepcopy(REG["OSF-R-ADM6"]["rows"])
    rows[1]["rule"] = rows[1]["rule"].replace("30%", "25%")
    res = run("OSF-R-ADM6", rows=rows)
    assert res["rows"]["R-ADM6-2"]["detail"] == "row not on page 122" and res["table"]["status"] == "failed"


def test_planted_dropped_sentence_fails():
    res = run("OSF-R-TRT1", rows=REG["OSF-R-TRT1"]["rows"][:2])
    assert any(p.startswith("page 97: registered rows do not reproduce") for p in res["table"]["problems"])


def test_planted_unregistered_rule_in_the_source_fails():
    res = run("OSF-R-EXC6", raw=fake_source("OSF-R-EXC6", extra=" Outliers beyond 3 SD are removed."))
    assert any(p.startswith("page 125: registered rows do not reproduce") for p in res["table"]["problems"])


def test_planted_swapped_sentences_fail():
    rows = copy.deepcopy(REG["OSF-R-ADM1"]["rows"])
    rows[0], rows[1] = rows[1], rows[0]
    res = run("OSF-R-ADM1", rows=rows, raw=fake_source("OSF-R-ADM1"))
    assert any(p.startswith("page 91: registered rows do not reproduce") for p in res["table"]["problems"])


def test_planted_relabelled_clause_fails():
    rows = copy.deepcopy(REG["OSF-R432"]["rows"])
    rows[2]["clause"] = "(c)"
    assert run("OSF-R432", rows=rows)["rows"]["R432-3"]["detail"] == "row not on page 71"


def test_planted_missing_bullet_marker_fails():
    raw = fake_source("OSF-R421")
    raw[66] = raw[66].replace("●Participants", "Participants").replace("● Participants", "Participants", 1)
    assert run("OSF-R421", raw=raw)["rows"]["R421-2"]["detail"] == "row not on page 67"


def test_planted_table3_cell_edit_is_caught_in_a_split_row():
    rows = copy.deepcopy(T3["rows"])
    rows[6]["exclusion_criteria"] = rows[6]["exclusion_criteria"].replace(">30%", ">20%")
    res = verify_table(T3["table"], rows, [], [""] * 155)
    assert "exclusion_criteria: head + tail != cell" in res["rows"]["T3-P6"]["detail"]


# ------------------------------------------------------------ v1.2 draft --
def _draft():
    f = registry.ROOT / T3["table"]["draft"]["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    return f


def test_v12_draft_table3_equals_the_locked_record_with_the_errata():
    """The v1.2 draft's Table 3 is the locked table with A2-E1 and A2-E6 applied, followed by the A2-E8 note."""
    f = _draft()
    rows = draft_table_rows(f, T3["table"]["draft"]["table_heading"])
    fixed = apply_errata("OSF-T3", T3["rows"])
    assert rows[0] == ["Protocol", "Population", "N (target)", "Power basis", "Exclusion criteria"]
    assert rows[1:] == [[r[c] for c in T3["table"]["columns"]] for r in fixed if "note" not in r]
    lines = f.read_text(encoding="utf-8").split("\n")
    k = max(i for i, line in enumerate(lines) if line.startswith("| **Protocol 7 (DoC-Biomarker)** | VS/UWS"))
    note = next(r["note"] for r in fixed if "note" in r)
    assert lines[k + 1] == "" and MD_ESCAPE.sub(r"\1", lines[k + 2]) == note


@pytest.mark.parametrize("tid", PROSE)
def test_v12_draft_passages_equal_the_locked_record_with_the_errata(tid):
    lines = _draft().read_text(encoding="utf-8").split("\n")
    t, rows = REG[tid]["table"], apply_errata(tid, REG[tid]["rows"])
    d = t["draft"]
    i = [k for k, line in enumerate(lines) if line == d["passage_heading"]][d["occurrence"] - 1]
    window = squash(MD_ESCAPE.sub(r"\1", "\n".join(lines[i + 1:i + 60])).replace("**", ""))
    # the draft writes '*' for the PDF's '●' bullets and '**…**' for run-in labels
    want = squash("".join("".join(r[c] for c in t["columns"]) for r in rows))
    assert want in window.replace("*", ""), tid
