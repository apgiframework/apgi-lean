"""Round 91: OSF Tables 5–11 and 19 against Tables 12 and 17, numbers per code (osf_crosscheck.py)."""
import json

import osf_crosscheck as X


def test_report_is_current():
    """The committed JSON report and docs/osf-table-crosscheck.md were made from the current registers."""
    rep = X.build()
    assert json.loads(X.REPORT.read_text(encoding="utf-8")) == json.loads(json.dumps(rep, ensure_ascii=False))
    assert X.DOC.read_text(encoding="utf-8") == X.render(rep)


def test_every_flag_is_reviewed():
    """A register cell that raises a new numeric disagreement fails here until its disposition is written."""
    rep = X.build()
    assert rep["unreviewed"] == []
    assert rep["stale_dispositions"] == []


def test_findings_are_listed():
    assert X.build()["findings"] == ["F57", "F58", "F59", "F60"]


def test_errata_are_applied_before_comparison():
    """Pred 5.B (Table 9, row T9-2): A2-E16 replaces 'Either reduction < 10%'; the corrected text is compared."""
    regs, applied = X.corrected_registers()
    assert "A2-E16" in applied
    (row,) = [r for r in regs["OSF-T9"]["rows"] if r["id"] == "T9-2"]
    assert "Either reduction < 10%" not in row["falsified_if"]


def test_codes_parser():
    assert X.codes_of("Pred 0.A–0.C") == ["0.A", "0.B", "0.C"]
    assert X.codes_of("Pred 6.A + 6.B + 6.C") == ["6.A", "6.B", "6.C"]
    assert X.codes_of("Pred 3.A, 3.B; Protocol 3") == ["3.A", "3.B"]
    assert X.codes_of("Framework paper §4.6") == []


def test_criteria_parser():
    assert ("η²", "≥", 0.1, "") in X.criteria("η² ≥ 0.10")
    assert ("r", ">", 0.35, "") in X.criteria("r(HEP, interoceptive d′) > 0.35, p < 0.01")


def test_seeded_disagreement_is_flagged():
    """A planted change of one confirming bound in Table 19 raises an unreviewed flag."""
    regs, _ = X.corrected_registers()
    (row,) = [r for r in regs["OSF-T19"]["rows"] if r["id"] == "T19-1.C"]
    row["confirming"] = row["confirming"].replace("β_std ≥ 0.30", "β_std ≥ 0.25")
    keys = {f["key"] for f in X.flags(X.collect(regs)) if not f["disposition"]}
    assert "1.C|confirm|β_std" in keys
