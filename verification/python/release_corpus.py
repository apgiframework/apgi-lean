"""v1.1 -> v1.2 release corpus: deposit inventory, draft coverage, TC-21 corpus scan, SSOT export check (round 80).

The published v1.1 corpus is the Zenodo deposit 10.5281/zenodo.23551315, whose file list and sha256 values are
committed verbatim in verification/data/zenodo-v1.1-SHA256SUMS.txt (public; OpenTimestamped on Zenodo). The v1.2
working drafts live in docs/apgi-v-1-2/ (git-ignored). This tool reports, per deposit file:

  * whether a v1.2 working draft exists (same base name, .md; for a deposit file that is not a PDF, the same
    file name is also accepted, e.g. an edited .xlsx, round 81), and its sha256;
  * which source-manifest record pins the v1.1 file (since the task-25 re-pin only the unchanged OSF record), and
    pin problems: a published-source pin that is not a v1.2 deposit file (zenodo-v1.2-SHA256SUMS.txt) must say so
    in its 'deposit' field;
  * corpus-pattern hits (known-conflicts.json) in the v1.2 draft, split into uncited hits (defects: TC-21 wants
    zero in the release corpus) and cited hits, where the pattern's own ID is written within CITE_WINDOW characters
    of the match, i.e. the text names the retired form in order to forbid it;
  * with --zenodo DIR, the same scan of the v1.1 deposit files (what a v1.2 revision still has to fix).

--export PDF checks a PDF export of the SSOT against the committed section index (ssot-index.json): it must state
the current registry version, carry every numbered section title and every registered equation ID, and state
"SSOT draft sha256 <64 hex>" equal to the draft_sha256 of SRC-SSOT-V12D (render with that line in the title). A stale
export (an older draft rendered to PDF) fails.

  python release_corpus.py                      print the report from the live drafts (exit 1 on a problem)
  python release_corpus.py --zenodo DIR --write regenerate verification/reports/v12-release-corpus.json and
                                                docs/v1.2-release-corpus.md
  python release_corpus.py --export FILE.pdf    check an SSOT export (exit 1 if stale)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import extract_sources as X
import registry

ROOT = registry.ROOT
SUMS = ROOT / "verification" / "data" / "zenodo-v1.1-SHA256SUMS.txt"
SUMS_V12 = ROOT / "verification" / "data" / "zenodo-v1.2-SHA256SUMS.txt"   # the published v1.2 deposit (task 25)
DRAFTS = ROOT / "docs" / "apgi-v-1-2"
REPORT = ROOT / "verification" / "reports" / "v12-release-corpus.json"
DOC = ROOT / "docs" / "v1.2-release-corpus.md"
INDEX = ROOT / "verification" / "reports" / "ssot-index.json"
CITE_WINDOW = 160
SCANNABLE = {".pdf", ".md", ".txt", ".docx", ".bib", ".zip", ".xlsx"}
ZIP_MEMBERS = {".json", ".md", ".txt"}
DRAFT_SHA = re.compile(r"ssotdraftsha256([0-9a-f]{64})")   # matched on the flattened text (_flat)
REG_VERSION = re.compile(r"apgi\s*-?\s*lean\s+specification\s+(\d+\s*\.\s*\d+\s*\.\s*\d+)", re.I)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def parse_sums(text: str) -> dict[str, str]:
    out = {}
    for line in text.splitlines():
        m = re.fullmatch(r"\s*([0-9a-f]{64})\s+\*?(\S.*?)\s*", line)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def deposit() -> dict[str, str]:
    return parse_sums(SUMS.read_text(encoding="utf-8"))


def deposit_v12() -> dict[str, str]:
    return parse_sums(SUMS_V12.read_text(encoding="utf-8"))


# ------------------------------------------------------------------ scanning --
def is_cited(text: str, start: int, end: int, pid: str, window: int = CITE_WINDOW) -> bool:
    """True when the pattern's own ID is written within `window` characters of the match."""
    return pid in text[max(0, start - window): end + window]


def pages_of(path: Path) -> list[str]:
    """Page texts; a .zip contributes one 'page' per text member (the protocol JSON specifications)."""
    if path.suffix.lower() == ".zip":
        import zipfile
        with zipfile.ZipFile(path) as z:
            return [z.read(n).decode("utf-8", errors="replace") for n in sorted(z.namelist())
                    if Path(n).suffix.lower() in ZIP_MEMBERS]
    if path.suffix.lower() == ".xlsx":   # one 'page' per sheet XML plus the shared strings, markup stripped
        import zipfile
        with zipfile.ZipFile(path) as z:
            return [re.sub(r"<[^>]+>", " ", z.read(n).decode("utf-8", errors="replace")) for n in sorted(z.namelist())
                    if n == "xl/sharedStrings.xml" or (n.startswith("xl/worksheets/") and n.endswith(".xml"))]
    if path.suffix.lower() == ".bib":
        return [path.read_text(encoding="utf-8", errors="replace")]
    return X.read_pages(path)


_SUBSUP = re.compile(r"<(sub|sup)>(.*?)</\1>", re.S)


def unmarkup(text: str) -> str:
    """Round 90: drafts converted from .docx by pandoc write indices as HTML (W<sub>in</sub>·u(t)); the corpus
    patterns are written for the PDF text layer and LaTeX-style indices (W_in, W_{in}), so <sub>x</sub> becomes
    _x and <sup>x</sup> becomes ^x before matching. Text without such tags is returned unchanged."""
    return _SUBSUP.sub(lambda m: ("_" if m.group(1) == "sub" else "^") + m.group(2), text)


def scan_file(path: Path) -> list[dict]:
    """Every match of every active pattern, page by page, with its cited flag (cf. extract_sources.scan)."""
    hits = []
    for n, page in enumerate(pages_of(path), 1):
        text = X.collapse(unmarkup(page))
        for p in X.active_patterns():
            for m in re.finditer(p["pattern"], text):
                hits.append({"id": p["id"], "severity": p["severity"], "page": n,
                             "cited": is_cited(text, m.start(), m.end(), p["id"]),
                             "text": text[max(0, m.start() - 60): m.end() + 60].strip()})
    return hits


def summarise(hits: list[dict]) -> dict:
    unc = [h for h in hits if not h["cited"]]
    return {"uncited": len(unc), "cited": len(hits) - len(unc),
            "uncited_by_pattern": dict(sorted({h["id"]: sum(1 for g in unc if g["id"] == h["id"]) for h in unc}.items())),
            "uncited_hits": unc}


# --------------------------------------------------------------------- pins --
def pin_problems(manifest: dict, sums: dict[str, str]) -> list[str]:
    """A published (PDF) source pin must be a file of the v1.2 deposit, or say in 'deposit' why it is not."""
    by_sha = {v: k for k, v in sums.items()}
    out = []
    for s in manifest["sources"]:
        if s.get("kind") != "pdf" or not s.get("sha256"):
            continue
        if s["sha256"] not in by_sha and not s.get("deposit"):
            out.append(f"{s['id']}: pinned file {s['sha256'][:12]}… is not in the v1.2 deposit and has no 'deposit' note")
        if s["sha256"] in by_sha and s.get("deposit"):
            out.append(f"{s['id']}: carries a 'deposit' note but its pin is the deposit file {by_sha[s['sha256']]}")
    return out


def pinned_by(manifest: dict, sha: str) -> list[str]:
    return [s["id"] for s in manifest["sources"] if s.get("sha256") == sha]


# ------------------------------------------------------------------- export --
def _flat(s: str) -> str:
    return re.sub(r"[\W_]+", "", s.replace("\\", "")).lower()


def check_export(pdf: Path, index: dict, spec_version: str) -> list[str]:
    text = " ".join(X.read_pages(pdf))
    flat = _flat(text)
    out = []
    m = REG_VERSION.search(re.sub(r"\s+", " ", text))
    found = re.sub(r"\s", "", m.group(1)) if m else None
    if found != spec_version:
        out.append(f"registry version stated {found!r}, current {spec_version!r}")
    # The rendering must name the draft it was made from (round 80, after D14): version and headings alone
    # cannot tell two drafts apart when an edit changes a sentence, not a heading.
    stated = DRAFT_SHA.findall(flat)
    pin = index["ssot_sha256"]
    if not stated:
        out.append("no 'SSOT draft sha256 <hash>' statement: cannot tell which draft was rendered")
    elif pin not in stated:
        out.append(f"rendered from draft {stated[0][:12]}…, current pin {pin[:12]}…")
    miss_t = [f"§{n} {s['title']}" for n, s in index["sections"].items() if _flat(s["title"]) not in flat]
    miss_e = [q for q in index["eq_order"] if _flat(q) not in flat]
    if miss_t:
        out.append(f"{len(miss_t)} of {len(index['sections'])} section titles missing, e.g. {miss_t[:3]}")
    if miss_e:
        out.append(f"{len(miss_e)} of {len(index['eq_order'])} equation IDs missing, e.g. {miss_e[:3]}")
    return out


# ------------------------------------------------------------------- report --
def draft_for(name: str) -> Path:
    """The v1.2 working draft of deposit file `name`: <stem>.md, or (round 81) a file of the deposit's own name
    when the deposit file is not a PDF and has no .md draft (the Supplementary Materials ship as .xlsx). A PDF
    never stands in as a draft: the drafts are the editable sources, the PDFs are their renderings."""
    md = DRAFTS / f"{Path(name).stem}.md"
    same = DRAFTS / name
    if not md.exists() and Path(name).suffix.lower() not in (".pdf", ".md") and same.exists():
        return same
    return md


def build(zenodo: Path | None) -> dict:
    sums = deposit()
    manifest = registry.load("source-manifest.json")
    files = []
    for name, sha in sums.items():
        stem, suf = Path(name).stem, Path(name).suffix.lower()
        row = {"file": name, "v11_sha256": sha, "pinned_by": pinned_by(manifest, sha)}
        draft = draft_for(name)
        row["v12_draft"] = draft.name if draft.exists() else None
        if draft.exists():
            row["v12_sha256"] = sha256(draft)
            row["v12_scan"] = summarise(scan_file(draft))
        if zenodo is not None:
            f = zenodo / name
            if not f.exists():
                row["v11_scan"] = "missing from the deposit folder"
            elif sha256(f) != sha:
                row["v11_scan"] = "sha256 differs from the deposit manifest"
            elif suf in SCANNABLE:
                s = summarise(scan_file(f))
                row["v11_scan"] = {k: s[k] for k in ("uncited", "cited", "uncited_by_pattern")}
            else:
                row["v11_scan"] = "not scannable (" + suf + ")"
        files.append(row)
    extra = sorted(p.name for p in DRAFTS.glob("*.md") if Path(p).stem + ".pdf" not in sums) if DRAFTS.exists() else []
    extra_rows = []
    for name in extra:
        p = DRAFTS / name
        extra_rows.append({"v12_draft": name, "v12_sha256": sha256(p), "v12_scan": summarise(scan_file(p))})
    drafts = [r for r in files if r["v12_draft"]] + extra_rows
    unc = sum(r["v12_scan"]["uncited"] for r in drafts)
    return {
        "note": "Generated by verification/python/release_corpus.py (round 80). Inputs: the v1.1 Zenodo deposit "
                "manifest (verification/data/zenodo-v1.1-SHA256SUMS.txt), the v1.2 working drafts in "
                "docs/apgi-v-1-2/ and the corpus patterns of known-conflicts.json.",
        "deposit_doi": "10.5281/zenodo.23551315",
        "sums_sha256": sha256(SUMS),
        "cite_window": CITE_WINDOW,
        "patterns": sorted(p["id"] for p in X.active_patterns()),
        "deposit_files": len(files),
        "with_v12_draft": sum(1 for r in files if r["v12_draft"]),
        "drafts_not_in_deposit": extra_rows,
        "v12_uncited_hits": unc,
        "pin_problems": pin_problems(manifest, deposit_v12()),
        "files": files,
    }


def render(r: dict) -> str:
    L = ["# APGI v1.1 → v1.2 release corpus", "",
         "Generated by `verification/python/release_corpus.py` from the v1.1 Zenodo deposit manifest "
         f"(DOI {r['deposit_doi']}, `verification/data/zenodo-v1.1-SHA256SUMS.txt`, sha256 {r['sums_sha256'][:12]}…), "
         "the v1.2 working drafts and the corpus patterns of `specification/known-conflicts.json`. Do not edit by hand.", "",
         f"- Deposit files: **{r['deposit_files']}**; with a v1.2 working draft: **{r['with_v12_draft']}**.",
         f"- Uncited corpus-pattern hits in the v1.2 drafts (TC-21 wants 0 in the release corpus): **{r['v12_uncited_hits']}**.",
         f"- A hit is *cited* when the pattern's own ID is written within {r['cite_window']} characters of the match "
         "(the document names the retired form to forbid it). Cited hits are listed as counts only.",
         f"- Source-pin problems: **{len(r['pin_problems'])}**" + "".join(f"\n  - {p}" for p in r["pin_problems"]), "",
         "## Per deposit file", ""]
    for row in r["files"]:
        d = row["v12_draft"]
        s = row.get("v12_scan")
        v11 = row.get("v11_scan")
        L.append(f"- **{row['file']}** (v1.1 {row['v11_sha256'][:12]}…"
                 + (f"; pinned as {', '.join(row['pinned_by'])}" if row["pinned_by"] else "") + ")")
        L.append(f"  - v1.2 draft: " + (f"`{d}` ({row['v12_sha256'][:12]}…): {s['uncited']} uncited, {s['cited']} cited hits"
                                         + (f" — {s['uncited_by_pattern']}" if s["uncited"] else "") if d else "**none**"))
        if v11 is not None:
            L.append("  - v1.1 file scan: " + (f"{v11['uncited']} uncited, {v11['cited']} cited hits"
                                                + (f" — {v11['uncited_by_pattern']}" if v11["uncited"] else "")
                                                if isinstance(v11, dict) else v11))
    if r["drafts_not_in_deposit"]:
        L += ["", "## v1.2 drafts without a v1.1 deposit file", ""]
        for row in r["drafts_not_in_deposit"]:
            s = row["v12_scan"]
            L.append(f"- `{row['v12_draft']}` ({row['v12_sha256'][:12]}…): {s['uncited']} uncited, {s['cited']} cited hits"
                     + (f" — {s['uncited_by_pattern']}" if s["uncited"] else ""))
    L += ["", "## Uncited hits in the v1.2 drafts", ""]
    any_hit = False
    for row in [x for x in r["files"] if x.get("v12_scan")] + r["drafts_not_in_deposit"]:
        for h in row["v12_scan"]["uncited_hits"]:
            any_hit = True
            L.append(f"- {h['severity']} {h['id']} in `{row['v12_draft']}`: …{h['text']}…")
    if not any_hit:
        L.append("None.")
    return "\n".join(L) + "\n"


def main() -> int:
    try:   # Windows consoles default to cp1252; hit contexts are Unicode
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError, OSError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--zenodo", type=Path)
    ap.add_argument("--export", type=Path, action="append", default=[])
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.export:
        index = json.loads(INDEX.read_text(encoding="utf-8"))
        spec = registry.load("parameters.json")["spec_version"]
        bad = 0
        for f in a.export:
            pr = check_export(f, index, spec) if f.is_file() else ["file not found"]
            print(("STALE " if pr else "OK    ") + str(f))
            for p in pr:
                print("      " + p)
            bad += bool(pr)
        return 1 if bad else 0
    if not DRAFTS.exists():
        print("no v1.2 drafts here; the committed report stands")
        return 0
    r = build(a.zenodo)
    if a.write:
        REPORT.write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        DOC.write_text(render(r), encoding="utf-8", newline="\n")
        print(f"wrote {REPORT.relative_to(ROOT)} and {DOC.relative_to(ROOT)}")
    print(f"{r['deposit_files']} deposit files, {r['with_v12_draft']} with a v1.2 draft; "
          f"{r['v12_uncited_hits']} uncited hits in the v1.2 drafts; {len(r['pin_problems'])} pin problems")
    for row in [x for x in r["files"] if x.get("v12_scan")] + r["drafts_not_in_deposit"]:
        for h in row["v12_scan"]["uncited_hits"]:
            print(f"  {h['severity']} {h['id']}  {row['v12_draft']}  …{h['text'][:140]}…")
    for p in r["pin_problems"]:
        print("  PIN " + p)
    return 1 if r["pin_problems"] or r["v12_uncited_hits"] else 0


if __name__ == "__main__":
    sys.exit(main())
