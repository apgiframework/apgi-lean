"""Release re-pin plan (B-16, tasks 23 and 25): what the v1.2 deposit changes in the source manifest.

Round 92 machine task. Task 23 asks for file names without "Version 1.0"; task 25 asks to re-hash every pinned
source and to re-source the SSOT-only parameter rows to the published v1.2 Mathematical Specification or Notation
Appendix. Both finish only when the v1.2 files exist (B-11). This script makes the work mechanical:

- Task 23 (checked now): every PDF pin that is byte-identical to a v1.1 deposit file names that deposit file in
  `file` (the older corpus name is kept in `corpus_file`).
- Task 25 (planned now, applied at the release): for each pin, the deposit file that will replace it; for each
  parameter row whose only source is the unpublished SSOT draft (SRC-SSOT-V12D), whether its symbol is written in
  the v1.2 Notation Appendix or Mathematical Specification draft. A symbol that is written there is a *candidate*
  for re-sourcing to that document; the release step must still read the row's value and range in the published
  file. A row whose symbol neither draft writes keeps the SSOT as its source, which becomes a published source once
  the SSOT PDF is deposited (B-11), so no row is left on an unpublished document.
- `--release DIR` (at the release): hashes every deposit file in DIR and lists each pin whose sha256 will change.
  It writes nothing to the registry; the author re-pins after reading the list.

Usage: python release_repin.py [--check] [--release DIR]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

import registry

ROOT = registry.ROOT
SUMS = ROOT / "verification" / "data" / "zenodo-v1.1-SHA256SUMS.txt"
DRAFTS = ROOT / "docs" / "apgi-v-1-2"
REPORT = ROOT / "verification" / "reports" / "release-repin-plan.json"
DOC = ROOT / "docs" / "release-repin-plan.md"
MD_ESCAPE = re.compile(r"\\([\\`*_{}\[\]()#+\-.!|=<>~^])")
# The unpublished drafts and the deposit file each becomes at v1.2 (SSOT: deposited under B-11).
DRAFT_TARGET = {"SRC-MATHSPEC-V12D": "APGI-Mathematical-Specifications.pdf",
                "SRC-SSOT-V12D": "APGI-Single-Source-of-Truth.pdf"}
RESOURCE_DRAFTS = (("SRC-NOTATION", "APGI-Notation-Appendix.md"), ("SRC-MATHSPEC", "APGI-Mathematical-Specifications.md"))


def parse_sums(text: str) -> dict[str, str]:
    out = {}
    for line in text.splitlines():
        m = re.fullmatch(r"\s*([0-9a-f]{64})\s+\*?(\S.*?)\s*", line)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def draft_text(name: str) -> str | None:
    f = DRAFTS / name
    if not f.exists():
        return None
    return MD_ESCAPE.sub(r"\1", f.read_text(encoding="utf-8")).replace("**", "")


def symbols_of(sym: str) -> list[str]:
    """The written forms of a parameter's symbol cell ('η_pred,e, η_pred,i' → both; 'w_ℓ, w_res' → both)."""
    parts = [p.strip() for p in re.split(r",\s+(?=\S*[_^]|[A-Za-zα-ωΑ-Ω])", sym) if p.strip()]
    return parts or [sym]


def task23(manifest: dict, sums: dict[str, str]) -> list[dict]:
    by_sha = {v: k for k, v in sums.items()}
    out = []
    for s in manifest["sources"]:
        if s.get("kind") != "pdf" or s.get("sha256") not in by_sha:
            continue
        dep = by_sha[s["sha256"]]
        out.append({"source": s["id"], "deposit_file": dep, "file": s["file"], "ok": s["file"] == dep,
                    "corpus_file": s.get("corpus_file")})
    return out


def task25_pins(manifest: dict, sums: dict[str, str]) -> list[dict]:
    by_sha = {v: k for k, v in sums.items()}
    out = []
    for s in manifest["sources"]:
        if not s.get("sha256"):
            continue
        if s["id"] in DRAFT_TARGET:
            target, basis = DRAFT_TARGET[s["id"]], "unpublished draft; published as this deposit file"
        elif s["sha256"] in by_sha:
            target, basis = by_sha[s["sha256"]], "v1.1 deposit file; re-hash the v1.2 file of the same name"
        else:
            target, basis = None, s.get("deposit") or "not a deposit file"
        out.append({"source": s["id"], "current_sha256": s["sha256"], "v12_deposit_file": target, "basis": basis})
    return out


def task25_rows() -> list[dict]:
    texts = {sid: draft_text(f) for sid, f in RESOURCE_DRAFTS}
    out = []
    for p in registry.load("parameters.json")["parameters"]:
        srcs = {e.get("source") for e in p.get("evidence", [])}
        if srcs != {"SRC-SSOT-V12D"}:
            continue
        forms = symbols_of(p["symbol"])
        found = [sid for sid, t in texts.items() if t is not None and any(f in t for f in forms)]
        out.append({"id": p["id"], "symbol": p["symbol"], "candidates": found,
                    "plan": ("re-source candidate: " + ", ".join(found) + " v1.2 (read value and range in the published file)")
                    if found else "keep SRC-SSOT (published v1.2 SSOT, B-11)"})
    return out


def build() -> dict:
    manifest = registry.load("source-manifest.json")
    sums = parse_sums(SUMS.read_text(encoding="utf-8"))
    t23 = task23(manifest, sums)
    rows = task25_rows()
    return {
        "schema": "apgi-release-repin-plan/1",
        "purpose": "B-16 tasks 23 and 25: deposit file names of the pins (done) and the v1.2 re-pin and re-source plan.",
        "drafts_present": {sid: (DRAFTS / f).exists() for sid, f in RESOURCE_DRAFTS},
        "task23": t23,
        "task23_open": [x["source"] for x in t23 if not x["ok"]],
        "task25_pins": task25_pins(manifest, sums),
        "task25_rows": rows,
        "task25_counts": {"ssot_only_rows": len(rows),
                          "re_source_candidates": sum(1 for r in rows if r["candidates"]),
                          "keep_ssot": sum(1 for r in rows if not r["candidates"])},
    }


def render(r: dict) -> str:
    c = r["task25_counts"]
    L = ["# Release re-pin plan (B-16, tasks 23 and 25)", "",
         "Generated by `verification/python/release_repin.py` (round 92). Do not edit by hand.", "",
         f"**Task 23 (file names): {len(r['task23']) - len(r['task23_open'])} of {len(r['task23'])} deposit-identical "
         f"PDF pins name their deposit file.** Open: {', '.join(r['task23_open']) or 'none'}.", "",
         f"**Task 25 (re-hash and re-source), applied at the release:** {len(r['task25_pins'])} pins to re-hash; "
         f"{c['ssot_only_rows']} parameter rows sourced only to the SSOT draft, of which {c['re_source_candidates']} "
         f"have their symbol written in the v1.2 Notation Appendix or Mathematical Specification draft (re-source "
         f"candidates) and {c['keep_ssot']} keep the SSOT, which is published at v1.2 (B-11).", "",
         "A candidate is a symbol match, not a verified statement: at the release, read each row's value and range in "
         "the published file before changing its source.", "", "## Pins", ""]
    for p in r["task25_pins"]:
        L.append(f"- {p['source']} ({p['current_sha256'][:12]}…) → {p['v12_deposit_file'] or '—'}: {p['basis']}")
    L += ["", "## SSOT-only parameter rows", ""]
    for x in r["task25_rows"]:
        L.append(f"- `{x['id']}` ({x['symbol']}): {x['plan']}")
    L += ["", "## At the release", "",
          "1. `python verification\\python\\release_repin.py --release <v1.2 deposit folder>` lists every pin whose "
          "sha256 changes.",
          "2. Update each listed pin (sha256, revision, pages) in specification/source-manifest.json; move the two "
          "draft pins to the published files; re-source the candidate rows after reading them.",
          "3. Run `verification\\verify_all.ps1` and `release_corpus.py --zenodo <v1.2 folder> --write`."]
    return "\n".join(L) + "\n"


def release_diff(folder: Path) -> list[str]:
    manifest = registry.load("source-manifest.json")
    sums = parse_sums(SUMS.read_text(encoding="utf-8"))
    out = []
    for p in task25_pins(manifest, sums):
        f = folder / (p["v12_deposit_file"] or "")
        if not p["v12_deposit_file"]:
            continue
        if not f.exists():
            out.append(f"MISSING {p['source']}: {f.name} not in {folder}")
            continue
        h = sha256(f)
        out.append(("SAME    " if h == p["current_sha256"] else "REPIN   ") + f"{p['source']}: {f.name} {h}")
    return out


def main(argv: list[str]) -> int:
    if "--release" in argv:
        for line in release_diff(Path(argv[argv.index("--release") + 1])):
            print(line)
        return 0
    rep = build()
    text = json.dumps(rep, indent=2, ensure_ascii=False) + "\n"
    md = render(rep)
    if "--check" in argv:
        ok = REPORT.exists() and REPORT.read_text(encoding="utf-8") == text and DOC.exists() \
            and DOC.read_text(encoding="utf-8") == md
        print("release-repin-plan is " + ("current" if ok else "stale: rerun release_repin.py"))
        return 0 if ok else 1
    REPORT.write_text(text, encoding="utf-8", newline="\n")
    DOC.write_text(md, encoding="utf-8", newline="\n")
    c = rep["task25_counts"]
    print(f"wrote {REPORT.relative_to(ROOT)} and {DOC.relative_to(ROOT)}: task 23 open {rep['task23_open']}; "
          f"task 25: {len(rep['task25_pins'])} pins, {c['ssot_only_rows']} SSOT-only rows "
          f"({c['re_source_candidates']} candidates, {c['keep_ssot']} keep SSOT)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
