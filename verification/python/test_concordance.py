"""TC-26 (sixth slice, round 83): OSF Appendix E, the hypothesis <-> prediction-code concordance.

specification/hypotheses.json `registers` holds Appendix E of the locked pre-registration SRC-OSF (v1.1, Amendment 1),
pp. 147-148: a bulleted list of 15 items "● H<n> ↔ <target>", one record per item, H number and target verbatim. The
register uses two options of extract_sources.verify_table: `row_prefixes` (the literal "●" and "↔" around the cells)
and `header_repeats` false (the lead-in sentence opens the list on its first page only). extract_sources.py --corpus
verifies every item against the sha256-pinned PDF and that the items reproduce the list on both pages.

These tests check the committed report; that codes are the target text read literally; that every code is
registered in Table 15; that the concordance agrees with the Pred-ID cells of Tables 12 and 13 except where the
locked record itself disagrees (H5: Appendix E omits 3.C; acknowledged in KC-OSF-TIER-H5); that the tables the items
name hold those H numbers; that every number an item states is stated by its matching rows; that the two verify_table
options catch planted faults; and, where the untracked draft exists, that the v1.2 draft's list equals the record.
"""
from __future__ import annotations

import copy
import json
import re

import pytest

import check_consistency as CC
import registry
from extract_sources import MD_ESCAPE, register_hash, verify_table

H = registry.load("hypotheses.json")
REG = {g["table"]["id"]: g for g in H["registers"]}
AE = REG["OSF-AE"]
TABLE, ROWS, COLS = AE["table"], AE["rows"], AE["table"]["columns"]
BY_H = {r["h"]: r for r in ROWS}
T12 = {r["h"]: r for r in REG["OSF-T12"]["rows"]}
T13 = {r["h"]: r for r in REG["OSF-T13"]["rows"]}
T15 = {c: p for p in H["predictions"] for c in p["codes"]}
T19 = {r["code"].removeprefix("Pred "): r for r in REG["OSF-T19"]["rows"]}
REPORT = registry.ROOT / "verification" / "reports" / "extraction.json"

# Codes read by hand from each item of the locked PDF (pp. 147-148); the oracle for codes.
CODES = {"H1": ["1.C"], "H2": ["0.A", "0.B", "0.C"], "H3": ["1.E"], "H4": ["1.F"], "H5": ["3.A", "3.B", "3.D"],
         "H6": ["4.A"], "H7": [], "H8": ["MS-H1"], "H9": ["MS-H2"], "H10": [], "H11": ["5.B"],
         "H12": ["6.A", "6.B", "6.C"], "H13": [], "H14": ["7.A", "7.G"], "H15": []}
# Where Appendix E and the Table 12/13 Pred-ID cell name different codes for the same H (locked record, author item).
MISMATCH = {"H5": {"only_in_table": ["3.C"], "only_in_appendix": []}}


def test_appendix_e_is_verified_against_the_locked_record():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    got = rep["hypotheses"]["registers"]["OSF-AE"]
    assert got["table"]["status"] == "verified", got["table"]["problems"]
    assert got["table"]["rows"] == 15 and got["table"]["pages"] == [147, 148]
    assert set(got["rows"]) == {r["id"] for r in ROWS}
    for r in ROWS:
        e = got["rows"][r["id"]]
        assert e["status"] == "verified", (r["id"], e["detail"])
        assert e["record_hash"] == register_hash(r, COLS), f"{r['id']} changed since extraction"
    assert CC.hypothesis_check() == []


def test_items_are_h1_to_h15_in_order_on_their_pages():
    assert [r["h"] for r in ROWS] == [f"H{k}" for k in range(1, 16)]
    assert [r["id"] for r in ROWS] == [f"AE-{r['h']}" for r in ROWS]
    assert [r["evidence"][0]["page"] for r in ROWS] == [147, 147] + [148] * 13
    assert all(len(r["evidence"]) == 1 for r in ROWS)
    assert all(r["record_status"] in CC.RECORD_STATUSES and r["owner"] and "approval_date" in r for r in ROWS)


def test_codes_are_the_target_text_read_literally():
    for r in ROWS:
        assert r["codes"] == CODES[r["h"]], r["id"]
        t = r["target"]
        for c in r["codes"]:
            listed = re.search(rf"(?:Pred |, |\+ ){re.escape(c)}\b", t) or t.startswith(c)
            ranged = re.search(rf"Pred {c[0]}\.([A-Z])–{c[0]}\.([A-Z])", t)
            assert listed or (ranged and ranged.group(1) <= c[2] <= ranged.group(2)), (r["id"], c)
        named = set(re.findall(r"\b[0-7]\.[A-Z]\b|MS-H\d", t))
        assert named <= set(r["codes"]), (r["id"], named - set(r["codes"]))


def test_every_code_is_registered_in_table15():
    assert all(c in T15 for r in ROWS for c in r["codes"])


def test_concordance_agrees_with_tables_12_and_13_except_the_acknowledged_h5():
    """Tables 12 and 13 partition H1-H15; Appendix E maps each H to the same codes as its Pred-ID cell, except H5,
    where the locked record disagrees with itself (Table 12: 'Pred 3.A–3.D'; Appendix E: '3.A, 3.B, 3.D').
    KC-OSF-TIER-H5 records it; the author decision (2026-11-27) corrects the crosswalk to 3.A–3.D in Amendment 2."""
    assert set(T12) | set(T13) == set(BY_H) and not set(T12) & set(T13)
    found = {}
    for h, r in BY_H.items():
        src = (T12.get(h) or T13[h])["codes"]
        if src != r["codes"]:
            found[h] = {"only_in_table": [c for c in src if c not in r["codes"]],
                        "only_in_appendix": [c for c in r["codes"] if c not in src]}
    assert found == MISMATCH
    kc = {k["id"]: k for k in registry.load("known-conflicts.json")["conflicts"]}["KC-OSF-TIER-H5"]
    assert kc["status"] == "open"
    assert f"H5 ↔ {BY_H['H5']['target'].split(' (')[0]}" in kc["note"]
    assert "crosswalk is corrected to H5 ↔ Pred 3.A–3.D" in kc["decision"]


def test_tables_named_by_the_items_hold_those_h_numbers():
    named = {r["h"]: re.findall(r"\bTable (1[23])\b", r["target"]) for r in ROWS}
    assert {h: v for h, v in named.items() if v} == {"H7": ["13"], "H10": ["13"], "H12": ["12"], "H15": ["13"]}
    for h, v in named.items():
        for t in v:
            assert h in (T12 if t == "12" else T13), h


def test_items_without_a_code_match_their_table_cells():
    assert BY_H["H7"]["target"].startswith("Bridge-T1 (κ") and T13["H7"]["pred_id"].startswith("Bridge-T1 (κ)")
    assert BY_H["H10"]["target"].startswith("τ-ordering at levels ℓ ≥ 2")
    assert "τ ordering" in T13["H10"]["pred_id"] and "at levels ℓ ≥ 2" in T13["H10"]["hypothesis"]
    assert BY_H["H13"]["target"].startswith("Math Spec §3") and T12["H13"]["pred_id"].startswith("Math Spec §3")
    assert "α⁺/α⁻ ≠ 1" in BY_H["H13"]["target"] and T12["H13"]["hypothesis"] == "Valence asymmetry α⁺/α⁻ ≠ 1"
    assert BY_H["H15"]["target"].startswith("no prediction code") and T13["H15"]["pred_id"] == "n/a"


NUM = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)*(?!\w)")
REFS = re.compile(r"\b(?:[0-7]\.[A-Z]|MS-H\d|H\d+|Table 1\d|Protocol \d|Amendment \d|§\s*\d+)\b")


def cells(d: dict) -> str:
    skip = {"id", "codes", "evidence", "verification", "record_status", "owner", "approval_date", "severity_tier", "label"}
    return " ".join(v for k, v in d.items() if k not in skip and isinstance(v, str))


def test_every_number_an_item_states_is_stated_by_its_rows():
    """Each number in an item (α_psy ≥ 10, ΔR² ≥ 0.05, ≥ 12 additional participants, 3-month CRS-R, ℓ ≥ 2, …),
    references aside, also occurs in the item's Table 12/13 row or in the Table 15 and Table 19 rows of its codes."""
    missing = {}
    for h, r in BY_H.items():
        have = " ".join([cells(T12.get(h) or T13[h])] + [cells(T15[c]) for c in r["codes"]]
                        + [cells(T19[c]) for c in r["codes"] if c in T19])
        m = set(NUM.findall(REFS.sub("", r["target"]))) - set(NUM.findall(have))
        if m:
            missing[h] = sorted(m)
    assert missing == {}


# ----------------------------------------------------------- planted faults --
def fake_source(rows: list[dict], marks=("●", "↔")) -> list[str]:
    """A text layer laid out like pp. 147-148 of the pinned PDF, generated from the given items."""
    def item(r):
        return f"{marks[0]} {r['h']} {marks[1]} {r['target']}"
    p147 = " ".join([TABLE["start_after"], TABLE["header"]] + [item(r) for r in rows if r["evidence"][0]["page"] == 147])
    p148 = " ".join([item(r) for r in rows if r["evidence"][0]["page"] == 148] + ["References Al, E."])
    raw = [""] * 155
    raw[146], raw[147] = p147, p148
    return raw


def run(table=TABLE, rows=ROWS, raw=None):
    return verify_table(table, rows, [], raw if raw is not None else fake_source(ROWS))


def test_fake_source_verifies():
    res = run()
    assert res["table"]["status"] == "verified", res["table"]["problems"]
    assert all(v["status"] == "verified" for v in res["rows"].values())


def test_planted_number_change_fails():
    rows = copy.deepcopy(ROWS)
    rows[13]["target"] = rows[13]["target"].replace("≥ 0.05", "≥ 0.06")
    res = run(rows=rows)
    assert res["rows"]["AE-H14"]["detail"] == "row not on page 148"
    assert res["table"]["status"] == "failed"


def test_planted_dropped_item_fails():
    res = run(rows=[r for r in ROWS if r["h"] != "H9"])
    assert any(p.startswith("page 148: registered rows do not reproduce") for p in res["table"]["problems"])


def test_planted_swapped_items_fail():
    rows = copy.deepcopy(ROWS)
    rows[4], rows[5] = rows[5], rows[4]
    res = run(rows=rows)
    assert any(p.startswith("page 148: registered rows do not reproduce") for p in res["table"]["problems"])


def test_planted_missing_arrow_fails():
    raw = fake_source(ROWS)
    raw[147] = raw[147].replace("H11 ↔", "H11 =", 1)
    res = run(raw=raw)
    assert res["rows"]["AE-H11"]["detail"] == "row not on page 148"


def test_header_on_later_pages_is_required_unless_declared():
    t = dict(TABLE, header_repeats=True)
    assert "column header not at the start of the table on page 148" in run(table=t)["table"]["problems"]


def test_split_items_are_refused():
    rows = copy.deepcopy(ROWS)
    rows[2]["evidence"] = [{"source": "SRC-OSF", "page": 147, "cells": ["H3", ""]},
                           {"source": "SRC-OSF", "page": 148, "cells": ["", rows[2]["target"]]}]
    assert run(rows=rows)["rows"]["AE-H3"]["detail"] == "a split row is not supported in a register with row_prefixes"


def test_v12_draft_appendix_e_equals_the_locked_record():
    g = TABLE["draft"]
    draft = registry.ROOT / g["file"]
    if not draft.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    lines = draft.read_text(encoding="utf-8").split("\n")
    got = []
    for line in lines[lines.index(g["list_heading"]) + 1:]:
        if line.startswith("#") and got:
            break
        m = re.match(r"^\* (H\d+) ↔ (.*)$", line.rstrip())
        if m:
            got.append([m.group(1), MD_ESCAPE.sub(r"\1", m.group(2))])
    assert got == [[r[c] for c in COLS] for r in ROWS]
