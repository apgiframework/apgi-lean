"""TC-26 (third slice, round 80): OSF Table 16, the framework-level falsifiers adjudicated across protocols.

specification/hypotheses.json `registers` holds Table 16 of the locked pre-registration SRC-OSF (v1.1, Amendment 1),
one record per row (F1, F2, F_res), cells verbatim. The F_res row is split by the page break between pp. 58 and 59
and is registered as head and tail cells. extract_sources.py --corpus verifies every cell against the sha256-pinned
PDF and that the rows reproduce the table on both pages. These tests check the committed report, the literal ID
reading, the v1.2 draft's copy (local) and the SSOT's condensation in SSOT §21.2 (local).
"""
from __future__ import annotations

import json
import re

import pytest

import check_consistency as CC
import registry
from extract_sources import draft_table_rows, register_hash, squash

H = registry.load("hypotheses.json")
T16 = next(g for g in H["registers"] if g["table"]["id"] == "OSF-T16")
COLS = T16["table"]["columns"]
REPORT = registry.ROOT / "verification" / "reports" / "extraction.json"
SSOT = registry.ROOT / "docs" / "apgi-v-1-2" / "APGI-Single-Source-of-Truth.md"


def test_table16_is_verified_against_the_locked_record():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    got = rep["hypotheses"]["registers"]["OSF-T16"]
    assert got["table"]["status"] == "verified", got["table"]["problems"]
    assert got["table"]["rows"] == 3
    assert set(got["rows"]) == {r["id"] for r in T16["rows"]}
    for r in T16["rows"]:
        e = got["rows"][r["id"]]
        assert e["status"] == "verified", (r["id"], e["detail"])
        assert e["record_hash"] == register_hash(r, COLS), f"{r['id']} changed since extraction"
    assert CC.hypothesis_check() == []


def test_ids_are_the_id_cells_in_table_order():
    assert [r["falsifier_id"] for r in T16["rows"]] == ["F1", "F2", "F_res"]
    assert [r["id"] for r in T16["rows"]] == ["T16-F1", "T16-F2", "T16-F-res"]
    assert all(r["record_status"] == "Registered" and r["owner"] for r in T16["rows"])


def test_split_row_joins_to_the_full_cells():
    r = T16["rows"][2]
    head, tail = (e["cells"] for e in r["evidence"])
    assert [e["page"] for e in r["evidence"]] == [58, 59]
    for c, h, t in zip(COLS, head, tail):
        assert squash(h + t) == squash(r[c])


def test_f2_states_the_registered_bic_rule():
    """F2 fires on ΔBIC = BIC_best alternative − BIC_APGI ≤ 0 (no lower BIC for APGI), not on a ΔBIC ≥ 10 margin."""
    t = T16["rows"][1]["trigger"]
    assert "ΔBIC = BIC_best alternative − BIC_APGI ≤ 0" in t and "≥ 10" not in t


def test_v12_draft_table16_equals_the_locked_record():
    g = T16["table"]["draft"]
    draft = registry.ROOT / g["file"]
    if not draft.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    got = [r for r in draft_table_rows(draft, g["table_heading"]) if r[0] != "ID"]
    assert got == [[r[c] for c in COLS] for r in T16["rows"]]


def test_ssot_condensed_table16_agrees_with_the_locked_record():
    """SSOT §21.2 condenses Table 16: same IDs in the same order, and every number it states is in the locked row."""
    if not SSOT.exists():
        pytest.skip("SSOT draft not present (untracked; local check)")
    got = [r for r in draft_table_rows(SSOT, "## **21.2 Framework-level falsifiers") if r[0] != "ID"]
    assert [r[0] for r in got] == [r["falsifier_id"] for r in T16["rows"]]
    num = re.compile(r"\d+(?:\.\d+)?")
    for s, r in zip(got, T16["rows"]):
        assert set(num.findall(" ".join(s[1:]))) <= set(num.findall(" ".join(r[c] for c in COLS))), r["id"]
