"""TC-26 (fifth slice, round 82): OSF Table 19, prediction protocols.

specification/hypotheses.json `registers` holds Table 19 of the locked pre-registration SRC-OSF (v1.1, Amendment 1),
one record per row (40 prediction codes, Pred 0.A to 7.G), cells verbatim. The Protocol cell is filled only in each
protocol's first row, as in the source. Nine rows are split by page breaks and are registered as head and tail
cells. extract_sources.py --corpus verifies every cell against the sha256-pinned PDF and that the rows reproduce the
table on all thirteen pages (pp. 72-84). These tests check the committed report, the split rows, the agreement with
the Master Prediction Register (Table 15) on codes and protocols, the thresholds Table 15 states and Table 19 does
not (F39), and the v1.2 draft's copy (local).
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
T19 = REG["OSF-T19"]
COLS = T19["table"]["columns"]
ROWS = T19["rows"]
REPORT = registry.ROOT / "verification" / "reports" / "extraction.json"
T15 = {c: p for p in H["predictions"] for c in p["codes"]}


def code(r: dict) -> str:
    return r["code"].removeprefix("Pred ")


def test_table19_is_verified_against_the_locked_record():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    got = rep["hypotheses"]["registers"]["OSF-T19"]
    assert got["table"]["status"] == "verified", got["table"]["problems"]
    assert got["table"]["rows"] == 40 and got["table"]["pages"] == [72, 84]
    assert set(got["rows"]) == {r["id"] for r in ROWS}
    for r in ROWS:
        e = got["rows"][r["id"]]
        assert e["status"] == "verified", (r["id"], e["detail"])
        assert e["record_hash"] == register_hash(r, COLS), f"{r['id']} changed since extraction"
    assert CC.hypothesis_check() == []


def test_split_rows_join_to_the_full_cells():
    split = [(code(r), [e["page"] for e in r["evidence"]]) for r in ROWS if len(r["evidence"]) == 2]
    assert split == [("1.D", [73, 74]), ("3.C", [75, 76]), ("4.B", [76, 77]), ("5.E", [78, 79]),
                     ("6.B", [79, 80]), ("7.B", [80, 81]), ("7.D", [81, 82]), ("7.F", [82, 83]), ("7.G", [83, 84])]
    for r in ROWS:
        if len(r["evidence"]) == 2:
            head, tail = (e["cells"] for e in r["evidence"])
            for c, h, t in zip(COLS, head, tail):
                assert squash(h + t) == squash(r[c]), (r["id"], c)


def test_ids_follow_from_the_code_cell():
    assert [r["id"] for r in ROWS] == ["T19-" + code(r) for r in ROWS]
    assert all(re.fullmatch(r"Pred [0-7]\.[A-G]", r["code"]) for r in ROWS)
    assert len({r["id"] for r in ROWS}) == 40


def test_codes_are_exactly_the_table15_protocol_codes():
    """Table 19 registers every Table 15 code except the two multi-scale hypotheses, each once."""
    assert sorted(code(r) for r in ROWS) == sorted(c for c in T15 if not c.startswith("MS-"))


def test_protocol_cell_names_the_protocol_of_the_code():
    """The Protocol cell is filled exactly in each protocol's first row; read downwards, it names the protocol whose
    number the code carries, and that is the protocol Table 15 gives the same code."""
    current = None
    for r in ROWS:
        n = code(r)[0]
        if r["protocol"]:
            assert current is None or n != current[0], f"{r['id']}: protocol cell repeated"
            current = (n, r["protocol"])
        assert current and current[0] == n and current[1].startswith(f"Protocol {n} ("), r["id"]
        assert T15[code(r)]["protocol"] == current[1], r["id"]
    assert sum(1 for r in ROWS if r["protocol"]) == 8


def test_pred_1f_is_listed_between_1a_and_1b():
    """Read literally: the source lists Pred 1.F second in Protocol 1. Recorded so a reordering is noticed."""
    assert [code(r) for r in ROWS if code(r)[0] == "1"] == ["1.A", "1.F", "1.B", "1.C", "1.D", "1.E"]


NUM = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)*(?!\w)")


def test_table15_numbers_missing_from_table19_are_the_recorded_set():
    """F39 (round 82, author item): numbers in a Table 15 classification standard that no Table 19 row of the same
    codes states. Where both tables state a statistic they agree (0.A r > 0.35, 0.B ≥ 15%, 0.C r > 0.30, 4.B
    ≥ 1.5 µV, 5.A 15-25%); the record states no precedence between the two tables. Any further omission, or a
    change to these, fails here."""
    by_code = {code(r): r for r in ROWS}
    found = set()
    for p in H["predictions"]:
        cs = [c for c in p["codes"] if c in by_code]
        if not cs:
            continue
        have = set()
        for c in cs:
            have |= set(NUM.findall(" ".join(by_code[c][k] for k in ("claim", "confirming", "falsifying"))))
        found |= {(p["id"], x) for x in set(NUM.findall(p["classification_standard"])) - have}
    assert found == {("T15-0-A-0-C", "2"), ("T15-2-C", "0.3"), ("T15-2-D", "0.01"), ("T15-2-D", "10,000"),
                     ("T15-3-A", "0.02"), ("T15-3-C", "0.20"), ("T15-4-A-4-C", "100")}


def test_v12_draft_table19_equals_the_locked_record():
    g = T19["table"]["draft"]
    draft = registry.ROOT / g["file"]
    if not draft.exists():
        pytest.skip("v1.2 draft not present (untracked; local check)")
    got = [r for r in draft_table_rows(draft, g["table_heading"]) if r[1] != "Code"]
    assert got == [[r[c] for c in COLS] for r in apply_errata("OSF-T19", ROWS) if "note" not in r]   # Amendment 2 errata (round 87)
