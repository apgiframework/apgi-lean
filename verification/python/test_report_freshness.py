"""The committed proof-status report must describe the current registry and Lean sources.

`make_report.py` regenerates verification/reports/{proof-status.json, verification-report.md}
in CI on every run; the committed copies are a snapshot for readers of the repository. These
tests fail when the snapshot falls behind: a different registry or Spec.lean hash, a theorem
added or removed, or a claim whose status changed. Regenerate with

    python verification/python/make_report.py --junit verification/reports/junit.xml --lean-ok
"""
import json
import re

import check_consistency as CC
import registry

REPORTS = registry.ROOT / "verification" / "reports"
STATUS = json.loads((REPORTS / "proof-status.json").read_text(encoding="utf-8"))
MD = (REPORTS / "verification-report.md").read_text(encoding="utf-8")
REGEN = "stale: run make_report.py (see module docstring)"


def _spec_hash() -> str:
    text = (registry.ROOT / "Apgi" / "Spec.lean").read_text(encoding="utf-8")
    return re.search(r'def specHash : String := "([0-9a-f]+)"', text).group(1)


def test_proof_status_hashes_are_current():
    assert STATUS["registry_hash"] == registry.registry_hash(), REGEN
    assert STATUS["spec_lean_hash"] == _spec_hash(), REGEN


def test_proof_status_theorems_are_current():
    assert sorted(t["name"] for t in STATUS["theorems"]) == sorted(CC.lean_theorems()), REGEN
    assert all(t["audited"] for t in STATUS["theorems"])


def test_proof_status_claims_are_current():
    C = {c["id"]: c["status"] for c in registry.load("epistemic-claims.json")["claims"]}
    assert {c["id"]: c["status"] for c in STATUS["claims"]} == C, REGEN


def test_markdown_report_matches_proof_status():
    assert STATUS["registry_hash"][:12] in MD, REGEN
    assert STATUS["generated"] in MD, REGEN


def test_release_manifest_is_current():
    """release-manifest.json pins the SHA-256 of every registry file and Lean module."""
    import make_release_manifest as RM
    m = json.loads((REPORTS / "release-manifest.json").read_text(encoding="utf-8"))
    assert m["registry_hash"] == registry.registry_hash(), "stale: run make_release_manifest.py"
    for rel, h in m["files"].items():
        assert RM.sha(registry.ROOT / rel) == h, f"{rel}: stale, run make_release_manifest.py"
    lean = {p.relative_to(registry.ROOT).as_posix() for p in (registry.ROOT / "Apgi").glob("*.lean")}
    assert lean <= set(m["files"]), "a Lean module is missing from the manifest"
