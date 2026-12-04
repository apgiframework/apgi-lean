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
