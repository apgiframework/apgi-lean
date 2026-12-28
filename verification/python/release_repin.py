"""Release re-pin record (B-16, tasks 23 and 25): the source pins against the published v1.2 deposit.

Task 23 asks for file names without "Version 1.0"; task 25 asks to re-hash every pinned source and to re-source the
SSOT-only parameter rows to the published v1.2 Mathematical Specification or Notation Appendix. Round 92 planned the
work from the v1.2 drafts; it was applied on 2026-12-28 from the published files (DOI 10.5281/zenodo.25024109). This
script records the result from the registry alone, so CI checks it:

- Pins: every document pin is a file of the v1.2 deposit (verification/data/zenodo-v1.2-SHA256SUMS.txt) and names it.
- Rows: each of the 44 rows that rested only on the unpublished SSOT draft is either re-sourced to a published
  Notation Appendix or Mathematical Specification statement, or keeps the published SSOT v1.2 with a stated reason.
  The rule: a row moves only when the document states what the row registers. No registry value was changed.
- `--release DIR` hashes the deposit files in DIR and lists each pin as SAME or REPIN. It writes nothing.

Usage: python release_repin.py [--check] [--release DIR]
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import registry
from release_corpus import SUMS_V12 as SUMS, parse_sums

ROOT = registry.ROOT
REPORT = ROOT / "verification" / "reports" / "release-repin-plan.json"
DOC = ROOT / "docs" / "release-repin-plan.md"
SSOT = "SRC-SSOT-V12D"
RE_SOURCED = ("mu_0", "eta_pred", "g_ACh", "gamma_V", "gamma_A_M", "c_2", "tau_0_geo", "k_geo", "w_level", "kappa_down",
              "kappa_nn", "a_cusp", "alpha_psy", "alpha_DFA", "m_Psi", "alpha_psy_log")
PLANNED = "planned 2026-11-30 to keep the SSOT: neither document writes the symbol"
NO_DEFAULT = "the Notation Appendix states the range but not the registered value"
SIGN = "the documents state a sign bound that the registry and the SSOT do not carry (author)"
# Rows that keep the published SSOT, with the reason found when the published files were read.
KEPT = {
    **{k: PLANNED for k in ("Sigma_0", "u_max", "tau_u", "tau_fac", "kappa_syn", "r_HIGH", "err_gate", "kappa_pop",
                            "kappa_beh", "protocol_seeds")},
    **{k: NO_DEFAULT for k in ("tau_ref", "delta_ref", "gamma_psi", "kappa_up")},
    "T_ant": "the Notation Appendix gives T_ant = 0 as the reactive case, not as the registered value",
    **{k: SIGN for k in ("c_1", "c_3", "gamma_M_theta", "gamma_A_theta")},
    "tau_min": "the documents give 50 ms, the SSOT participant-estimated (author)",
    "tau_max": "the documents give about 6 months, the SSOT participant-estimated (author)",
    "Pi_bar": "the published text layer garbles the overbar, so no quote identifies the symbol",
    "h_hier": "no statement of the [0, 1] range found in either document",
    "C_down_tau_Pi": "neither document states the range of the dimensionless product",
    "C_up_tau_Pi": "neither document states the range of the dimensionless product",
    "N_res": "the documents give N ≈ 10³, not the registered lower bound",
    "u_0": "the documents state no positivity bound for the scale",
    "lambda_lapse": "neither document states the [0, 0.05] range",
}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pins(manifest: dict, sums: dict[str, str]) -> list[dict]:
    """Every pinned document, the v1.2 deposit file it is, and the sha256 it replaced (null when unchanged)."""
    by_sha = {v: k for k, v in sums.items()}
    out = []
    for s in manifest["sources"]:
        if not s.get("sha256"):
            continue
        dep = by_sha.get(s["sha256"])
        out.append({"source": s["id"], "sha256": s["sha256"], "file": s["file"], "deposit_file": dep,
                    "ok": dep is not None and s["file"] == dep,
                    "previous_sha256": s.get("previous", {}).get("sha256") or s.get("draft_sha256")})
    return out


def rows() -> list[dict]:
    P = {p["id"]: p for p in registry.load("parameters.json")["parameters"]}
    out = []
    for i in sorted((*RE_SOURCED, *KEPT), key=list(P).index):
        p = P[i]
        out.append({"id": i, "symbol": p["symbol"], "source": p["source"],
                    "evidence": sorted({(e["source"], e["page"]) for e in p["evidence"]}),
                    "outcome": "re-sourced" if i in RE_SOURCED else "keeps the published SSOT", "reason": KEPT.get(i)})
    return out


def build() -> dict:
    manifest = registry.load("source-manifest.json")
    ps, rs = pins(manifest, parse_sums(SUMS.read_text(encoding="utf-8"))), rows()
    return {
        "schema": "apgi-release-repin-plan/2",
        "purpose": "B-16 tasks 23 and 25: the pins and the formerly SSOT-only rows against the published v1.2 deposit.",
        "deposit_doi": manifest["release"]["doi"],
        "applied": "2026-12-28",
        "pins": ps,
        "pins_open": [p["source"] for p in ps if not p["ok"]],
        "rows": rs,
        "counts": {"rows": len(rs), "re_sourced": len(RE_SOURCED), "keep_ssot": len(KEPT)},
    }


def render(r: dict) -> str:
    c = r["counts"]
    L = ["# Release re-pin record (B-16, tasks 23 and 25)", "",
         "Generated by `verification/python/release_repin.py`. Do not edit by hand.", "",
         f"**Pins (applied {r['applied']}): {len(r['pins']) - len(r['pins_open'])} of {len(r['pins'])} document pins are "
         f"files of the published v1.2 deposit (DOI {r['deposit_doi']}) and name them.** "
         f"Open: {', '.join(r['pins_open']) or 'none'}.", "",
         f"**Rows: of the {c['rows']} parameter rows that rested only on the unpublished SSOT draft, {c['re_sourced']} are "
         f"re-sourced to the published Notation Appendix or Mathematical Specification and {c['keep_ssot']} keep the "
         "published SSOT v1.2.** A row moves only when the document states what the row registers. No registry value "
         "was changed.", "", "## Pins", ""]
    for p in r["pins"]:
        was = f"was {p['previous_sha256'][:12]}…" if p["previous_sha256"] else "unchanged"
        L.append(f"- {p['source']}: {p['deposit_file'] or 'not a v1.2 deposit file'} ({p['sha256'][:12]}…; {was})")
    L += ["", "## Re-sourced rows", ""]
    for x in r["rows"]:
        if x["reason"] is None:
            L.append(f"- `{x['id']}` ({x['symbol']}): " + "; ".join(f"{s} p. {n}" for s, n in x["evidence"]))
    L += ["", "## Rows that keep the published SSOT", ""]
    for x in r["rows"]:
        if x["reason"]:
            L.append(f"- `{x['id']}` ({x['symbol']}): {x['reason']}")
    L += ["", "To check the pins against a download of the deposit: "
          "`python verification/python/release_repin.py --release <v1.2 deposit folder>`."]
    return "\n".join(L) + "\n"


def release_diff(folder: Path) -> list[str]:
    out = []
    for s in registry.load("source-manifest.json")["sources"]:
        if not s.get("sha256"):
            continue
        f = folder / s["file"]
        if not f.exists():
            out.append(f"MISSING {s['id']}: {f.name} not in {folder}")
            continue
        h = sha256(f)
        out.append(("SAME    " if h == s["sha256"] else "REPIN   ") + f"{s['id']}: {f.name} {h}")
    return out


def main(argv: list[str]) -> int:
    if "--release" in argv:
        lines = release_diff(Path(argv[argv.index("--release") + 1]))
        print("\n".join(lines))
        return 0 if all(x.startswith("SAME") for x in lines) else 1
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
    print(f"wrote {REPORT.relative_to(ROOT)} and {DOC.relative_to(ROOT)}: {len(rep['pins'])} pins, open "
          f"{rep['pins_open']}; {rep['counts']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
