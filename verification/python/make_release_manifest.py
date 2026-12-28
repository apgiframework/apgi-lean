"""Write verification/reports/release-manifest.json (SSOT §24.2 deliverables 2 and 10; B-11).

Records the three repositories with their pinned commits and licenses, the text/record license,
and SHA-256 of every registry file, Lean module and golden-vector file in this repository.
The DOI is that of the published v1.2 corpus (task 25); the release tag is v1.2.0 (B-11)."""
import hashlib
import json
from pathlib import Path

from registry import ROOT, SPEC_FILES, load, registry_hash


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main() -> None:
    kc = load("known-conflicts.json")
    params = load("parameters.json")
    files = [ROOT / "specification" / n for n in SPEC_FILES]
    files += sorted((ROOT / "Apgi").glob("*.lean")) + [ROOT / "Apgi.lean", ROOT / "verification" / "python" / "golden_vectors.json"]
    m = {
        "schema": "apgi-release-manifest/1",
        "framework_version": "APGI v1.2",
        "spec_version": params["spec_version"],
        "registry_hash": registry_hash(),
        "release": {"tag": "v1.2.0", "tag_commit": "3319abe5795a32da3a0ef4e3cca2a3ae82cce9eb", "doi": "10.5281/zenodo.25024109",
                    "note": "DOI of the published v1.2 corpus, to which the sources are pinned (task 25). The tag "
                            "was pushed by the author on 2026-12-28 (B-11); commits after it only record the closure.",
                    # F62, decided by Claude at the author's instruction of 2026-12-03 (round 102b): which code v1.2 cites.
                    "code_citations": [
                        {"repository": "apgiframework/apgi-implementation", "tag": "v1.2.0",
                         "commit": kc["production"]["commit"],
                         "role": "reference implementation of the SSOT v1.2 core; the commit the verification pins"},
                        {"repository": "apgiframework/apgi-lean", "tag": "v1.2.0",
                         "commit": "3319abe5795a32da3a0ef4e3cca2a3ae82cce9eb",
                         "role": "formal verification (Lean 4) and the machine-readable registry of v1.2"},
                        {"repository": "apgiframework/apgi-framework", "tag": "v1.1.0", "commit": "existing tag",
                         "role": "figure and simulation scripts the documents cite; unchanged in v1.2, so no new tag"},
                    ],
                    "code_citation_rule": ("A document cites the tag of the code that produced the statement: figure "
                                           "scripts stay at apgi-framework v1.1.0; the v1.2 core and its verification are "
                                           "cited at their v1.2.0 tags. apgi-validation is not cited (application layer, "
                                           "TC-25).")},
        # B-14: SSOT v1.2 p. 78 asks for the filing record and its source digest in this manifest.
        "osf_amendment_2": {
            "registration": "https://osf.io/yk29g", "doi": "10.17605/OSF.IO/YK29G", "filed": "2026-12-09",
            "document": "APGI-OSF-Amendment-2.pdf", "pages": 16,
            "sha256": "267f4b890219ce34e4dcbcef892b1e99087c023da827f70cf8e0b83bd531033d",
            "supplied_by": "the author, 2026-12-28 (PDF created 2026-12-10T00:45:11Z)",
            "checks": ["corrected text of errata A2-E1 to A2-E53 equals specification/hypotheses.json",
                       "DataCite record of the DOI updated 2026-12-09T23:10:07Z"],
            "limitation": "The digest is of the amendment document. The OSF page was not captured (OSF refuses "
                          "automated access), so the document was not compared with the file OSF holds. "
                          "The PDF was created 95 minutes after the last DataCite update of the DOI.",
        },
        "licenses": {"text_and_records": "CC-BY-4.0", "data": "consent-compatible access terms (per dataset)"},
        "repositories": [
            {"name": "apgiframework/apgi-lean", "commit": "3319abe5795a32da3a0ef4e3cca2a3ae82cce9eb", "license": "MIT", "license_file": "LICENSE"},
            {"name": kc["production"]["repository"], "commit": kc["production"]["commit"], "license": "MIT", "license_file": "LICENSE"},
            {"name": kc["production_secondary"]["repository"], "commit": kc["production_secondary"]["commit"], "license": "MIT", "license_file": "LICENSE"},
        ],
        "toolchain": (ROOT / "lean-toolchain").read_text(encoding="utf-8").strip(),
        "files": {str(f.relative_to(ROOT)).replace("\\", "/"): sha(f) for f in files if f.exists()},
    }
    out = ROOT / "verification" / "reports" / "release-manifest.json"
    out.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
