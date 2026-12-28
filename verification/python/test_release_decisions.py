"""Round 102b: release decisions recorded for v1.2 (F62 code citation; F65 is in test_conflicts.py)."""
import json

import registry

MANIFEST = registry.ROOT / "verification" / "reports" / "release-manifest.json"


def test_f62_code_citations_name_one_tag_per_repository():
    rel = json.loads(MANIFEST.read_text(encoding="utf-8"))["release"]
    cites = {c["repository"]: c for c in rel["code_citations"]}
    assert set(cites) == {"apgiframework/apgi-implementation", "apgiframework/apgi-lean", "apgiframework/apgi-framework"}
    assert cites["apgiframework/apgi-implementation"]["tag"] == cites["apgiframework/apgi-lean"]["tag"] == "v1.2.0"
    assert cites["apgiframework/apgi-framework"]["tag"] == "v1.1.0"
    pin = registry.load("known-conflicts.json")["production"]["commit"]
    assert cites["apgiframework/apgi-implementation"]["commit"] == pin
    assert "apgi-validation is not cited" in rel["code_citation_rule"]


def test_b14_filing_record_is_in_the_manifest():
    """SSOT v1.2 p. 78: B-14 closes with the filing record and its source digest in the release manifest."""
    a = json.loads(MANIFEST.read_text(encoding="utf-8"))["osf_amendment_2"]
    assert a["doi"] == "10.17605/OSF.IO/YK29G" and a["filed"] == "2026-12-09"
    assert len(a["sha256"]) == 64 and "was not captured" in a["limitation"]
    assert [e["id"] for e in registry.load("hypotheses.json")["errata"]] == [f"A2-E{i}" for i in range(1, 54)]


def test_b11_release_tag_is_recorded():
    """The manifest names one tag commit, and B-11's gate record cites it."""
    rel = json.loads(MANIFEST.read_text(encoding="utf-8"))["release"]
    cite = next(c for c in rel["code_citations"] if c["repository"] == "apgiframework/apgi-lean")
    b11 = next(b for b in registry.load("blockers.json")["blockers"] if b["id"] == "B-11")
    assert rel["tag"] == cite["tag"] and rel["tag_commit"] == cite["commit"]
    assert rel["tag_commit"].startswith(b11["gate"]["commit"])
