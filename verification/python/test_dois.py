"""B-18: the committed DOI report (check_dois.py) shows every DOI of the bibliography and of the v1.2
drafts resolving and matching its entry, the hand-judged exceptions stated, and Naccache et al. (2025) added.
The report is regenerated only where the bibliography, the drafts and the network are available."""
import json

import check_dois as D
import registry

REPORT = registry.ROOT / "verification" / "reports" / "doi-check.json"
R = json.loads(REPORT.read_text(encoding="utf-8"))


def test_no_unresolved_or_unexplained_doi():
    bad = {d: r for d, r in R["dois"].items() if r["verdict"] not in ("verified", "accepted", "draft_only")}
    assert bad == {}, sorted(bad)


def test_every_bib_doi_was_checked():
    bib = [d for d, r in R["dois"].items() if r["bib_key"]]
    assert R["bib"]["entries_with_doi"] >= len(set(bib)) >= 495
    assert all(R["dois"][d]["resolver"] in ("crossref", "datacite") for d in bib)


def test_exceptions_are_exactly_the_stated_ones():
    acc = {d for d, r in R["dois"].items() if r["verdict"] == "accepted"}
    only = {d for d, r in R["dois"].items() if r["verdict"] == "draft_only"}
    assert acc == set(D.ACCEPTED) and only == set(D.DRAFT_ONLY)
    assert set(R["missing_from_bib"]) == only


def test_naccache_2025_is_in_the_bibliography():
    r = R["dois"]["10.1093/nc/niaf037"]
    assert r["verdict"] == "verified" and r["bib_key"] == "naccache2025gnw"
    assert r["resolver_first_author"] == "Naccache" and 2025 in r["resolver_years"]
