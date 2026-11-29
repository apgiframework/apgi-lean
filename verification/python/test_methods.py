"""TC-26 (eighth slice, round 85): the methods of the protocol bodies of the locked pre-registration.

specification/hypotheses.json `registers` holds, from SRC-OSF (v1.1, Amendment 1) §7 "Protocols 0-7 (Full
Specifications)", pp. 84-135, 28 prose registers OSF-M0a ... OSF-M7d (table `shape` "prose", empty header), columns
heading, marker ('●' for a bullet), label (a run-in bold label such as 'Safety:') and text; one record per heading,
sentence or bullet, a sentence split by a page break registered as head and tail cells.

Methods are every heading and paragraph of §7 except the figures and their captions, the Predictions subsections
(registered as OSF Tables 15 and 19), the Falsification Criteria subsections (Table 17), the Competing-theory-predictions
subsections and the round-84 passages (the two Data-Admissibility Gates, the Protocol 1 trial rejection threshold, the
Protocol 4 artifact gating, the Protocol 6 exclusion thresholds). Each maximal run of methods items between two
excluded items is one register, anchored on the PDF text that ends the item before it (start_after) and begins the
item after it (end_before); a run is also cut at each protocol heading, so that every register belongs to one protocol
(OSF-M0a is the §7 title and lead-in sentence). extract_sources.py --corpus verifies that the records reproduce each run exactly.

A second family, OSF-B0a ... OSF-B7c (19 registers, same columns), holds the rest of §7 with the same machinery: the
Predictions, Falsification Criteria and Competing-theory-predictions subsections and the figure captions. With the
methods and the round-84 passages, §7 is registered completely; hypotheses.json `sections` (OSF-S7) gives the 52
registers in document order, and consecutive registers meet without a gap (the figure images carry no text).

A third family, OSF-G3a ... OSF-GCa (21 registers, same columns), holds the prose of §3 (sampling plan, sequential
analysis, hypothesis-to-protocol mapping, open science and ethics, the discordance protocol, the analysis classes), §4
(acquisition, pre-processing, APGI-specific steps, the multiple-comparisons plan) and Appendices A-C, cut at every table:
registered tables (3, 12, 13, 15, 16, 17; since round 86 also 4-11, 14 and 20-22, test_tables.py) and the round-84
passages in §4 sit between them (`sections` OSF-S3-4, OSF-S-APX-AC). Round 86 adds OSF-G5a, OSF-G6a and OSF-GDa (the §5,
§6 and Appendix D headings), tested in test_tables.py.

These tests check the committed extraction report; ids, shapes, anchors and page order; that every register ends where
an excluded item begins; that the methods' sample sizes are the Table 3 / Table 12 figures; that every count, total
and power statement of the methods recomputes; planted faults on a synthetic text layer; and, where the untracked v1.2
draft exists, that its §7 contains every register in order, with the Amendment 2 errata applied (A2-E7, F44).
"""
from __future__ import annotations

import copy
import json
import math
import re

import pytest

import check_consistency as CC
import osf_power as P
import registry
from extract_sources import MD_ESCAPE, apply_errata, register_hash, squash, verify_table

H = registry.load("hypotheses.json")
REG = {g["table"]["id"]: g for g in H["registers"]}
IDS = [f"OSF-M{p}{s}" for p, n in enumerate([4, 3, 3, 3, 4, 3, 4, 4]) for s in "abcd"[:n]]
COLS = ["heading", "marker", "label", "text"]
REC = {r["id"]: r for t in IDS for r in REG[t]["rows"]}
BIDS = [f"OSF-B{p}{s}" for p, n in enumerate([2, 3, 2, 2, 2, 2, 3, 3]) for s in "abc"[:n]]
S7 = next(s for s in H["sections"] if s["id"] == "OSF-S7")
GIDS = [g["table"]["id"] for g in H["registers"] if g["table"]["id"].startswith("OSF-G")]
SEC = {s["id"]: s for s in H["sections"]}
T15 = {"table": H["table"], "rows": H["predictions"]}
REPORT = registry.ROOT / "verification" / "reports" / "extraction.json"


def T(rid: str) -> str:
    """A record's text (label and sentence)."""
    r = REC[rid]
    return (r["label"] + " " + r["text"]).strip()


# ------------------------------------------------------------ the record --
def test_section7_registers_are_verified_against_the_locked_record():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))["hypotheses"]["registers"]
    for tid in IDS + BIDS + GIDS:
        g, got = REG[tid], rep[tid]
        assert got["table"]["status"] == "verified", (tid, got["table"]["problems"])
        assert got["table"]["pages"] == [g["table"]["first_page"], g["table"]["last_page"]]
        assert got["table"]["rows"] == len(g["rows"])
        for r in g["rows"]:
            e = got["rows"][r["id"]]
            assert e["status"] == "verified", (r["id"], e["detail"])
            assert e["record_hash"] == register_hash(r, COLS), f"{r['id']} changed since extraction"
    assert CC.hypothesis_check() == []


def test_ids_shapes_and_page_order():
    assert [t for t in REG if t.startswith("OSF-M")] == IDS
    last = 84
    for tid in IDS:
        t, rows = REG[tid]["table"], REG[tid]["rows"]
        assert t["shape"] == "prose" and t["header"] == "" and t["source"] == "SRC-OSF" and t["columns"] == COLS
        assert t["title"].startswith(f"Protocol {tid[5]} methods (OSF §7)")
        assert last <= t["first_page"] <= t["last_page"] <= 135
        last = t["last_page"]
        assert [r["id"] for r in rows] == [f"{tid[4:]}-{k}" for k in range(1, len(rows) + 1)]
        for r in rows:
            assert r["marker"] in ("", "●")
            if r["heading"]:
                assert r["marker"] == r["label"] == r["text"] == "", r["id"]
            else:
                assert r["text"], r["id"]
            pages = [e["page"] for e in r["evidence"]]
            assert t["first_page"] <= pages[0] <= pages[-1] <= t["last_page"]
            assert len(pages) == 1 or pages[1] == pages[0] + 1
    assert sum(len(REG[t]["rows"]) for t in IDS) == 482
    assert sum(1 for r in REC.values() if len(r["evidence"]) == 2) == 14


EXCLUDED = ("Figure ", "Predictions", "Falsification Criteria", "Competing theory predictions for Protocol",
            "Data-Admissibility Gate", "Trial rejection threshold", "Artifact Gating:", "Exclusion thresholds", "Appendices")


def test_every_register_ends_where_an_excluded_item_begins():
    """The run boundaries are the only gaps: each register stops at a figure caption, a Predictions, Falsification
    Criteria or Competing-theory subsection, a round-84 passage or the Appendices; the round-84 passages that sit in
    §7 start where a methods register ends."""
    cuts = 0
    for a, b in zip(IDS, IDS[1:] + [None]):
        end = REG[a]["table"]["end_before"]
        if end.startswith(EXCLUDED):
            continue
        # otherwise the next protocol's heading opens the next register, which starts where this one stops
        assert b is not None and end == REG[b]["rows"][0]["heading"], a
        assert re.match(r"Protocol \d \(", end) and end.startswith(f"Protocol {b[5]} ("), a
        last = REG[a]["rows"][-1]
        assert REG[b]["table"]["start_after"] in (last["label"] + " " + last["text"]).strip(), b
        cuts += 1
    assert cuts == 7          # before Protocols 0, 1, 3, 4, 5, 6 and 7 (Protocol 2 follows the round-84 TRT1 passage)
    ends = {REG[t]["table"]["end_before"] for t in IDS}
    for r84, start in (("OSF-R-ADM1", "Data-Admissibility Gate (EEG Trial Rejection Threshold)"),
                       ("OSF-R-TRT1", "Trial rejection threshold"), ("OSF-R-EXC6", "Exclusion thresholds")):
        assert REG[r84]["table"]["start_after"] == start
    assert "Trial rejection threshold" in ends and "Exclusion thresholds" in ends
    assert REG["OSF-M4b"]["table"]["end_before"].startswith("Artifact Gating:")
    assert REG["OSF-R-AG4"]["table"]["end_before"] == "Physiological Monitoring:" == REC["M4c-1"]["label"]
    assert REG["OSF-M7d"]["table"]["end_before"] == "Appendices"
    assert REG["OSF-M0a"]["rows"][0]["heading"] == "7. Protocols 0–7 (Full Specifications)"


def test_each_protocol_heading_opens_its_methods():
    heads = [(tid, r["id"], r["heading"]) for tid in IDS for r in REG[tid]["rows"] if re.match(r"Protocol \d \(", r["heading"])]
    assert [h[:10] for _, _, h in heads] == [f"Protocol {k}" for k in range(8)]
    for tid, rid, h in heads:
        assert tid[5] == h[9] and tid[6] == ("b" if h[9] == "0" else "a") and rid.endswith("-1"), (tid, h)


def test_body_family_ids_shapes_and_counts():
    assert [t for t in REG if t.startswith("OSF-B")] == BIDS
    for tid in BIDS:
        t = REG[tid]["table"]
        assert t["shape"] == "prose" and t["columns"] == COLS and t["source"] == "SRC-OSF"
        assert t["title"].startswith(f"Protocol {tid[5]} predictions, falsification criteria")
    assert sum(len(REG[t]["rows"]) for t in BIDS) == 422
    assert sum(1 for t in BIDS for r in REG[t]["rows"] if len(r["evidence"]) == 2) == 10


def joined(tid: str) -> str:
    """A register's records as one squashed string (with its row prefixes), as the verifier compares them."""
    t = REG[tid]["table"]
    pre = t.get("row_prefixes") or [""] * len(t["columns"])
    return squash("".join(p + r[c] for r in REG[tid]["rows"] for p, c in zip(pre, t["columns"])))


def test_section7_is_registered_without_a_gap():
    """In document order, each register ends exactly where the next begins: its end anchor opens the next register's
    first records and the next register's start anchor closes its last records; or both registers are anchored on one
    heading no record holds (the heading of a round-84 passage). The chain runs from the end of Table 19 to the
    Appendices, so with every register verified to reproduce its own segment, all of §7's text layer is registered."""
    order = S7["registers"]
    assert sorted(order) == sorted(IDS + BIDS + ["OSF-R-ADM1", "OSF-R-TRT1", "OSF-R-AG4", "OSF-R-ADM6", "OSF-R-EXC6"])
    assert [t for t in order if t.startswith("OSF-M")] == IDS and [t for t in order if t.startswith("OSF-B")] == BIDS
    assert REG[order[0]]["table"]["start_after"] == "floor and requires independent replication."     # Table 19's last words
    assert REG["OSF-T19"]["table"]["end_before"] == "7. Protocols 0–7 (Full Specifications)" == REG[order[0]]["rows"][0]["heading"]
    assert REG[order[-1]]["table"]["end_before"] == "Appendices"
    shared = 0
    for a, b in zip(order, order[1:]):
        ta, tb = REG[a]["table"], REG[b]["table"]
        assert ta["first_page"] <= tb["first_page"] and ta["last_page"] <= tb["last_page"], (a, b)
        if ta["end_before"] == tb["start_after"]:
            shared += 1                       # the gap is that heading, held by no record
            assert tb["id"].startswith(("OSF-R-ADM", "OSF-R-TRT", "OSF-R-EXC")), (a, b)
        else:
            assert joined(b).startswith(squash(ta["end_before"])), (a, b)
            assert joined(a).endswith(squash(tb["start_after"])), (a, b)
    assert shared == 4


def test_figure_captions_are_one_per_protocol_in_order():
    caps = [(t, r["text"]) for t in BIDS for r in REG[t]["rows"] if re.match(r"^Figure \d\.$", r["text"])]
    assert [c for _, c in caps] == [f"Figure {k}." for k in range(1, 9)]
    assert [t[5] for t, _ in caps] == [str(k) for k in range(8)]


def test_body_prediction_titles_are_the_table19_codes():
    """Each Pred code of Table 19 has its titled paragraph in the protocol bodies, once; the body orders Pred 1.F after
    1.E, where Table 19 lists it between 1.A and 1.B (test_prediction_protocols.py)."""
    titles = [re.match(r"^Pred (\d\.[A-Z]): ", r["text"]).group(1) for t in BIDS for r in REG[t]["rows"]
              if re.match(r"^Pred \d\.[A-Z]: ", r["text"]) and not r["text"].endswith(".")]
    t19 = [r["code"].replace("Pred ", "") for r in REG["OSF-T19"]["rows"]]
    assert sorted(titles) == sorted(t19) and len(titles) == len(set(titles)) == 40
    assert titles[titles.index("1.E") + 1] == "1.F" and t19[t19.index("1.A") + 1] == "1.F"


def test_general_family_ids_and_counts():
    assert GIDS == [f"OSF-G3{c}" for c in "abcdefghijklmno"] + ["OSF-G4a", "OSF-G4b", "OSF-GAa", "OSF-GAb", "OSF-GBa",
                                                                 "OSF-GCa", "OSF-G5a", "OSF-G6a", "OSF-GDa",
                                                                 "OSF-G0a", "OSF-G1a", "OSF-G2a"]
    for tid in GIDS:
        t = REG[tid]["table"]
        assert t["shape"] == "prose" and t["columns"] == COLS and t["source"] == "SRC-OSF"
    assert sum(len(REG[t]["rows"]) for t in GIDS) == 447 + 3 + 1 + 1 + 123 + 15 + 117   # round 86: G5a, G6a, GDa; G0a-G2a


def _last_row_anchor(g: dict) -> str:
    last = g["rows"][-1]
    ev = last["evidence"]
    cells = ev[-1]["cells"] if len(ev) == 2 else [last[c] for c in g["table"]["columns"]]
    return " ".join(c for c in cells if c)


@pytest.mark.parametrize("sid", ["OSF-S3-4", "OSF-S-APX-AC"])
def test_sections_3_4_and_appendices_are_registered_between_their_tables(sid):
    """Consecutive entries meet without a gap. A prose register ends at the caption of the table that follows; a
    registered table's start anchor is that caption, its end anchor opens the next prose register and the next
    register's start anchor is the table's last row. Since round 86 no table of §3, §4 or Appendices A-C is a gap."""
    order = SEC[sid]["registers"]
    unreg = [e for e in order if e.startswith("Table ")]
    assert unreg == []
    assert [e for e in order if e.startswith("OSF-T")] == ([f"OSF-T{k}" for k in range(3, 18)] if sid == "OSF-S3-4"
                                                           else ["OSF-T20", "OSF-T21", "OSF-T22"])
    get = lambda e: T15 if e == "OSF-T15" else REG[e]
    for a, b in zip(order, order[1:]):
        if b.startswith("Table "):
            assert get(a)["table"]["end_before"].startswith(b + ". "), (a, b)
            continue
        if a.startswith("Table "):
            assert get(b)["table"]["start_after"], (a, b)
            continue
        ta, tb = get(a)["table"], get(b)["table"]
        if a.startswith(("OSF-T", "OSF-R4")) and ta.get("shape") != "prose":           # a registered table
            assert joined(b).startswith(squash(ta["end_before"])), (a, b)
            assert tb["start_after"] == _last_row_anchor(get(a)), (a, b)
        elif tb["start_after"].startswith(ta["end_before"]):      # both anchored on the caption or heading of b
            assert b == "OSF-R432" or b.startswith("OSF-T"), (a, b)
        else:
            assert joined(b).startswith(squash(ta["end_before"])) and joined(a).endswith(squash(tb["start_after"])), (a, b)
    first, last = get(order[0])["table"], get(order[-1])["table"]
    if sid == "OSF-S3-4":
        assert REG["OSF-G3a"]["rows"][0]["heading"] == "3. Pre-Registration Structure and Project Plan"
        assert last["end_before"] == "5. Protocol Summary Table"
    else:
        assert REG["OSF-GAa"]["rows"][0]["heading"] == "Appendices"
        assert last["end_before"] == "Appendix D: Notation and Symbol Glossary"


def G(rid: str) -> str:
    r = next(r for t in GIDS for r in REG[t]["rows"] if r["id"] == rid)
    return (r["label"] + " " + r["text"]).strip()


def test_alpha_allocations_recompute():
    assert G("G4b-25") == "Protocol 1 (Cardiac-EEG): 4 primary predictions → α = 0.0125 (Pred 1.A, 1.B, 1.C, 1.D)."
    assert 0.05 / 4 == 0.0125
    assert "Bonferroni α = 0.0167 across the three primary models" in G("G4b-49") and round(0.05 / 3, 4) == 0.0167
    assert "Bonferroni-corrected at α = 0.0167" in G("G4b-52") and "three contrasts" in G("G4b-52")
    assert "(Bonferroni across Pred 4.A–4.C; §4.3.1)" in REG["OSF-T3"]["rows"][4]["power_basis"]
    assert "α = 0.0125 (Bonferroni-corrected across the four primary predictions)" in REG["OSF-T3"]["rows"][1]["power_basis"]
    assert "the registered final α = 0.048" in G("G4b-57") and "final α = 0.048 is unchanged" in G("G3b-12")


def test_discordance_scenarios_partition_the_plane():
    """Scenarios A-F as registered (§3.5.2) assign exactly one scenario to every (p < α, BF₁₀) pair."""
    want = {"G3l-8": "Scenario A: Confirmed. p < α and BF₁₀ ≥ 100.",
            "G3l-12": "Scenario B: Tentative confirmation. p < α and 3 ≤ BF₁₀ < 100.",
            "G3l-14": "Scenario C: Discordant (frequentist-positive, Bayesian-null). p < α and BF₁₀ < 3.",
            "G3l-19": "Scenario D: Bayesian positive (without frequentist significance). p ≥ α and BF₁₀ ≥ 100.",
            "G3l-23": "Scenario E: Bayesian falsification. p ≥ α and BF₀₁ ≥ 6.",
            "G3l-27": "Scenario F: Indeterminate. p ≥ α and 1/6 < BF₁₀ < 100 (i.e., neither BF₁₀ ≥ 100 nor BF₀₁ ≥ 6)."}
    for rid, text in want.items():
        assert G(rid) == text, rid
    rules = {"A": lambda s, b: s and b >= 100, "B": lambda s, b: s and 3 <= b < 100, "C": lambda s, b: s and b < 3,
             "D": lambda s, b: not s and b >= 100, "E": lambda s, b: not s and 1 / b >= 6,
             "F": lambda s, b: not s and 1 / 6 < b < 100}
    for sig in (True, False):
        for bf in [1e-3, 0.1, 1 / 6, 0.17, 0.5, 1, 2.99, 3, 10, 99.9, 100, 1e4]:
            assert sum(f(sig, bf) for f in rules.values()) == 1, (sig, bf)


def test_sequential_and_dsmb_figures():
    assert G("G3b-3") == "Data collection will pause for interim analysis after N = 30, N = 50 and N = 60 participants."
    assert "at an interim with N ≥ 48 (the minimum admissible final sample)" in G("G3b-4")
    assert "after 50% of patients (n = 40 of 80)" in G("G3b-10") and 0.5 * 80 == 40
    assert "after 50% of patients (n = 40)" in G("G3j-83")


def test_seed_manifest_and_spectral_resolution():
    seeds = dict(x.split("=") for x in re.search(r"tag v1\.1\.0\): (.*) \(32-bit\)", G("GCa-31")).group(1).split("; "))
    assert seeds == {f"P{k}": f"{k * 10101:05d}" for k in range(8)}
    assert "P2 = 20202 applies only to the human-IGT MCMC" in G("GCa-33")
    assert "window: 4 s Hann, 50% overlap; frequency resolution: 0.25 Hz" in G("GCa-3") and 1 / 4 == 0.25


# ------------------------------------------- sample sizes agree with Table 3 --
T3R = {r["id"]: r for r in REG["OSF-T3"]["rows"]}


def test_methods_sample_sizes_are_the_table3_figures():
    assert "N = 115 healthy adults; 90% power to detect r = 0.35 at α = 0.01, two-tailed; Fisher-z, n_required = 115" in T("M0c-7")
    assert "Enrollment targets N = 62 (minimum N = 48)" in T("M1c-19")
    assert "we adopt N = 36 as the required analyzable sample" in T("M3b-21") and "Enrollment targets N = 40" in T("M3b-22")
    assert "N = 64 enrolled / N = 55 analyzable, minimum N = 48" in T("M4b-8")
    assert T("M6b-4") == "Target N = 20; minimum N = 12."
    assert "target N = 20, minimum N = 12" in T("M6c-3")
    assert "N = 115" in T3R["T3-P0"]["n_target"] and "62" in T3R["T3-P1"]["n_target"]
    assert "N = 64 enrolled / N = 55 analyzable / N = 48 minimum" in T3R["T3-P4"]["n_target"]


# ------------------------------------------------ counts and totals recompute --
def test_protocol0_fisher_z_sample_size():
    assert P.fisher_n(0.35, 0.01, 0.90) == pytest.approx(114.4, abs=0.1) and math.ceil(P.fisher_n(0.35, 0.01, 0.90)) == 115


def test_protocol1_trial_counts():
    levels = re.search(r"\(([^)]*) × c₅₀\)", T("M1b-9")).group(1).split(", ")
    assert levels == ["0.50", "0.85", "0.95", "1.05", "1.15", "1.50"] and "≥ 60 trials per level, plus 25% blank catch trials" in T("M1b-9")
    assert "480 trials: the six contrast levels × 60 trials (360) plus 120 blank catch trials (25%)" in T("M1b-12")
    assert 6 * 60 == 360 and 360 + 120 == 480 and 120 / 480 == 0.25
    assert "≈ 240 trials (≈ 120 hits and 120 misses)" in T("M1b-13") and 4 * 60 == 240 and "all 360 signal trials" in T("M1b-13")
    assert "at the permitted 30% rejection they yield at most 336 usable trials" in T("M1b-14") and round(480 * 0.7) == 336
    assert "mini-block (40 trials each)" in T("M1b-22")
    assert "These 80 mini-block trials are additional to the 480 main trials and the 30-trial QUEST top-up, yielding 590" in T("M1b-23")
    assert 2 * 40 == 80 and 480 + 80 + 30 == 590


def test_protocol1_replication_pool_recomputes():
    """Σ(nᵢ − 3) ≥ 190 is the Fisher-z precision at which the 95% bound reaches R² = 0.02 (r = √0.02): 189.5. One
    sample of 62 bounds R² only at 0.062 (three times 0.02); the replication needs 134 (after 62) or 148 (after 48)."""
    assert "explaining < 2% of detection-threshold variance" in T("M1c-21") and "Σ(nᵢ − 3) ≥ 190" in T("M1c-21")
    z = P.nq(0.975)
    pool = (z / math.atanh(math.sqrt(0.02))) ** 2
    assert 189 < pool <= 190
    r2 = math.tanh(z / math.sqrt(62 - 3)) ** 2
    assert "bounds the 95% interval only at R² = 0.062, three times the falsification threshold" in T("M1c-22")
    assert round(r2, 3) == 0.062 and round(r2 / 0.02) == 3
    assert "N ≥ 134 if Protocol 1 completes at N = 62; N ≥ 148 if it stops early at N = 48" in T("M1c-23")
    for n1, n2 in ((62, 134), (48, 148)):
        assert (n1 - 3) + (n2 - 3) >= 190 > (n1 - 3) + (n2 - 1 - 3)


def test_protocol2_blocks():
    assert "five experimental blocks of 100 trials (500 trials total)" in T("M2b-29")
    sched = re.search(r"σ_env = \[([^\]]*)\]", T("M2b-29")).group(1).split(", ")
    assert len(sched) == 5 and 5 * 100 == 500
    assert "N = 1,000 independent seeds per condition (minimum admissible N = 500)" in T("M2b-31")


def test_protocol3_power_trials_and_duration():
    assert "d = 0.50, α = 0.05 (two-tailed), power = 0.80 yields N ≈ 34 analyzable" in T("M3b-21")
    below, at = P.one_sample(0.50, 33, 0.05), P.one_sample(0.50, 34, 0.05)
    assert below < 0.80 <= at
    assert "powered at ≈ 0.68 at N = 36" in T("M3b-25") and round(P.fisher_power(0.40, 36, 0.05), 2) == 0.68
    assert "a confirmatory correlational test at 90% power would require N ≈ 62" in T("M3b-25")
    assert math.ceil(P.fisher_n(0.40, 0.05, 0.90)) == 62
    assert "Each run comprises 100 trials (50 high-risk, 50 low-risk; half with the long foreperiod" in T("M3b-33")
    assert "two runs = 200 decision trials per participant, giving ≥ 25 high-risk long-foreperiod trials per run" in T("M3b-33")
    assert 2 * 100 == 200 and 50 // 2 == 25
    assert "2 runs × ≈ 26 min = ≈ 52 min" in T("M3b-39")


def test_protocol4_levels_are_one_geometric_step():
    assert "c₅₀ ± one geometric step (0.71, 1.0, 1.41 × c₅₀), ≥ 80 trials per level" in T("M4b-36")
    assert round(1 / math.sqrt(2), 2) == 0.71 and round(math.sqrt(2), 2) == 1.41
    assert "four sessions (fasted, fed, vigilance-depleted, rested)" in T("M4b-9")


def test_protocol5_trial_totals():
    assert "comprises 200 trials: 160 threshold visual detection trials and 40 heartbeat detection trials" in T("M5b-47")
    assert "75% of visual detection trials (n = 120) and withheld on 25% (n = 40)" in T("M5b-48")
    assert T("M5b-49") == "Total trials per participant across all sessions: 800."
    assert 160 + 40 == 200 and 0.75 * 160 == 120 and 160 - 120 == 40 and 4 * 200 == 800


def test_protocol6_trial_allocation_and_windows():
    t = T("M6b-14")
    assert "Across the 600 trials, 150 are catch (contrast 0), 150 suprathreshold (0.32) and 300 near-threshold" in t
    assert "(75 each)" in t and "each block of 75 contains 18–19 catch, 18–19 suprathreshold and 37–38 near-threshold" in t
    assert 150 + 150 + 300 == 600 and 300 / 4 == 75
    assert "eight blocks of 75 trials [four interoceptive-focus, four exteroceptive-focus]" in T("M6b-15") and 8 * 75 == 600
    assert math.floor(150 / 8) == 18 and math.ceil(150 / 8) == 19 and math.floor(300 / 8) == 37 and math.ceil(300 / 8) == 38
    assert "each attentional condition receives 300 trials" in t and 4 * 75 == 300
    assert "consecutive 50 ms windows spanning the −500 to 0 ms pre-stimulus epoch" in T("M6d-2")
    assert "(n = 10 windows per participant)" in T("M6d-8") and 500 / 50 == 10


def test_methods_rejection_values_are_the_series_values():
    """The 30% gate and the 150 µV / 200 µV split hold in the methods as in the round-84 rules."""
    assert "at the permitted 30% rejection" in T("M1b-14")
    assert "Online artifact monitor flagged for peak-to-peak amplitude > 200 µV" in T("M1c-28")
    pct = {m for r in REC.values() for m in re.findall(r"(\d+)% (?:trial )?rejection", r["text"])}
    assert pct == {"30"}


# ----------------------------------------------------------- planted faults --
def fake_source(tid: str, rows=None, extra: str = "") -> list[str]:
    """A text layer laid out like the register's pages, generated from its records (head and tail of a split row on
    consecutive pages)."""
    t = REG[tid]["table"]
    rows = REG[tid]["rows"] if rows is None else rows
    raw = [""] * 155
    for r in rows:
        ev = r["evidence"]
        if len(ev) == 1:
            raw[ev[0]["page"] - 1] += " " + " ".join(r[c] for c in COLS)
        else:
            for e in ev:
                raw[e["page"] - 1] += " " + " ".join(e["cells"])
    f, l = t["first_page"] - 1, t["last_page"] - 1
    raw[f] = "Preceding text. " + t["start_after"] + raw[f] + extra
    raw[l] += " " + t["end_before"] + " More."
    return raw


def run(tid, rows=None, raw=None):
    g = REG[tid]
    return verify_table(g["table"], g["rows"] if rows is None else rows, [], raw if raw is not None else fake_source(tid))


@pytest.mark.parametrize("tid", IDS)
def test_fake_source_verifies(tid):
    res = run(tid)
    assert res["table"]["status"] == "verified", res["table"]["problems"]
    assert all(v["status"] == "verified" for v in res["rows"].values())


def test_planted_number_change_fails():
    rows = copy.deepcopy(REG["OSF-M5b"]["rows"])
    k = next(i for i, r in enumerate(rows) if r["id"] == "M5b-49")
    rows[k]["text"] = rows[k]["text"].replace("800", "900")
    res = run("OSF-M5b", rows=rows, raw=fake_source("OSF-M5b"))
    assert res["rows"]["M5b-49"]["detail"] == "row not on page 116" and res["table"]["status"] == "failed"


def test_planted_dropped_sentence_fails():
    rows = [r for r in REG["OSF-M1b"]["rows"] if r["id"] != "M1b-14"]
    res = run("OSF-M1b", rows=rows, raw=fake_source("OSF-M1b"))
    assert any(p.startswith("page 90: registered rows do not reproduce") for p in res["table"]["problems"])


def test_planted_unregistered_sentence_fails():
    res = run("OSF-M6c", raw=fake_source("OSF-M6c", extra=" Patients with fewer than 8 contacts are replaced."))
    assert res["table"]["status"] == "failed"


def test_planted_split_row_edit_fails():
    rid = next(r["id"] for r in REG["OSF-M1b"]["rows"] if len(r["evidence"]) == 2)
    rows = copy.deepcopy(REG["OSF-M1b"]["rows"])
    r = next(x for x in rows if x["id"] == rid)
    r["text"] = r["text"].replace("R + 250 ms", "R + 200 ms")
    assert "text: head + tail != cell" in run("OSF-M1b", rows=rows)["rows"][rid]["detail"]


def test_planted_missing_bullet_marker_fails():
    rid = next(r["id"] for r in REG["OSF-M2b"]["rows"] if r["marker"] == "●")
    rows = copy.deepcopy(REG["OSF-M2b"]["rows"])
    next(x for x in rows if x["id"] == rid)["marker"] = ""
    res = run("OSF-M2b", rows=rows, raw=fake_source("OSF-M2b"))
    assert any(p.startswith(f"page {REC[rid]['evidence'][0]['page']}: registered rows do not reproduce")
               for p in res["table"]["problems"])


def test_planted_relabelled_heading_fails():
    rows = copy.deepcopy(REG["OSF-M7b"]["rows"])
    h = next(x for x in rows if x["heading"] == "Patient Populations")
    h["heading"] = "Patient Groups"
    assert run("OSF-M7b", rows=rows, raw=fake_source("OSF-M7b"))["table"]["status"] == "failed"


# ------------------------------------------------------------ v1.2 draft --
def _draft_section() -> str:
    d = REG["OSF-M0a"]["table"]["draft"]
    f = registry.ROOT / d["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    lines = f.read_text(encoding="utf-8").split("\n")
    i, j = lines.index(d["section"]), lines.index(d["until"])
    body = "\n".join("●" + line[2:] if line.startswith("* ") else re.sub(r"^#{1,6} ", "", line) for line in lines[i:j])
    return squash(MD_ESCAPE.sub(r"\1", body.replace("\\:", ":")).replace("**", ""))


@pytest.mark.parametrize("sid", ["OSF-S3-4", "OSF-S-APX-AC"])
def test_v12_draft_sections_3_4_and_appendices_hold_every_prose_register_in_order(sid):
    first = REG[next(e for e in SEC[sid]["registers"] if e.startswith("OSF-G"))]["table"]["draft"]
    f = registry.ROOT / first["file"]
    if not f.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    lines = f.read_text(encoding="utf-8").split("\n")
    i, j = lines.index(first["section"]), lines.index(first["until"])
    body = "\n".join("●" + line[2:] if line.startswith("* ") else re.sub(r"^#{1,6} ", "", line) for line in lines[i:j])
    body = re.sub(r"\[([^\]]*)\]\((?:[^()]|\([^)]*\))*\)", r"\1", body)
    sec, at = squash(MD_ESCAPE.sub(r"\1", body.replace("\\:", ":")).replace("**", "")), 0
    for tid in [e for e in SEC[sid]["registers"] if e.startswith("OSF-G")]:
        want = "".join(squash("".join(r[c] for c in COLS)) for r in apply_errata(tid, REG[tid]["rows"]))
        k = sec.find(want, at)
        assert k >= 0, tid
        at = k + len(want)


def test_v12_draft_section7_holds_every_register_in_order_with_the_errata():
    sec, at = _draft_section(), 0
    for tid in [t for t in S7["registers"] if t.startswith(("OSF-M", "OSF-B"))]:
        rows = apply_errata(tid, REG[tid]["rows"])
        want = squash("".join(r[c] for r in rows for c in COLS))
        k = sec.find(want, at)
        assert k >= 0, tid
        at = k + len(want)


def test_v12_draft_carries_the_f44_erratum_in_the_protocol4_design():
    sec = _draft_section()
    assert squash("accounting for ≈ 14% attrition") in sec and squash("accounting for 15% attrition") not in sec
