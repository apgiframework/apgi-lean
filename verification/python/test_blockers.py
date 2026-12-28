"""SSOT §30.1 and §32 (D12): the release-blocker register and its gate records.

Every closed blocker names closure artifacts that exist (a registry file or record, a test, a Lean
theorem, a CI workflow or run) and a gate record (decision owner, date, decision). An independent reviewer
is recorded only once one has signed (B-17). make_ssot_tables.py generates both SSOT tables from
specification/blockers.json (TC-21 checks they are current)."""
import re

import check_consistency as CC
import registry

B = registry.load("blockers.json")["blockers"]
THMS = CC.lean_theorems()


def test_eighteen_blockers_in_order():
    assert [b["id"] for b in B] == [f"B-{i:02d}" for i in range(1, 19)]


def artifact_exists(a: str) -> bool:
    if a.startswith("Lean: "):
        return a[6:] in THMS
    m = re.match(r"(test_\w+\.py)(?:::(\w+))?$", a)
    if m:
        f = registry.ROOT / "verification" / "python" / m[1]
        return f.exists() and (m[2] is None or f"def {m[2]}(" in f.read_text(encoding="utf-8"))
    if a.startswith("CI run "):
        return bool(re.match(r"CI run \d{8,}", a))
    path = a.split("#")[0].split(" (")[0].strip()
    if re.match(r"^[\w./-]+\.(json|py|yml|md|lean)$", path):
        return (registry.ROOT / path).exists()
    return a.startswith("LICENSE")


def test_closed_blockers_have_evidence_and_a_gate_record():
    for b in B:
        if not b["status"].startswith("Closed"):
            continue
        assert b["artifacts"], b["id"]
        for a in b["artifacts"]:
            assert artifact_exists(a), f"{b['id']}: artifact {a!r} not found"
        g = b["gate"]
        assert g["decision_owner"] and re.fullmatch(r"\d{4}-\d{2}-\d{2}", g["date"] or "") and g["decision"], b["id"]
        # a closed blocker names the commit that closed it (round 79: B-09 and B-18 filled with 351cad2)
        assert g["commit"] and re.fullmatch(r"[0-9a-f]{7,40}", g["commit"]), b["id"]


def test_open_blockers_say_who_owns_the_next_step():
    for b in B:
        if b["status"].startswith("Closed"):
            continue
        assert re.match(r"Open( \((author|external|declared)\b.*\))?$", b["status"]), b["id"]


def test_no_independent_reviewer_is_invented():
    """Until a reviewer signs the packet, no gate record names one."""
    assert all(b["gate"]["independent_reviewer"] is None for b in B)


def test_closed_count_matches_the_record():
    assert sum(b["status"].startswith("Closed") for b in B) == 16   # 2026-12-28: B-11, B-14, B-16


def test_gate_commits_exist_in_history():
    """Every gate commit is a real commit of this repository (skipped in a shallow CI checkout)."""
    import subprocess
    import pytest
    root = registry.ROOT
    shallow = subprocess.run(["git", "-C", str(root), "rev-parse", "--is-shallow-repository"],
                             capture_output=True, text=True)
    if shallow.returncode != 0 or shallow.stdout.strip() != "false":
        pytest.skip("not a full git checkout")
    for b in B:
        c = b["gate"]["commit"]
        if c:
            r = subprocess.run(["git", "-C", str(root), "cat-file", "-e", c + "^{commit}"], capture_output=True)
            assert r.returncode == 0, f"{b['id']}: gate commit {c} is not in this repository"
