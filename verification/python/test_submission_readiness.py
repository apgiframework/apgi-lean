"""Round 93: v1.2 submission readiness (submission_readiness.py)."""
import json

import pytest

import registry
import submission_readiness as S


def test_report_is_current():
    rep = S.build()
    if not rep["drafts_present"]:
        pytest.skip("v1.2 drafts not present (untracked; local check)")
    assert json.loads(S.REPORT.read_text(encoding="utf-8")) == json.loads(json.dumps(rep, ensure_ascii=False))
    assert S.DOC.read_text(encoding="utf-8") == S.render(rep)


def test_every_deposit_file_is_classified_once():
    sums = {line.split()[-1].lstrip("*") for line in S.ROOT.joinpath(
        "verification", "data", "zenodo-v1.1-SHA256SUMS.txt").read_text(encoding="utf-8").splitlines() if line.strip()}
    files = [f["deposit_file"] for f in S.build()["files"]]
    assert len(files) == len(set(files)) == 20
    assert set(files) <= sums


def test_verdict_never_claims_ready_while_a_release_gate_is_open():
    rep = S.build()
    open_gates = [b["id"] for b in registry.load("blockers.json")["blockers"]
                  if b["id"] in S.RELEASE_GATES and not b["status"].startswith("Closed")]
    assert rep["open_release_gates"] == sorted(open_gates)
    if open_gates:
        assert rep["verdict"].startswith("not ready to submit")
    assert "submitted" not in S.render(rep).lower()


def test_locked_record_keeps_its_version_line():
    osf = next(f for f in S.build()["files"] if f["deposit_file"] == "APGI-OSF-Preregistration.pdf")
    assert osf["version_rule"].startswith("stays 1.1")
    assert osf["state"].startswith("locked record")


def test_amendment2_files_are_never_content_ready():
    """While B-14 is open; its closure (2026-12-28) removes the wording step."""
    draft = {"version": "1.2", "marks": {}}
    for dep in sorted(S.AMENDMENT2 - S.LOCKED):
        assert any("B-14" in t for t in S.classify(dep, draft, 0, b14_closed=False)[1]), dep
        assert not any("B-14" in t for t in S.classify(dep, draft, 0, b14_closed=True)[1]), dep
    if "B-14" not in S.build()["open_release_gates"]:
        return
    for f in S.build()["files"]:
        if f["deposit_file"] in S.AMENDMENT2 - S.LOCKED:
            assert f["state"] != "content-ready (release steps remain)", f["deposit_file"]


@pytest.mark.parametrize("text,want", [
    ("Version 1.1 · October 22, 2026 · License", "1.1"),
    ("Version: 1.2 (working draft, unreleased) License", "1.2"),
    ("| **version** | APGI v1.2 |", "1.2"),
    ("no line here", None),
])
def test_version_line(text, want):
    assert S.version_line(text)["version"] == want


def test_marks_ignore_base64_images_and_find_real_marks():
    img = "![](data:image/png;base64,AAAATODOBBBB+/=)"
    assert S.marks(img) == {}
    assert S.marks("see Fig. ?? and TODO: fix") == {"TODO/TBD/FIXME": 1, "??": 1}
    assert S.marks("Error! Reference source not found.") == {"Word reference error": 1}


def test_marks_find_fill_in_placeholders_but_not_math_brackets():
    """Round 102: ⟨A2-DOI⟩ and ⟨A2-FILED⟩ stay in the Advances and Protocols drafts until the filing."""
    assert S.marks("Amendment 2 (filed ⟨A2-FILED⟩; https://doi.org/⟨A2-DOI⟩)") == {"⟨…⟩ placeholder": 2}
    assert S.marks("⟨f′(x)⟩ and ⟨x⟩ and ⟨ξ(t)ξ(t′)⟩ and ⟨Cₜ⟩ and ⟨V_info,t⟩") == {}


def test_classify_rules():
    clean = {"marks": {}}
    assert S.classify("APGI-Glossary.pdf", clean, 0)[0] == "content-ready (release steps remain)"
    assert S.classify("APGI-Glossary.pdf", clean, 2)[0] == "draft, work remaining"
    assert S.classify("APGI-Glossary.pdf", {"marks": {"??": 1}}, 0)[0] == "draft, work remaining"
    assert S.classify("APGI-Paper1-Thresholds.pdf", clean, 0)[0] == "draft, work remaining"
    assert S.classify("APGI-Advances.pdf", None, 0)[0] == "not drafted"
    assert S.classify("README.txt", None, 0)[0] == "generated at the release"
    assert S.classify("APGI-Paper1-Thresholds.pdf", clean, 0, b14_closed=True)[0] == "content-ready (release steps remain)"
    assert S.classify("APGI-Paper1-Thresholds.pdf", {"marks": {"⟨…⟩ placeholder": 1}}, 0,
                      b14_closed=True)[0] == "draft, work remaining"
    rf = {"marks": {"⟨…⟩ placeholder": 3}, "release_file": True}
    state, todo = S.classify("README.txt", rf, 0)
    assert state == "generated at the release (draft present)"
    assert any(t.startswith("fill-in marks") for t in todo)


def test_every_draft_outside_the_deposit_has_a_disposition():
    """Round 94: the author decided that APGI-Specifications stays internal; the SSOT ships as a rendered PDF."""
    r = json.loads(S.REPORT.read_text(encoding="utf-8"))
    got = {x["draft"]: x["disposition"] for x in r["drafts_not_in_deposit"]}
    assert set(got) == set(S.NOT_IN_DEPOSIT)
    assert got["APGI-Specifications.md"].startswith("internal working document, not deposited")
    assert "undecided (author)" not in got.values()
