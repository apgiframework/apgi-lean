"""Round 80: the 17-step execution table of the Mathematical Specification (v1.2 draft §13, Table 3) against the
15-step canonical pipeline of SSOT §10, which apgi_ref.core_step and Apgi.pipeStep implement.

The two documents count differently. Math Spec Table 3 has 17 rows: its minimal single-scale loop is steps 1-4 and
6-16 (15 steps) plus two optional extensions (5, somatic marker; 17, reservoir readout). SSOT §10 has 15 rows: it
merges the somatic marker and β_DA into its step 5, ignition into steps 8 (B_t) and 9 (B(t)), the threshold step
into step 10, and statistics with predictions into step 14, and adds acquisition (1), the refractory update (11,
"adds the refractory step") and logging (15). The crosswalk in equations.json (EQ-PIPE-1) records the mapping;
these tests check that it is total, order-preserving and, where the drafts exist, that its titles are the drafts'
own row titles. A "17-step" order that differs from Table 3 (the proposed-SSOT order, CL-33) stays rejected.
"""
from __future__ import annotations

import pytest

import registry
from extract_sources import draft_table_rows

EQ = {e["id"]: e for e in registry.load("equations.json")["equations"]}
X = EQ["EQ-PIPE-1"]["crosswalk"]
MS = X["mathspec_table3"]
SS = X["ssot_section10"]
ROOT = registry.ROOT


def test_crosswalk_is_total():
    assert [r["step"] for r in MS] == list(range(1, 18))
    assert [r["step"] for r in SS] == list(range(1, 16))
    hit = {t for r in MS for t in r["ssot_steps"]}
    only = {r["step"] for r in SS if r.get("ssot_only")}
    assert hit | only == set(range(1, 16)) and not hit & only


def test_minimal_loop_is_fifteen_steps():
    """Math Spec §13: 'Steps 1-4 and 6-16 constitute the minimal single-scale loop'; 5 and 17 are extensions."""
    ext = [r["step"] for r in MS if r.get("extension")]
    assert ext == [5, 17]
    assert [r["step"] for r in MS if not r.get("extension")] == [1, 2, 3, 4, *range(6, 17)]


def test_crosswalk_preserves_order():
    """Core steps map monotonically: the Math Spec order and the SSOT order are the same order."""
    core = [r for r in MS if r["ssot_steps"]]
    for a, b in zip(core, core[1:]):
        assert max(a["ssot_steps"]) <= min(b["ssot_steps"]), (a["step"], b["step"])
    assert MS[16]["ssot_steps"] == [] and MS[16]["replaces"] == [7, 14]


def test_ignition_reads_existing_state_before_accumulation():
    """The causal lag of CL-33 in both numberings: ignition before the threshold step, reset and accumulation."""
    s = {r["title"]: r["ssot_steps"] for r in MS}
    assert max(s["Ignition decision"]) < min(s["Allostatic update"]) < min(s["Post-ignition reset"]) \
        < min(s["Leaky accumulation"]) < min(s["Running statistics"])


@pytest.mark.parametrize("which, file, heading, n", [
    ("mathspec_table3", "docs/apgi-v-1-2/APGI-Mathematical-Specifications.md",
     "**Table 3\\. Canonical execution order for one timestep**", 17),
    ("ssot_section10", "docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md", "# **10. Canonical computational pipeline**", 15),
])
def test_titles_are_the_drafts_row_titles(which, file, heading, n):
    path = ROOT / file
    if not path.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    rows = [r for r in draft_table_rows(path, heading) if r[0] != "Step"]
    assert len(rows) == n
    assert [(int(r[0]), r[1]) for r in rows] == [(r["step"], r["title"]) for r in X[which]]


# --- Round 81: Dynamical Formulation §19 Table 3 (multi-scale), aligned to SSOT §10 by author decision -----------
DF = X["dynform_table3"]
DF_FILE = ROOT / "docs" / "apgi-v-1-2" / "APGI-Dynamical-Formulation.md"
CITE = __import__("re").compile(r"SSOT (?:§10, )?Steps? (\d+)(?:–(\d+))?")


def test_dynform_crosswalk_is_total_and_ordered():
    """19 rows; the core rows cover SSOT steps 1-14 in order; extensions map to no SSOT step; only logging is absent."""
    assert [r["step"] for r in DF] == list(range(1, 20))
    core = [r for r in DF if r["ssot_steps"]]
    assert all(not r.get("extension") for r in core) and all(r.get("extension") for r in DF if not r["ssot_steps"])
    for a, b in zip(core, core[1:]):
        assert max(a["ssot_steps"]) <= min(b["ssot_steps"]), (a["step"], b["step"])
    hit = {t for r in core for t in r["ssot_steps"]}
    assert hit | set(X["dynform_not_represented"]) == set(range(1, 16)) and not hit & set(X["dynform_not_represented"])


def test_dynform_statistics_and_predictions_follow_the_decision():
    """The three ordering defects of the round-80 update plan, in the crosswalk: Π before the statistics update,
    the ignition decision before the threshold step, reset, leak and statistics, and the reservoir advanced last."""
    pos = {r["starts"].split()[0]: r["step"] for r in DF}
    s = {r["step"]: r for r in DF}
    prec, stats = pos["Precision"], pos["Running"]
    ign, leak, reset = pos["Sample"], pos["Leaky"], s[14]["step"]
    assert prec < ign < reset < leak < stats < pos["Top-down"] < pos["Reservoir"] == 19
    assert s[13]["starts"] == "Refractory update" and s[13]["ssot_steps"] == [11]


def _df_rows():
    if not DF_FILE.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    rows = [r for r in draft_table_rows(DF_FILE, "**Table 3\\. Steps**") if r[0] != "Step"]
    assert len(rows) == 19
    return rows


def test_dynform_rows_cite_their_ssot_steps():
    """Each draft row starts with the crosswalk's text and cites exactly the SSOT steps the crosswalk maps it to."""
    for (num, op), r in zip(_df_rows(), DF):
        assert int(num) == r["step"] and op.startswith(r["starts"]), (num, op[:60])
        cited = set()
        for m in CITE.finditer(op):
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            cited |= set(range(a, b + 1))
        assert cited == set(r["ssot_steps"]), (r["step"], sorted(cited), r["ssot_steps"])
