"""B-18: Crossref-verify every DOI of the APGI bibliography and of the v1.2 drafts.

For each DOI the resolver record (Crossref, else DataCite for e.g. Zenodo DOIs) is fetched and compared
with the bibliography entry: title similarity, publication year and first-author family name. A DOI is
`verified` when it resolves and the title matches (similarity >= 0.85, or the shorter normalized title is
contained in the longer one), the year matches within one (online-first vs. issue year), and the first
author's family name matches when both sides state one. Everything else is reported with the reason.

  python check_dois.py --bib PATH [--md DIR ...] [--cache FILE] [--write]

The committed report (verification/reports/doi-check.json) holds, per DOI, the verdict and the resolver's
title, year and first author; test_dois.py checks it. Network access is needed only to regenerate it.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "verification" / "reports" / "doi-check.json"
UA = "apgi-lean-doi-check/1 (mailto:info@apgiframework.com)"
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"{}\]\[|\\]+")  # SICI DOIs contain < and >


def clean_doi(d: str) -> str:
    d = d.strip().rstrip(".,;)")
    d = re.sub(r"\\_", "_", d)
    d = d.replace("\\(", "(").replace("\\)", ")")
    if d.count("(") < d.count(")"):
        d = d.rstrip(")")
    return d.lower()


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"[{}\\$]", "", s)
    s = re.sub(r"[^a-z0-9 ]+", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def bib_entries(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    out = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)\n\}", text, re.S):
        body = m.group(3)
        def field(name):
            f = re.search(rf"(?im)^\s*{name}\s*=\s*\{{(.*?)\}}\s*,?\s*$", body, re.S)
            return f.group(1).strip() if f else None
        doi = field("doi")
        out.append({"key": m.group(2), "type": m.group(1), "doi": clean_doi(doi) if doi else None,
                    "title": field("title"), "year": field("year") or field("date"), "author": field("author")})
    return out


def md_dois(dirs: list[Path]) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for d in dirs:
        for f in sorted(d.glob("*.md")):
            text = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|=<>~^])", r"\1", f.read_text(encoding="utf-8"))  # Markdown escapes
            for m in DOI_RE.finditer(text):
                found.setdefault(clean_doi(m.group(0)), [])
                if f.name not in found[clean_doi(m.group(0))]:
                    found[clean_doi(m.group(0))].append(f.name)
    return found


def fetch(url: str) -> dict | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2 * (attempt + 1))
        except (urllib.error.URLError, TimeoutError):
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"resolver unreachable: {url}")


def resolve(doi: str, cache: dict) -> dict:
    if doi in cache:
        return cache[doi]
    q = urllib.parse.quote(doi, safe="/()")
    m = fetch(f"https://api.crossref.org/works/{q}")
    if m:
        w = m["message"]
        year = None
        for k in ("published-print", "published-online", "issued", "created"):
            dp = (w.get(k) or {}).get("date-parts") or [[None]]
            if dp[0][0]:
                year = year or dp[0][0]
        years = sorted({(w.get(k) or {}).get("date-parts", [[None]])[0][0]
                        for k in ("published-print", "published-online", "issued")} - {None})
        a = (w.get("author") or [{}])[0]
        rec = {"resolver": "crossref", "title": " ".join(w.get("title") or []), "years": years or ([year] if year else []),
               "first_author": a.get("family") or a.get("name"), "container": " ".join(w.get("container-title") or [])}
    else:
        d = fetch(f"https://api.datacite.org/dois/{q}")
        if d and d.get("data"):
            at = d["data"]["attributes"]
            c = (at.get("creators") or [{}])[0]
            rec = {"resolver": "datacite", "title": ((at.get("titles") or [{}])[0]).get("title", ""),
                   "years": [at.get("publicationYear")] if at.get("publicationYear") else [],
                   "first_author": c.get("familyName") or c.get("name"), "container": at.get("publisher", "")}
        else:
            rec = {"resolver": None}
    cache[doi] = rec
    return rec


def first_family(author: str | None) -> str | None:
    if not author:
        return None
    a = author.split(" and ")[0].strip().strip("{}")
    fam = a.split(",")[0] if "," in a else a.split()[-1]
    return norm(fam) or None


# Mismatches judged by hand: the DOI is correct, and the reason the metadata differs is stated.
ACCEPTED = {
    "10.1093/acprof:oso/9780198524588.001.0001": "same book: the DOI is the Oxford Academic online edition (1999) of the 1997 print",
    "10.1093/oso/9780198503682.001.0001": "same book: the DOI is the 1998 Oxford Classic Texts reissue of the 1961 third edition",
    "10.1201/9780203738818": "same book: the DOI is the 2017 Routledge reissue of the 1994 Chapman & Hall edition",
    "10.7551/mitpress/9780262514620.001.0001": "same book: the DOI is the 2010 MIT Press reissue of Marr (1982); the bib keeps the full subtitle",
    "10.17605/osf.io/yk29g": "self-citation: the DOI is the OSF registration itself; the bib title is a descriptive citation title",
    "10.5281/zenodo.23551315": "self-citation: the DOI is the v1.1 release record (version DOI of concept 10.5281/zenodo.21632263, per DataCite) that contains each companion document",
}
# DOIs the drafts cite that are deliberately not bibliography entries, with the reason.
DRAFT_ONLY = {
    "10.5281/zenodo.21632263": "Zenodo concept DOI (all versions) of the APGI series: an archive pointer, not a cited work",
    "10.5281/zenodo.21632264": "Zenodo release v1.0 DOI (IsVersionOf 10.5281/zenodo.21632263): an archive pointer, not a cited work",
    "10.7554/elife.111743": "work-level DOI of Goltermann et al. (2026); the bibliography holds the reviewed-preprint version DOI 10.7554/elife.111743.1",
}


def judge(entry: dict | None, rec: dict) -> tuple[str, list[str], float | None]:
    if rec.get("resolver") is None:
        return "unresolved", ["DOI does not resolve (Crossref 404, DataCite 404)"], None
    if entry is None:
        return "resolves", [], None
    why = []
    a, b = norm(entry.get("title")), norm(rec.get("title"))
    sim = difflib.SequenceMatcher(None, a, b).ratio() if a and b else None
    contained = bool(a and b and (a in b or b in a) and min(len(a), len(b)) >= 15)
    if sim is None or (sim < 0.85 and not contained):
        why.append(f"title differs (similarity {sim if sim is None else round(sim, 2)})")
    ys = [int(y) for y in rec.get("years") or [] if str(y).isdigit()]
    ey = re.search(r"\d{4}", entry.get("year") or "")
    if ey and ys and min(abs(int(ey.group(0)) - y) for y in ys) > 1:
        why.append(f"year {ey.group(0)} vs resolver {ys}")
    fa, fr = first_family(entry.get("author")), norm(rec.get("first_author") or "")
    if fa and fr and fa not in fr and fr not in fa:
        why.append(f"first author {fa!r} vs resolver {fr!r}")
    return ("verified" if not why else "mismatch"), why, sim


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bib", type=Path, required=True)
    ap.add_argument("--md", type=Path, action="append", default=[])
    ap.add_argument("--cache", type=Path, default=ROOT / ".scratch" / "doi-cache.json")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    cache = json.loads(a.cache.read_text(encoding="utf-8")) if a.cache.exists() else {}
    entries = bib_entries(a.bib)
    by_doi: dict[str, dict] = {}
    for e in entries:
        if e["doi"]:
            by_doi.setdefault(e["doi"], e)
    mdd = md_dois(a.md)
    dois = sorted(set(by_doi) | set(mdd))
    results = {}
    for i, d in enumerate(dois):
        new = d not in cache
        rec = resolve(d, cache)
        if new:
            time.sleep(0.12)
            if i % 50 == 0:
                a.cache.parent.mkdir(parents=True, exist_ok=True)
                a.cache.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
        verdict, why, sim = judge(by_doi.get(d), rec)
        if verdict == "mismatch" and d in ACCEPTED:
            verdict, why = "accepted", why + [ACCEPTED[d]]
        if verdict == "resolves" and d in DRAFT_ONLY:
            verdict, why = "draft_only", [DRAFT_ONLY[d]]
        results[d] = {"verdict": verdict, "reasons": why, "bib_key": (by_doi.get(d) or {}).get("key"),
                      "in_drafts": mdd.get(d, []), "resolver": rec.get("resolver"),
                      "resolver_title": rec.get("title"), "resolver_years": rec.get("years"),
                      "resolver_first_author": rec.get("first_author"),
                      "title_similarity": None if sim is None else round(sim, 3)}
    a.cache.parent.mkdir(parents=True, exist_ok=True)
    a.cache.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    import hashlib
    counts: dict[str, int] = {}
    for r in results.values():
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    rep = {"generated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "tool": "check_dois.py",
           "bib": {"file": a.bib.name, "sha256": hashlib.sha256(a.bib.read_bytes()).hexdigest(),
                   "entries": len(entries), "entries_with_doi": sum(1 for e in entries if e["doi"])},
           "drafts": [str(p.name) for p in a.md], "counts": counts,
           "missing_from_bib": sorted(d for d in mdd if d not in by_doi), "dois": results}
    for d, r in results.items():
        if r["verdict"] not in ("verified", "accepted", "draft_only"):
            print(f"{r['verdict'].upper():10s} {d}  [{r['bib_key']}] {'; '.join(r['reasons'])} | {r['resolver_title']!r:.90}")
    print(json.dumps(counts), f"{len(rep['missing_from_bib'])} draft DOIs not in the bib")
    if a.write:
        REPORT.write_text(json.dumps(rep, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"wrote {REPORT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
