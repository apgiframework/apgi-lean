"""v1.2 submission readiness, per deposit file (round 93).

Answers "is each paper ready to submit as v1.2?" from what the repository can check without the deposit folder:

- whether a v1.2 working draft exists (docs/apgi-v-1-2; untracked, so CI skips the per-draft checks);
- the draft's version line, and the rule that governs it: the OSF draft equals the locked record and keeps
  "Version 1.1" (Amendment 2 is a separate record); every other file takes "Version 1.2 · <release date>" at the
  release step (docs/v1.2-update-plan.md §2.1 and §5 step 5);
- leftover drafting marks (TODO, TBD, FIXME, "??", "Error! Reference", template @…@, <release date>,
  ⟨A2-DOI⟩-style fill-in placeholders), with
  base64 image data ignored;
- uncited corpus-pattern hits, from verification/reports/v12-release-corpus.json (TC-21);
- whether the file cites Pred 0.B / 1.E / 4.A and so waits for the Amendment-2 wording (update plan §2.3);
- the release gates that hold every file (open blockers B-11, B-14, B-16 in specification/blockers.json).

A file is **content-ready** when it has a draft, no drafting marks, no uncited hit and no Amendment-2 wording to
add; it still needs the release steps (version line, DOI, render, re-pin). The report never says "submitted" or
"ready to submit": that needs B-11, B-14 and B-16 closed.

Usage: python submission_readiness.py [--check]
"""
from __future__ import annotations

import json
import re
import sys

import registry

ROOT = registry.ROOT
DRAFTS = ROOT / "docs" / "apgi-v-1-2"
RELEASE_FILES = DRAFTS / "release-files"   # round 102: drafts of the files written at the release (README, CHANGELOG, bib)
CORPUS = ROOT / "verification" / "reports" / "v12-release-corpus.json"
REPORT = ROOT / "verification" / "reports" / "submission-readiness.json"
DOC = ROOT / "docs" / "v1.2-submission-readiness.md"

# docs/v1.2-update-plan.md §2.3: files that cite Pred 0.B, 1.E or 4.A and change wording after B-14 is filed.
AMENDMENT2 = {"APGI-OSF-Preregistration.pdf", "APGI-Protocols.pdf", "APGI-Protocols-JSON.zip",
              "APGI-Paper1-Thresholds.pdf", "APGI-Paper4-EpistemicTiers.pdf", "APGI-Advances.pdf",
              "APGI-Dynamical-Formulation.pdf", "APGI-Figures.pdf", "APGI-Supplementary-Materials.xlsx",
              "APGI-Theoretical-Positioning.pdf", "APGI-Notation-Appendix.pdf"}
# Files generated or written at the release itself (update plan §6), not drafted ahead of it.
AT_RELEASE = {"APGI-References.bib", "README.txt", "CHANGELOG.txt"}
LOCKED = {"APGI-OSF-Preregistration.pdf"}
RELEASE_GATES = ("B-11", "B-14", "B-16")
# v1.2 drafts that are not v1.1 deposit files: how each leaves the repository (author decisions).
NOT_IN_DEPOSIT = {
    "APGI-Single-Source-of-Truth.md": "deposited as a PDF rendered from the pinned draft at the release (B-11; check with release_corpus.py --export)",
    "APGI-Specifications.md": "internal working document, not deposited (author decision 2026-11-30, round 94)",
}
MARKS = {"TODO/TBD/FIXME": r"\b(?:TODO|TBD|FIXME|XXX)\b", "??": r"\?\?", "Word reference error": r"Error! (?:Reference|Bookmark)",
         "template @…@": r"@[A-Z]{2,}@", "<placeholder>": r"<(?:release date|DOI|date|TBD)[^>]*>",
         "citation needed": r"citation needed",
         # round 102: fill-in markers such as ⟨A2-DOI⟩ and ⟨A2-FILED⟩ (set by a2_wording.py --apply after the
         # Amendment 2 filing); upper-case and hyphenated, so math brackets such as ⟨f′(x)⟩ are not matched.
         "⟨…⟩ placeholder": r"⟨[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+⟩"}
DATA_URI = re.compile(r"data:[a-z/+.-]+;base64,[A-Za-z0-9+/=\s]+")
VERSION = re.compile(r"Version:?\s*(\d+\.\d+)([^\n]{0,60})")


def version_line(text: str) -> dict:
    m = VERSION.search(text)
    if not m:
        m2 = re.search(r"version\*\*\s*\|\s*APGI v(\d+\.\d+)", text)      # the SSOT's metadata table
        return {"version": m2.group(1), "line": m2.group(0)} if m2 else {"version": None, "line": None}
    return {"version": m.group(1), "line": m.group(0).strip().replace("\\", "")}


def marks(text: str) -> dict[str, int]:
    text = DATA_URI.sub("", text)
    out = {k: len(re.findall(p, text, re.I)) for k, p in MARKS.items()}
    return {k: v for k, v in out.items() if v}


def check_draft(name: str) -> dict | None:
    f = DRAFTS / name
    if not f.exists():
        return None
    if f.suffix != ".md":
        return {"draft": name, "version": None, "line": "(spreadsheet; title cell, not scanned)", "marks": {}}
    t = f.read_text(encoding="utf-8")
    return {"draft": name, **version_line(t), "marks": marks(t)}


def check_release_file(dep: str) -> dict | None:
    """Round 102: a draft of a file written at the release (docs/apgi-v-1-2/release-files/<deposit name>)."""
    f = RELEASE_FILES / dep
    if not f.exists():
        return None
    return {"draft": "release-files/" + dep, "version": None, "line": None,
            "marks": marks(f.read_text(encoding="utf-8")), "release_file": True}


def classify(dep: str, d: dict | None, uncited: int, b14_closed: bool = False) -> tuple[str, list[str]]:
    todo = []
    if dep in AT_RELEASE and d is not None and d.get("release_file"):
        todo.append("completed at the release step (update plan §6)")
        if d["marks"]:
            todo.append("fill-in marks: " + ", ".join(f"{k} ×{v}" for k, v in d["marks"].items()))
        return "generated at the release (draft present)", todo
    if d is None:
        if dep in AT_RELEASE:
            return "generated at the release", ["written at the release step (update plan §6)"]
        todo.append("no v1.2 draft (update plan §6)")
    else:
        if d["marks"]:
            todo.append("drafting marks: " + ", ".join(f"{k} ×{v}" for k, v in d["marks"].items()))
        if uncited:
            todo.append(f"{uncited} uncited corpus-pattern hits (TC-21)")
    if dep in AMENDMENT2 and dep not in LOCKED and not b14_closed:
        # round 102: once B-14 is closed the wording is in the drafts (a2_wording.py --apply); any ⟨A2-…⟩ left
        # over is caught as a fill-in placeholder by marks().
        todo.append("Amendment-2 wording after B-14 is filed (update plan §2.3)")
    if dep in LOCKED:
        return "locked record (no edit); Amendment 2 filed beside it", todo
    if d is None:
        return "not drafted", todo
    return ("content-ready (release steps remain)" if not todo else "draft, work remaining"), todo


def build() -> dict:
    corpus = json.loads(CORPUS.read_text(encoding="utf-8"))
    gates = {b["id"]: b["status"] for b in registry.load("blockers.json")["blockers"] if b["id"] in RELEASE_GATES}
    files = []
    for e in corpus["files"]:
        dep = e["file"]
        d = check_draft(e["v12_draft"]) if e["v12_draft"] else None
        if d is None and dep in AT_RELEASE:
            d = check_release_file(dep)
        uncited = (e.get("v12_scan") or {}).get("uncited", 0)
        state, todo = classify(dep, d, uncited, gates.get("B-14", "").startswith("Closed"))
        version_rule = ("stays 1.1: the draft equals the locked record" if dep in LOCKED
                        else "1.2 · <release date> at the release step (update plan §5 step 5)")
        files.append({"deposit_file": dep, "v12_draft": e["v12_draft"] or (d and d["draft"]), "version_now": d and d["version"],
                      "version_rule": version_rule, "state": state, "remaining": todo})
    extra = []
    for x in sorted(corpus["drafts_not_in_deposit"], key=lambda x: x["v12_draft"]):
        d = check_draft(x["v12_draft"])
        extra.append({"draft": x["v12_draft"], "version_now": d and d["version"], "marks": d and d["marks"],
                      "uncited": x["v12_scan"]["uncited"],
                      "disposition": NOT_IN_DEPOSIT.get(x["v12_draft"], "undecided (author)")})
    drafts_present = all((DRAFTS / f["v12_draft"]).exists() for f in files if f["v12_draft"])
    counts: dict[str, int] = {}
    for f in files:
        counts[f["state"]] = counts.get(f["state"], 0) + 1
    open_gates = {k: v for k, v in gates.items() if not v.startswith("Closed")}
    return {"note": "Generated by verification/python/submission_readiness.py. Do not edit by hand.",
            "release_gates": gates, "open_release_gates": sorted(open_gates), "drafts_present": drafts_present,
            "counts": dict(sorted(counts.items())), "files": files, "drafts_not_in_deposit": extra,
            "verdict": ("not ready to submit: release gates open (" + ", ".join(sorted(open_gates)) + ")")
                       if open_gates else "release gates closed; check every file is content-ready"}


def render(r: dict) -> str:
    L = ["# APGI v1.2 submission readiness", "",
         "Generated by `verification/python/submission_readiness.py` from the v1.2 drafts, "
         "`verification/reports/v12-release-corpus.json` and `specification/blockers.json`. Do not edit by hand.", "",
         f"**Verdict: {r['verdict']}.**", "", "Release gates (every file waits for these):", ""]
    L += [f"- {k}: {v}" for k, v in r["release_gates"].items()]
    L += ["", "Per deposit file (" + "; ".join(f"{k}: {v}" for k, v in r["counts"].items()) + "):", ""]
    for f in r["files"]:
        head = f"- **{f['deposit_file']}**: {f['state']}"
        if f["v12_draft"] and f["v12_draft"].startswith("release-files/"):
            head += f"; draft `{f['v12_draft']}`"
        elif f["v12_draft"]:
            head += f"; draft `{f['v12_draft']}`, version line now {f['version_now'] or 'not found'}"
        L.append(head)
        L.append(f"  - version: {f['version_rule']}")
        for t in f["remaining"]:
            L.append(f"  - remaining: {t}")
    L += ["", "v1.2 drafts with no v1.1 deposit file:", ""]
    for x in r["drafts_not_in_deposit"]:
        L.append(f"- `{x['draft']}`: version line {x['version_now'] or 'not found'}; "
                 + ("drafting marks " + str(x["marks"]) if x["marks"] else "no drafting marks")
                 + f"; {x['disposition']}")
    L += ["", "A file is content-ready when it has a draft with no drafting marks and no uncited corpus-pattern hit, "
          "and needs no Amendment-2 wording. Content-ready is not submission-ready: the version line, the v1.2 DOI, "
          "the rendering and the re-pin (B-11, B-16 task 25) come at the release.", ""]
    return "\n".join(L)


def main(argv: list[str]) -> int:
    rep = build()
    text = json.dumps(rep, indent=2, ensure_ascii=False) + "\n"
    md = render(rep)
    if "--check" in argv:
        ok = REPORT.exists() and REPORT.read_text(encoding="utf-8") == text and DOC.read_text(encoding="utf-8") == md
        print("submission readiness report " + ("current" if ok else "STALE"))
        return 0 if ok else 1
    REPORT.write_text(text, encoding="utf-8", newline="\n")
    DOC.write_text(md, encoding="utf-8", newline="\n")
    print(f"wrote {REPORT.relative_to(ROOT)} and {DOC.relative_to(ROOT)}: {rep['counts']}; {rep['verdict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
