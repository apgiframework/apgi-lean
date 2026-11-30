"""Cross-check of the OSF per-protocol prediction tables against the hypothesis and falsification registers.

Machine task (round 91): compare, code by code, the numbers that OSF Tables 5–11 (per-protocol predictions) and
Table 19 (prediction protocols) state with those of Table 12 (falsifiable hypothesis register) and Table 17
(falsification criteria by epistemic tier and severity). All four are registered verbatim in
specification/hypotheses.json and verified against the pinned SRC-OSF PDF by extract_sources.py, so this check
reads the pinned record, not a re-extraction. The Amendment 2 errata (A2-E1 … A2-E41) are applied first: the
comparison is of the record as it will stand once Amendment 2 is filed.

Method. Every cell is split by role: confirming (Tables 5–7, 9–11 `threshold`; Table 8 and 19 `confirming`;
Table 12 `benchmark`; Table 17 `confirming`) and falsifying (`falsified_if`, `falsifying`, `falsifier`). Numeric
criteria "<quantity> <op> <number>[unit]" are extracted with one regular expression; a quantity is named by the
token before the operator, lower-cased, with any parenthesised argument dropped. For each code, role and
quantity stated in two or more tables, the sets of (op, value, unit) are compared. A difference is a *flag*.
Every flag must carry a reviewed disposition in DISPOSITIONS below: either `consistent` (the tables say the same
thing, e.g. one row merges several codes) or a finding for the author. A new or changed register cell that
raises an unreviewed flag fails test_osf_crosscheck.py. The extraction is a screen, not a parser of the
registered criteria: criteria written in words ("absence of sensory contrast effect") are not compared, and
the per-code text of every table is printed in the report for reading.

Codes are read from the `code` cell (Tables 5–11, 19), the `codes` field (Table 12, read from its Pred-ID cell)
and the `osf_crossref` cell (Table 17).

Usage: python osf_crosscheck.py [--check]
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

import registry

ROOT = registry.ROOT
REPORT = ROOT / "verification" / "reports" / "osf-table-crosscheck.json"
DOC = ROOT / "docs" / "osf-table-crosscheck.md"

PROTOCOL_TABLES = ["OSF-T5", "OSF-T6", "OSF-T7", "OSF-T8", "OSF-T9", "OSF-T10", "OSF-T11"]
ROLE_COLUMNS = {  # table → (confirming column, falsifying column)
    **{t: ("threshold", "falsified_if") for t in PROTOCOL_TABLES},
    "OSF-T8": ("confirming", "falsifying"),
    "OSF-T19": ("confirming", "falsifying"),
    "OSF-T12": ("benchmark", "falsifier"),
    "OSF-T17": ("confirming", "falsifying"),
}
LEFT = PROTOCOL_TABLES + ["OSF-T19"]
RIGHT = ["OSF-T12", "OSF-T17"]

_CODE = re.compile(r"(?<![\d.])(\d)\.([A-G])(?:\s*[–-]\s*(?:\d\.)?([A-G]))?")
_PLUS = re.compile(r"(\d)\.([A-G])((?:\s*\+\s*\d\.[A-G])+)")
_NUM = r"[−-]?\d+(?:[.,]\d+)?"
_CMP = re.compile(r"([^\s;,(]{1,24}(?:\([^)]{0,40}\))?)\s*(≥|≤|>|<|=)\s*(" + _NUM + r")\s*(%|µV|ms|s|Hz)?")

# Reviewed dispositions, keyed "code|role|quantity". `consistent` needs a reason; a finding names it (F-number) and
# is listed for the author. Written after reading every flagged cell in full (round 91).
DISPOSITIONS: dict[str, dict] = {
    "0.A|confirm|r": {"class": "consistent", "note": "Table 12 H2 states the whole 0.A–0.C gate (r > 0.35 behavioral; aINS r > 0.30); 0.A's r > 0.35 is in both."},
    "0.C|confirm|r": {"class": "consistent", "note": "Table 12 H2 states the whole 0.A–0.C gate; 0.C's aINS r > 0.30 is in both."},
    "2.C|confirm|n": {"class": "consistent", "note": "Both state n = 1,000 seeds (the extractor reads the thousands separator as a decimal comma); Table 6's n = 20 is its contrast with the Protocol 6 iEEG sample."},
    "2.C|confirm|τ": {"class": "consistent", "note": "Both confirm on median within-seed Kendall τ > 0.3; Table 6's 'τ = 0.3 is well above the detection floor' restates the bound."},
    "3.C|confirm|p": {"class": "consistent", "note": "Table 7 bounds the absent sensory-contrast effect at p > 0.20; Table 19 states the same condition in words ('absence of sensory contrast effect') without the bound. Same criterion, less specific in Table 19."},
    "5.E|falsify|bf₀₁": {"class": "consistent", "note": "Table 9 quotes the equivalence rule (BF₀₁ ≥ 6) in parentheses; both call BF₀₁ < 3 alone indeterminate."},
    "6.A|confirm|p": {"class": "finding", "finding": "F60", "note": "Table 10 attaches the occipital control (Hartigan p > 0.20) to Pred 6.A; Table 19 attaches it to Pred 6.B and instead confirms 6.A on the dip test plus a two-component mixture ΔBIC > 10, which Table 10 does not state. The registered 6.A criterion differs between the two tables (placement and the ΔBIC conjunct)."},
    "4.A|falsify|δηₚ²": {"class": "finding", "finding": "F57", "note": "Table 12 H6 falsifies Pred 4.A on 'no change … (Δηₚ² < 0.02)'; Table 17 (allostatic) counts the interaction as absorbed by arousal when the covariate *reduction* is Δηₚ² ≥ 0.02. The two Δηₚ² are different quantities under one symbol (an effect size against a reduction by covariates), and neither Table 8 nor Table 19 states a Δηₚ² criterion (both use Scenario E). The Pred 4.A re-registration (Amendment 2, R8) is the place to name one estimand."},
    "5.C|confirm|η²": {"class": "finding", "finding": "F58", "note": "Table 9 confirms Pred 5.C at η² ≥ 0.10; Table 19 at η² > 0.10. A boundary disagreement only (η² = 0.10 exactly); the locked text cannot be edited, so it is an erratum candidate for the author."},
    "6.C|falsify|τ": {"class": "consistent", "note": "Table 12 H12 states the AC1 falsifier τ < 0.20 (BF₀₁ ≥ 3); Tables 10 and 19 state the same falsifier and add the inconclusive band 0.20 ≤ τ < 0.40, whose upper edge is the τ < 0.40 read here."},
    "7.G|confirm|δr²": {"class": "finding", "finding": "F59", "note": "Table 12 H14 covers Pred 7.A and 7.G in one row and states only the 7.A criterion (four-group and patient-only cross-validated McFadden ΔR² ≥ 0.05, BCa lower bound > 0). Tables 11 and 19 confirm 7.G (the Amendment 1 confirmatory primary) on LRT p < 0.048, with ΔR² = 0.05 as the smallest effect of interest that is reported, not a confirmation bound. Table 12 therefore does not state the registered decision criterion of its own confirmatory primary."},
}


def codes_of(s: str) -> list[str]:
    out = set()
    for m in _CODE.finditer(s):
        a, b = m.group(2), m.group(3) or m.group(2)
        out.update(f"{m.group(1)}.{chr(c)}" for c in range(ord(a), ord(b) + 1))
    for m in _PLUS.finditer(s):
        out.update(re.findall(r"\d\.[A-G]", m.group(3)))
    return sorted(out)


def corrected_registers() -> dict[str, dict]:
    """Registers keyed by table id, with every Amendment 2 erratum applied to its cell (one exact match each)."""
    h = registry.load("hypotheses.json")
    regs = {r["table"]["id"]: {"table": r["table"], "rows": [dict(x) for x in r["rows"]]} for r in h["registers"]}
    applied = []
    for e in h["errata"]:
        reg, row = regs.get(e["register"]), e.get("row")
        if not reg or not row or not e.get("column"):
            continue
        (r,) = [x for x in reg["rows"] if x["id"] == row]
        cell = r.get(e["column"]) or ""
        assert cell.count(e["registered"]) >= 1, e["id"]
        r[e["column"]] = cell.replace(e["registered"], e["corrected"], 1)
        applied.append(e["id"])
    return regs, applied


def collect(regs: dict) -> dict:
    """code → role → table label → (row id, text)."""
    src: dict = collections.defaultdict(lambda: {"confirm": {}, "falsify": {}})
    def put(codes, label, row, table):
        ccol, fcol = ROLE_COLUMNS[table]
        for c in codes:
            src[c]["confirm"][label] = (row["id"], row.get(ccol) or "")
            src[c]["falsify"][label] = (row["id"], row.get(fcol) or "")
    for t in LEFT:
        for row in regs[t]["rows"]:
            put(codes_of(row["code"]), t, row, t)
    for row in regs["OSF-T12"]["rows"]:
        put(row.get("codes") or [], f"OSF-T12 {row['h']}", row, "OSF-T12")
    for row in regs["OSF-T17"]["rows"]:
        put(codes_of(row["osf_crossref"]), f"OSF-T17 {row['id']}", row, "OSF-T17")
    return src


def criteria(text: str) -> set[tuple[str, str, float, str]]:
    out = set()
    for m in _CMP.finditer(text.replace(" ", " ").replace(" ", " ")):
        k = re.sub(r"\(.*\)", "", m.group(1)).strip("*:").lower()
        out.add((k, m.group(2), float(m.group(3).replace("−", "-").replace(",", ".")), m.group(4) or ""))
    return out


def flags(src: dict) -> list[dict]:
    out = []
    for c in sorted(src):
        for role in ("confirm", "falsify"):
            tabs = src[c][role]
            if len(tabs) < 2:
                continue
            per = collections.defaultdict(dict)
            for t, (_, text) in tabs.items():
                for k, op, v, u in criteria(text):
                    per[k].setdefault(t, set()).add((op, v, u))
            for k, by in sorted(per.items()):
                if len(by) >= 2 and len({frozenset(x) for x in by.values()}) > 1:
                    key = f"{c}|{role}|{k}"
                    out.append({"key": key, "code": c, "role": role, "quantity": k,
                                "values": {t: sorted([op, v, u] for op, v, u in x) for t, x in by.items()},
                                "disposition": DISPOSITIONS.get(key)})
    return out


def build() -> dict:
    regs, applied = corrected_registers()
    src = collect(regs)
    fl = flags(src)
    cover = {c: {"tables": sorted({t.split()[0] for t in src[c]["confirm"]}),
                 "in_T12": any(t.startswith("OSF-T12") for t in src[c]["confirm"]),
                 "in_T17": any(t.startswith("OSF-T17") for t in src[c]["confirm"])} for c in sorted(src)}
    return {
        "schema": "apgi-osf-table-crosscheck/1",
        "purpose": "Round 91 machine task: OSF Tables 5–11 and 19 against Tables 12 and 17, numbers per code, "
                   "read from the pinned register records with the Amendment 2 errata applied.",
        "errata_applied": applied,
        "codes": len(src),
        "codes_in_T12_or_T17": sum(1 for v in cover.values() if v["in_T12"] or v["in_T17"]),
        "coverage": cover,
        "flags": fl,
        "unreviewed": [f["key"] for f in fl if not f["disposition"]],
        "stale_dispositions": sorted(set(DISPOSITIONS) - {f["key"] for f in fl}),
        "findings": sorted({d["finding"] for d in DISPOSITIONS.values() if d["class"] == "finding"}),
        "text": {c: {r: {t: {"row": rid, "text": txt} for t, (rid, txt) in v.items()} for r, v in src[c].items()}
                 for c in sorted(src)},
    }


def render(rep: dict) -> str:
    L = ["# OSF prediction tables against the hypothesis and falsification registers", "",
         "Generated by `verification/python/osf_crosscheck.py` (round 91). Do not edit by hand.", "",
         f"Records: OSF Tables 5–11, 19 (per-protocol and prediction-protocol criteria) against Tables 12 and 17, "
         f"as registered in specification/hypotheses.json, with {len(rep['errata_applied'])} Amendment 2 errata applied. "
         f"{rep['codes']} prediction codes; {rep['codes_in_T12_or_T17']} of them also appear in Table 12 or 17.", "",
         "Numeric criteria are extracted per code and role (confirming, falsifying) and compared where two or more "
         "tables state the same quantity. Criteria in words are not compared; the per-code text is in the JSON report.", "",
         f"**Flags: {len(rep['flags'])}; unreviewed: {len(rep['unreviewed'])}; findings for the author: "
         f"{', '.join(rep['findings']) or 'none'}.**", ""]
    for f in rep["flags"]:
        d = f["disposition"] or {"class": "UNREVIEWED", "note": ""}
        tag = d["class"] if d["class"] != "finding" else f"finding {d['finding']}"
        vals = "; ".join(f"{t}: " + ", ".join(f"{op} {v:g}{u}" for op, v, u in x) for t, x in f["values"].items())
        L += [f"- **Pred {f['code']}**, {f['role']}, `{f['quantity']}` ({tag}). {vals}. {d['note']}"]
    L += ["", "## Coverage", ""]
    for c, v in rep["coverage"].items():
        L.append(f"- Pred {c}: " + ", ".join(v["tables"]))
    return "\n".join(L) + "\n"


def main(argv: list[str]) -> int:
    rep = build()
    text = json.dumps(rep, indent=2, ensure_ascii=False) + "\n"
    md = render(rep)
    if "--check" in argv:
        ok = REPORT.exists() and REPORT.read_text(encoding="utf-8") == text and DOC.exists() \
            and DOC.read_text(encoding="utf-8") == md
        print("osf-table-crosscheck is " + ("current" if ok else "stale: rerun osf_crosscheck.py"))
        return 0 if ok else 1
    REPORT.write_text(text, encoding="utf-8", newline="\n")
    DOC.write_text(md, encoding="utf-8", newline="\n")
    print(f"wrote {REPORT.relative_to(ROOT)} and {DOC.relative_to(ROOT)}: {len(rep['flags'])} flags, "
          f"{len(rep['unreviewed'])} unreviewed, findings {rep['findings']}")
    for k in rep["unreviewed"]:
        print("  UNREVIEWED", k)
    for k in rep["stale_dispositions"]:
        print("  STALE DISPOSITION", k)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
