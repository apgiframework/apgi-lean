"""The reference list of the locked OSF record (SRC-OSF) against the series bibliography APGI-References.bib.

Machine task (round 91, "References"): register the record's reference list and compare it with the bib file.
The record is the sha256-pinned SRC-OSF PDF (source-manifest.json), found by hash in the corpus; its
References section runs from the heading "References" after Appendix E to the end of the document. Entries are
split on blank lines of the text layer, the PDF's private-use glyphs are mapped with the Table 15 text-layer map,
and each entry is reduced to first-author surname, year and DOI. The bib file is parsed for the same fields.

Matching, in order: (1) the same DOI (case-insensitive, without resolver prefix); (2) the same first-author
surname and year with no DOI conflict. An entry matched by (2) whose DOIs both exist and differ is a DOI
conflict. The report lists record entries missing from the bib, and DOI conflicts; bib entries absent from the
record are counted only (the bib serves the whole series, not this record).

Usage: python references_check.py --corpus DIR --bib FILE [--check]
       (verify_all.ps1: --corpus C:\\Claude\\Projects\\Neuro-Brain\\Neuro-Input --bib C:\\Claude\\Projects\\Neuro-Brain\\APGI-References.bib)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

import extract_sources as X
import registry

ROOT = registry.ROOT
REPORT = ROOT / "verification" / "reports" / "references-check.json"
DOC = ROOT / "docs" / "references-check.md"
SOURCE = "SRC-OSF"
HEADING = re.compile(r"\n\s*References\s*\n")
_YEAR = re.compile(r"\((\d{4})[a-z]?(?:, [^)]{0,30})?\)|\(n\.d\.\)|\(in press\)", re.I)


def _glyphs() -> dict:
    t15 = X.hypothesis_register()[0] or {}
    return str.maketrans({int(k, 16): v for k, v in (t15.get("text_layer_map") or {}).items()})


def norm_doi(d: str | None) -> str | None:
    if not d:
        return None
    d = d.strip().rstrip(".").lower()
    d = re.sub(r"^(?:https?://)?(?:dx\.)?doi\.org/", "", d)
    return d or None


def fold(s: str) -> str:
    """Surname key: accents removed, lower case, letters only."""
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^a-z]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())


def record_entries(pages: list[str]) -> list[dict]:
    """Split the References section of the record into entries (first page of the heading to the last page)."""
    g = _glyphs()
    start = max(i for i, p in enumerate(pages) if HEADING.search(p.translate(g)))
    out = []
    for n in range(start, len(pages)):
        text = pages[n].translate(g)
        if n == start:
            text = text[list(HEADING.finditer(text))[-1].end():]
        # the text layer writes one word per line with " " lines between; an entry ends at an empty pair
        blocks = re.split(r"\n \n \n", text)
        for b in blocks:
            s = re.sub(r"\s+", " ", b).strip()
            if not s:
                continue
            starts = re.match(r"^[A-ZÀ-Þ][^,]{0,40}, (?:[A-ZÀ-Þ]\.|[A-ZÀ-Þ][a-z]+)", s)
            if out and (not starts or not _YEAR.search(out[-1]["text"])):
                out[-1]["text"] += " " + s          # continuation across a page break (previous entry has no year yet)
                continue
            out.append({"page": n + 1, "text": s})
    for e in out:
        s = e["text"]
        m = re.match(r"^([^,]+),", s)
        e["first_author"] = m.group(1).strip() if m else s.split(" ")[0]
        y = _YEAR.search(s)
        e["year"] = y.group(1) if y else None
        d = re.search(r"(?:https?://)?(?:dx\.)?doi\.org/(\S+)|\bdoi:\s*(\S+)", s, re.I)
        e["doi"] = norm_doi((d.group(1) or d.group(2)) if d else None)
    return out


def bib_entries(text: str) -> list[dict]:
    out = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)(?=\n@|\Z)", text, re.S):
        body = m.group(3)
        def field(name):
            f = re.search(rf"\b{name}\s*=\s*(\{{(?:[^{{}}]|\{{[^{{}}]*\}})*\}}|\"[^\"]*\"|\d+)", body, re.I | re.S)
            return re.sub(r"[{}\"]", "", f.group(1)).strip() if f else None
        author = field("author") or field("editor") or ""
        first = re.split(r"\s+and\s+", author)[0].strip() if author else ""
        surname = first.split(",")[0].strip() if "," in first else (first.split()[-1] if first else "")
        out.append({"key": m.group(2), "type": m.group(1).lower(), "first_author": surname,
                    "year": (field("year") or "")[:4] or None, "doi": norm_doi(field("doi")),
                    "title": field("title") or ""})
    return out


def match(rec: list[dict], bib: list[dict]) -> dict:
    by_doi = {b["doi"]: b for b in bib if b["doi"]}
    by_ay: dict = {}
    for b in bib:
        by_ay.setdefault((fold(b["first_author"]), b["year"]), []).append(b)
    matched, missing, conflicts = [], [], []
    for e in rec:
        b = by_doi.get(e["doi"]) if e["doi"] else None
        how = "doi"
        if b is None:
            cands = by_ay.get((fold(e["first_author"]), e["year"]), [])
            if len(cands) > 1:   # same first author and year: keep the candidate whose title the entry contains
                cands = [c for c in cands if c["title"] and fold(c["title"]) in fold(e["text"])]
            b = cands[0] if len(cands) == 1 else None
            how = "author-year"
            if b is not None and e["doi"] and b["doi"] and b["doi"] != e["doi"]:
                conflicts.append({"record": e, "bib": b["key"], "bib_doi": b["doi"]})
        if b is None:
            missing.append(e)
        else:
            matched.append({"page": e["page"], "first_author": e["first_author"], "year": e["year"],
                            "bib": b["key"], "by": how})
    used = {m["bib"] for m in matched}
    return {"matched": matched, "missing": missing, "doi_conflicts": conflicts,
            "bib_not_in_record": sum(1 for b in bib if b["key"] not in used)}


def build(corpus: list[Path], bib_path: Path) -> dict:
    src = {s["id"]: s for s in registry.load("source-manifest.json")["sources"]}[SOURCE]
    f = next((p for p in X.iter_files([str(d) for d in corpus]) if X.sha256(p) == src["sha256"]), None)
    if f is None:
        raise SystemExit(f"{SOURCE} (sha256 {src['sha256'][:12]}…) not found in the corpus")
    rec = record_entries(X.read_pages(f))
    raw = bib_path.read_bytes()
    bib = bib_entries(raw.decode("utf-8", errors="replace"))
    m = match(rec, bib)
    return {
        "schema": "apgi-references-check/1",
        "purpose": "Round 91: the reference list of the locked OSF record (SRC-OSF) against APGI-References.bib.",
        "source": SOURCE, "source_sha256": src["sha256"], "source_pages": [rec[0]["page"], rec[-1]["page"]] if rec else None,
        "bib_file": bib_path.name, "bib_sha256": hashlib.sha256(raw).hexdigest(),
        "record_entries": len(rec), "record_with_doi": sum(1 for e in rec if e["doi"]),
        "bib_entries": len(bib), "bib_with_doi": sum(1 for b in bib if b["doi"]),
        "matched_by_doi": sum(1 for x in m["matched"] if x["by"] == "doi"),
        "matched_by_author_year": sum(1 for x in m["matched"] if x["by"] == "author-year"),
        "missing_from_bib": m["missing"], "doi_conflicts": m["doi_conflicts"],
        "bib_not_in_record": m["bib_not_in_record"],
        "record": [{k: e[k] for k in ("page", "first_author", "year", "doi")} for e in rec],
        "matches": m["matched"],
        "limitation": "Entries are split and parsed heuristically from the PDF text layer; an author-year match is "
                      "a candidate, not proof of the same work. The record is locked: a missing or conflicting "
                      "reference is a bib fix or an author item, never an edit of the record.",
    }


def render(r: dict) -> str:
    L = ["# OSF record references against APGI-References.bib", "",
         "Generated by `verification/python/references_check.py` (round 91). Do not edit by hand.", "",
         f"Record {r['source']} (sha256 {r['source_sha256'][:12]}…), References on pp. "
         f"{r['source_pages'][0]}–{r['source_pages'][1]}: **{r['record_entries']} entries** ({r['record_with_doi']} with a DOI). "
         f"Bib {r['bib_file']} (sha256 {r['bib_sha256'][:12]}…): {r['bib_entries']} entries ({r['bib_with_doi']} with a DOI).", "",
         f"- Matched by DOI: **{r['matched_by_doi']}**; by first author and year: **{r['matched_by_author_year']}**.",
         f"- In the record, not in the bib: **{len(r['missing_from_bib'])}**.",
         f"- DOI conflicts (same author and year, different DOI): **{len(r['doi_conflicts'])}**.",
         f"- Bib entries not cited by this record: {r['bib_not_in_record']} (the bib serves the whole series).", ""]
    if r["missing_from_bib"]:
        L += ["## In the record, not in the bib", ""]
        L += [f"- p. {e['page']}: {e['text'][:220]}" for e in r["missing_from_bib"]]
        L.append("")
    if r["doi_conflicts"]:
        L += ["## DOI conflicts", ""]
        L += [f"- p. {c['record']['page']}: {c['record']['first_author']} ({c['record']['year']}): record "
              f"{c['record']['doi']}, bib `{c['bib']}` {c['bib_doi']}" for c in r["doi_conflicts"]]
        L.append("")
    L += ["Limitation: " + r["limitation"]]
    return "\n".join(L) + "\n"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", action="append", required=True)
    ap.add_argument("--bib", required=True)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    r = build([Path(c) for c in a.corpus], Path(a.bib))
    text, md = json.dumps(r, indent=2, ensure_ascii=False) + "\n", render(r)
    if a.check:
        ok = REPORT.exists() and REPORT.read_text(encoding="utf-8") == text and DOC.read_text(encoding="utf-8") == md
        print("references-check is " + ("current" if ok else "stale: rerun references_check.py"))
        return 0 if ok else 1
    REPORT.write_text(text, encoding="utf-8", newline="\n")
    DOC.write_text(md, encoding="utf-8", newline="\n")
    print(f"wrote {REPORT.relative_to(ROOT)}: {r['record_entries']} record entries, {r['matched_by_doi']} by DOI, "
          f"{r['matched_by_author_year']} by author-year, {len(r['missing_from_bib'])} missing, "
          f"{len(r['doi_conflicts'])} DOI conflicts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
