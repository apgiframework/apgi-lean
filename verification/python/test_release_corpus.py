"""Round 80: the v1.1 -> v1.2 release corpus (release_corpus.py). Deposit inventory, source pins against the
Zenodo v1.1 manifest, the TC-21 corpus scan of the v1.2 drafts with the cited-mention rule, and the SSOT export
check that catches a stale PDF rendering of an older draft."""
from __future__ import annotations

import copy
import json

import pytest

import registry
import release_corpus as R

REPORT = json.loads(R.REPORT.read_text(encoding="utf-8"))


def test_deposit_manifest_is_the_v11_release():
    sums = R.deposit()
    assert len(sums) == 20
    assert {"APGI-OSF-Preregistration.pdf", "APGI-Notation-Appendix.pdf", "APGI-Protocols-JSON.zip",
            "README.txt", "CHANGELOG.txt"} <= set(sums)
    assert "APGI-Single-Source-of-Truth.pdf" not in sums   # the SSOT was never part of the v1.1 deposit
    assert REPORT["sums_sha256"] == R.sha256(R.SUMS)
    rel = registry.load("source-manifest.json")["prior_release"]
    assert rel["sha256sums_sha256"] == R.sha256(R.SUMS)
    assert (rel["doi"], rel["concept_doi"]) == ("10.5281/zenodo.23551315", "10.5281/zenodo.21632263")   # F33


def test_v12_deposit_manifest_is_the_pinned_release():
    sums = R.deposit_v12()
    assert len(sums) == 22 and "APGI-Single-Source-of-Truth.pdf" in sums
    rel = registry.load("source-manifest.json")["release"]
    assert rel["sha256sums_sha256"] == R.sha256(R.SUMS_V12)
    assert (rel["doi"], rel["concept_doi"]) == ("10.5281/zenodo.25024109", "10.5281/zenodo.21632263")


def test_published_source_pins_are_deposit_files():
    """Runs in CI: every PDF source pin is a v1.2 deposit file (task 25)."""
    assert R.pin_problems(registry.load("source-manifest.json"), R.deposit_v12()) == []
    by_sha = {v: k for k, v in R.deposit_v12().items()}
    pins = {s["id"]: by_sha.get(s.get("sha256")) for s in registry.load("source-manifest.json")["sources"]}
    assert pins["SRC-OSF"] == "APGI-OSF-Preregistration.pdf"
    assert pins["SRC-NOTATION"] == "APGI-Notation-Appendix.pdf"
    assert pins["SRC-PRED-REG"] == "APGI-Protocols.pdf"
    assert pins["SRC-SSOT-V12D"] == "APGI-Single-Source-of-Truth.pdf"


def test_pin_check_catches_an_undeclared_foreign_pin():
    m = {"sources": [{"id": "SRC-X", "kind": "pdf", "sha256": "0" * 64}]}
    assert R.pin_problems(m, R.deposit_v12())
    m["sources"][0]["deposit"] = "v1.0 file"
    assert R.pin_problems(m, R.deposit_v12()) == []
    m["sources"][0]["sha256"] = R.deposit_v12()["APGI-Glossary.pdf"]   # a note on a real deposit pin is an error
    assert R.pin_problems(m, R.deposit_v12())


@pytest.mark.parametrize("text, pid, cited", [
    ("The cusp sign is +θ̃·x (corpus pattern KC-CUSP-SIGN flags −θ·x).", "KC-CUSP-SIGN", True),
    ("κ is a molecule count per bit, never mol ATP/bit (KC-KAPPA-UNITS)", "KC-KAPPA-UNITS", True),
    ("The cusp term −θ·x appears here, see KC-KAPPA-UNITS.", "KC-CUSP-SIGN", False),   # another pattern's ID
    ("−θ·x" + " filler" * 40 + " KC-CUSP-SIGN", "KC-CUSP-SIGN", False),               # ID too far away
])
def test_cited_mention_rule(text, pid, cited):
    import re
    p = next(q for q in R.X.active_patterns() if q["id"] == pid)
    m = re.search(p["pattern"], text)
    assert R.is_cited(text, m.start(), m.end(), pid) is cited


def test_uncited_defect_is_reported(tmp_path):
    f = tmp_path / "draft.md"
    f.write_text("γ_NE couples NE to the threshold; default > 0. The Landauer value 2.87 × 10⁻²¹ J "
                 "is flagged by corpus pattern KC-LANDAUER-287.\n", encoding="utf-8")
    s = R.summarise(R.scan_file(f))
    assert s["uncited_by_pattern"] == {"KC-GAMMA-NE-SIGN": 1} and s["cited"] == 1


def test_html_indices_are_scanned(tmp_path):
    """Round 90: a pandoc-converted .docx writes W<sub>in</sub>·u(t); the scan must see the retired input form."""
    f = tmp_path / "draft.md"
    f.write_text("τ<sub>eff</sub>(t)·dx/dt = −x + tanh(W<sub>res</sub>·x + g<sub>Π</sub>(t)·W<sub>in</sub>·u(t))\n",
                 encoding="utf-8")
    assert R.summarise(R.scan_file(f))["uncited_by_pattern"] == {"KC-U-INPUT": 1}
    g = tmp_path / "fixed.md"
    g.write_text("tanh(W<sub>res</sub>·x + g<sub>Π</sub>(t)·W<sub>in</sub>·z<sub>t</sub>)\n", encoding="utf-8")
    assert R.summarise(R.scan_file(g))["uncited"] == 0
    assert R.unmarkup("plain W_in·z") == "plain W_in·z"


def test_report_is_current():
    if not R.DRAFTS.exists():
        pytest.skip("v1.2 drafts not present (untracked); the committed report stands")
    built = R.build(None)
    committed = copy.deepcopy(REPORT)
    for row in committed["files"]:       # the v1.1 scan needs the deposit folder; compare the draft side only
        row.pop("v11_scan", None)
    assert committed == json.loads(json.dumps(built)), "run release_corpus.py --zenodo DIR --write"


def test_report_counts():
    """Runs in CI: the committed report's own arithmetic."""
    rows = [r for r in REPORT["files"] if r.get("v12_scan")] + REPORT["drafts_not_in_deposit"]
    assert REPORT["v12_uncited_hits"] == sum(r["v12_scan"]["uncited"] for r in rows)
    assert REPORT["with_v12_draft"] == sum(1 for r in REPORT["files"] if r["v12_draft"])
    assert REPORT["patterns"] == sorted(p["id"] for p in R.X.active_patterns())


def test_export_check_flags_a_stale_rendering(tmp_path):
    index = json.loads(R.INDEX.read_text(encoding="utf-8"))
    spec = registry.load("parameters.json")["spec_version"]
    body = " ".join(f"{n} {s['title']}" for n, s in index["sections"].items()) + " " + " ".join(index["eq_order"])
    good = tmp_path / "good.md"
    good.write_text(f"SSOT draft sha256 {index['ssot_sha256']} · Registry version apgi-lean specification {spec} · "
                    + body, encoding="utf-8")
    assert R.check_export(good, index, spec) == []
    other = tmp_path / "other.md"   # same version and headings, another draft (a sentence edit such as D14)
    other.write_text(f"SSOT draft sha256 {'0' * 64} · Registry version apgi-lean specification {spec} · " + body,
                     encoding="utf-8")
    assert [p for p in R.check_export(other, index, spec) if "rendered from draft" in p]
    bare = tmp_path / "bare.md"
    bare.write_text(f"Registry version apgi-lean specification {spec} · " + body, encoding="utf-8")
    assert [p for p in R.check_export(bare, index, spec) if "cannot tell which draft" in p]
    old = tmp_path / "old.md"   # the 0.3.1 export found in the v1.1 deposit folder on 2026-11-28 (F30)
    old.write_text("Registry version apgi-lean specification 0.3.1 · " + body.replace("Gate records", ""), encoding="utf-8")
    pr = R.check_export(old, index, spec)
    assert any("0.3.1" in p for p in pr) and any("section titles missing" in p for p in pr)


def test_export_of_a_missing_file_fails(tmp_path, monkeypatch, capsys):
    """A renamed or moved export is reported, not a traceback (seen 2026-11-28 after the v1.2 rename)."""
    monkeypatch.setattr("sys.argv", ["release_corpus.py", "--export", str(tmp_path / "nope.pdf")])
    assert R.main() == 1
    assert "file not found" in capsys.readouterr().out


def test_xlsx_cells_are_scanned(tmp_path):
    """Supplementary Materials ship as .xlsx; inline and shared strings are scanned (round 80: sheet
    P2-Parameter-Estimation states the retired loop-gain form)."""
    import zipfile
    f = tmp_path / "s.xlsx"
    with zipfile.ZipFile(f, "w") as z:
        z.writestr("xl/worksheets/sheet1.xml",
                   '<c t="inlineStr"><is><t>stability condition (γ_ψ² &lt; 1/(C_down·C_up))</t></is></c>')
        z.writestr("xl/styles.xml", "<x>λ_θ</x>")   # not a text part
    assert R.summarise(R.scan_file(f))["uncited_by_pattern"] == {"KC-LOOPGAIN-NO-TAU": 1}


def test_same_format_draft_of_a_non_pdf_deposit_file(tmp_path, monkeypatch):
    """Round 81: an edited .xlsx counts as the v1.2 draft of the .xlsx deposit file; a PDF never does, and a .md
    draft takes precedence."""
    monkeypatch.setattr(R, "DRAFTS", tmp_path)
    assert R.draft_for("APGI-Supplementary-Materials.xlsx").name == "APGI-Supplementary-Materials.md"
    (tmp_path / "APGI-Supplementary-Materials.xlsx").write_bytes(b"x")
    assert R.draft_for("APGI-Supplementary-Materials.xlsx").name == "APGI-Supplementary-Materials.xlsx"
    (tmp_path / "APGI-Supplementary-Materials.md").write_text("x", encoding="utf-8")
    assert R.draft_for("APGI-Supplementary-Materials.xlsx").suffix == ".md"
    (tmp_path / "APGI-Glossary.pdf").write_bytes(b"%PDF")
    assert not R.draft_for("APGI-Glossary.pdf").exists()
