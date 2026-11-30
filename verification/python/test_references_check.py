"""Round 91: the locked OSF record's reference list against APGI-References.bib (references_check.py)."""
import json
import os
from pathlib import Path

import pytest

import references_check as RC
import registry

CORPUS = Path(os.environ.get("APGI_CORPUS", r"C:\Claude\Projects\Neuro-Brain\Neuro-Input"))
BIB = Path(os.environ.get("APGI_BIB", r"C:\Claude\Projects\Neuro-Brain\APGI-References.bib"))


@pytest.fixture(scope="module")
def report():
    return json.loads(RC.REPORT.read_text(encoding="utf-8"))


def test_report_reads_the_pinned_record(report):
    src = {s["id"]: s for s in registry.load("source-manifest.json")["sources"]}[RC.SOURCE]
    assert report["source_sha256"] == src["sha256"]
    assert report["source_pages"] == [148, 155]


def test_every_record_reference_is_in_the_bib(report):
    """All entries of the record's reference list are in the bib, and no matched pair disagrees on its DOI."""
    assert report["record_entries"] == len(report["record"]) == len(report["matches"])
    assert report["missing_from_bib"] == []
    assert report["doi_conflicts"] == []
    assert len({m["bib"] for m in report["matches"]}) == len(report["matches"])   # one bib entry per reference


def test_doc_matches_report(report):
    assert RC.DOC.read_text(encoding="utf-8") == RC.render(report)


def test_report_is_current():
    """Recomputed from the corpus and the bib when both are present (the author's PC); skipped elsewhere."""
    if not (CORPUS.is_dir() and BIB.is_file()):
        pytest.skip("corpus or bib not present; the committed report stands")
    r = RC.build([CORPUS], BIB)
    assert json.loads(RC.REPORT.read_text(encoding="utf-8")) == json.loads(json.dumps(r, ensure_ascii=False))


def test_parsers():
    assert RC.norm_doi("https://doi.org/10.1073/PNAS.1915629117.") == "10.1073/pnas.1915629117"
    b = RC.bib_entries("@article{x2020,\n  author = {Al, E. and Villringer, A.},\n  year = {2020},\n"
                       "  doi = {10.1/ABC},\n  title = {{Heart}}\n}\n")
    assert b[0]["first_author"] == "Al" and b[0]["year"] == "2020" and b[0]["doi"] == "10.1/abc"
    rec = [{"page": 1, "first_author": "Al", "year": "2020", "doi": "10.1/xyz", "text": "Al, E. (2020). Heart."}]
    m = RC.match(rec, b)
    assert len(m["doi_conflicts"]) == 1 and m["missing"] == []
