"""B-16 tasks 23 and 25 (release_repin.py), applied to the published v1.2 deposit on 2026-12-28."""
import json

import registry
import release_corpus as C
import release_repin as R

P = {p["id"]: p for p in registry.load("parameters.json")["parameters"]}


def test_report_is_current():
    """Runs in CI: the record is built from the registry and the committed deposit manifest alone."""
    rep = R.build()
    assert json.loads(R.REPORT.read_text(encoding="utf-8")) == json.loads(json.dumps(rep, ensure_ascii=False))
    assert R.DOC.read_text(encoding="utf-8") == R.render(rep)


def test_every_document_pin_is_a_v12_deposit_file_and_names_it():
    rep = R.build()
    assert rep["pins_open"] == []
    assert {x["source"] for x in rep["pins"]} == {
        "SRC-NOTATION", "SRC-MATHSPEC", "SRC-DYN", "SRC-OSF", "SRC-PRED-REG", "SRC-ADVANCES", "SRC-PAPER1",
        "SRC-MATHSPEC-V12D", "SRC-SSOT-V12D"}
    assert all("Version 1.0" not in x["file"] for x in rep["pins"])


def test_replaced_pins_are_recorded():
    """Task 23 still holds for the record: each replaced deposit pin equals its v1.1 deposit file byte for byte.
    The locked OSF record is the one pin that v1.2 does not change."""
    v11 = C.deposit()
    for s in registry.load("source-manifest.json")["sources"]:
        prev = s.get("previous", {})
        if prev.get("corpus_file"):
            assert v11[prev["file"]] == prev["sha256"] != s["sha256"], s["id"]
    osf = next(x for x in R.build()["pins"] if x["source"] == "SRC-OSF")
    assert osf["previous_sha256"] is None and osf["sha256"] == v11["APGI-OSF-Preregistration.pdf"]


def test_rows_split_as_the_registry_says():
    """All 44 planned rows have one outcome, and the registry's evidence agrees with it."""
    assert len(R.RE_SOURCED) + len(R.KEPT) == 44 and not set(R.RE_SOURCED) & set(R.KEPT)
    for i in R.RE_SOURCED:
        srcs = {e["source"] for e in P[i]["evidence"]}
        assert srcs <= {"SRC-NOTATION", "SRC-MATHSPEC"} and P[i]["source"] in srcs, i
    ssot_only = {i for i, p in P.items() if {e.get("source") for e in p.get("evidence", [])} == {R.SSOT}}
    assert ssot_only == set(R.KEPT)


def test_release_diff_flags_a_changed_or_missing_file(tmp_path):
    (tmp_path / "APGI-Notation-Appendix.pdf").write_bytes(b"x")
    lines = R.release_diff(tmp_path)
    assert any(x.startswith("REPIN   SRC-NOTATION:") for x in lines)
    assert any(x.startswith("MISSING SRC-OSF:") for x in lines)
