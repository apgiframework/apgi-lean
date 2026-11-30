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
    """Round 91 found F57-F60; round 92 answered them with Amendment 2 errata, so none is open."""
    rep = X.build()
    assert rep["findings"] == []
    assert rep["resolved_findings"] == {"F57": ["A2-E42"], "F58": ["A2-E43"], "F59": ["A2-E44", "A2-E45"],
                                        "F60": [f"A2-E{i}" for i in range(46, 52)]}


def test_round91_findings_reappear_without_the_round92_errata():
    """Removing A2-E42 ... A2-E51 brings back the four round-91 disagreements (the errata, not a parser change,
    closed them)."""
    import registry
    h = registry.load("hypotheses.json")
    keep = [e for e in h["errata"] if int(e["id"].split("E")[1]) <= 41]
    regs = {r["table"]["id"]: {"table": r["table"], "rows": [dict(x) for x in r["rows"]]} for r in h["registers"]}
    for e in keep:
        if e.get("row") and e.get("column"):
            (r,) = [x for x in regs[e["register"]]["rows"] if x["id"] == e["row"]]
            r[e["column"]] = r[e["column"]].replace(e["registered"], e["corrected"], 1)
    keys = {f["key"] for f in X.flags(X.collect(regs))}
    assert {"4.A|falsify|δηₚ²", "5.C|confirm|η²", "6.A|confirm|p", "7.G|confirm|δr²"} <= keys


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
