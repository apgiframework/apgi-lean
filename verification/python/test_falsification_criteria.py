"""TC-26 (fourth slice, round 81): OSF Table 17, falsification criteria by epistemic tier and severity.

specification/hypotheses.json `registers` holds Table 17 of the locked pre-registration SRC-OSF (v1.1, Amendment 1),
one record per row (11 claims), cells verbatim. Four rows are split by page breaks (pp. 59/60, 60/61, 61/62, 63/64)
and are registered as head and tail cells. extract_sources.py --corpus verifies every cell against the sha256-pinned
PDF and that the rows reproduce the table on all six pages. These tests check the committed report, the split rows,
the cross-references to the other registered tables, and the v1.2 draft's copy (local).
"""
from __future__ import annotations

import json
import re

import pytest

import check_consistency as CC
import registry
from extract_sources import apply_errata, draft_table_rows, register_hash, squash

H = registry.load("hypotheses.json")
REG = {g["table"]["id"]: g for g in H["registers"]}
T17 = REG["OSF-T17"]
COLS = T17["table"]["columns"]
REPORT = registry.ROOT / "verification" / "reports" / "extraction.json"


def test_table17_is_verified_against_the_locked_record():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    got = rep["hypotheses"]["registers"]["OSF-T17"]
    assert got["table"]["status"] == "verified", got["table"]["problems"]
    assert got["table"]["rows"] == 11 and got["table"]["pages"] == [59, 64]
    assert set(got["rows"]) == {r["id"] for r in T17["rows"]}
    for r in T17["rows"]:
        e = got["rows"][r["id"]]
        assert e["status"] == "verified", (r["id"], e["detail"])
        assert e["record_hash"] == register_hash(r, COLS), f"{r['id']} changed since extraction"
    assert CC.hypothesis_check() == []


def test_split_rows_join_to_the_full_cells():
    split = [r for r in T17["rows"] if len(r["evidence"]) == 2]
    assert [[e["page"] for e in r["evidence"]] for r in split] == [[59, 60], [60, 61], [61, 62], [63, 64]]
    for r in split:
        head, tail = (e["cells"] for e in r["evidence"])
        for c, h, t in zip(COLS, head, tail):
            assert squash(h + t) == squash(r[c]), (r["id"], c)


def test_cross_references_name_registered_items():
    """Every 'Pred n.X' and 'F2' / 'F_res' a Table 17 cross-reference names is registered in Table 15 or Table 16."""
    codes = {c for p in H["predictions"] for c in p["codes"]}
    falsifiers = {r["falsifier_id"] for r in REG["OSF-T16"]["rows"]}
    pred = re.compile(r"Pred (\d)\.([A-Z])(?:[–-]\d?\.?([A-Z]))?")
    for r in T17["rows"]:
        for m in pred.finditer(r["osf_crossref"]):
            first, last = m.group(2), m.group(3) or m.group(2)
            for k in range(ord(first), ord(last) + 1):
                assert f"{m.group(1)}.{chr(k)}" in codes, (r["id"], m.group(0))
        for f in re.findall(r"\bF(?:2|_res)\b", r["osf_crossref"] + r["claim"]):
            assert f in falsifiers, (r["id"], f)


def test_severity_b_rows_are_the_conditional_commitments():
    """Read literally from the tier / severity cell: the two Severity-B rows are w_res and the κ bridge."""
    b = [r["id"] for r in T17["rows"] if "Severity B" in r["tier_severity"]]
    assert b == ["T17-w-res", "T17-kappa"]


def test_v12_draft_table17_equals_the_locked_record():
    g = T17["table"]["draft"]
    draft = registry.ROOT / g["file"]
    if not draft.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    got = [r for r in draft_table_rows(draft, g["table_heading"]) if r[0] != "Claim"]
    assert got == [[r[c] for c in COLS] for r in apply_errata("OSF-T17", T17["rows"]) if "note" not in r]   # A2-E18, A2-E33/34


PRED = re.compile(r"Pred (\d)\.([A-Z])(?:[–-]\d?\.?([A-Z]))?|(MS-H\d)")


def _codes(cell: str) -> list[str]:
    out = []
    for m in PRED.finditer(cell):
        if m.group(4):
            out.append(m.group(4))
            continue
        out += [f"{m.group(1)}.{chr(k)}" for k in range(ord(m.group(2)), ord(m.group(3) or m.group(2)) + 1)]
    return out


def test_crossref_codes_are_table15_codes():
    codes = {c for p in H["predictions"] for c in p["codes"]}
    for r in T17["rows"]:
        assert set(_codes(r["osf_crossref"])) <= codes, r["id"]


def test_severity_discordance_with_table15_is_the_recorded_set():
    """F38 (round 81, author item): Table 17's row-level severity read literally against Table 15's per-code tier.
    Two rows disagree: the ignition row (Severity A) cites Pred 6.A-6.C (Table 15: B), and the interoceptive-
    precision row (Severity A) cites Pred 1.F (Table 15: B; KC-OSF-TIER-1F, author decision: B governs). Any
    further discordance, or a change to these, fails here."""
    tier = {c: p["severity_tier"] for p in H["predictions"] for c in p["codes"]}
    found = set()
    for r in T17["rows"]:
        m = re.search(r"Severity ([AB])", r["tier_severity"])
        for c in _codes(r["osf_crossref"]):
            if m and tier.get(c) and tier[c] != m.group(1):
                found.add((r["id"], c))
    assert found == {("T17-ignition", "6.A"), ("T17-ignition", "6.B"), ("T17-ignition", "6.C"),
                     ("T17-intero-precision", "1.F")}
