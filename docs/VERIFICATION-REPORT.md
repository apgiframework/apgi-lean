# APGI formal verification: report (round 86, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 7f96da0b… (221a5f91… with its registry-derived tables regenerated
from this round's registry). Production code is checked through pinned cross-tests:
apgi-implementation at **7ec6313** (run here at 1078826, which adds only a lint fix) and
apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is checked through
its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo deposit manifest
(10.5281/zenodo.23551315, 20 files).

Round 86 delta (details in docs/REMAINING-TASKS.md): the rest of the locked record is registered.
Tables 1, 2, 4–11, 14, 18 and 20–23 are cell registers (169 rows), and the front matter, §1–§2 and the
§5, §6 and Appendix D headings are prose registers (260 records). Every table of the record is now
registered, and the record is registered from p. 1 to the end of Appendix E without a gap. TC-26
passes on the record side. Cross-checks between tables found seven places where the record
disagrees with itself or with SSOT v1.2 (F46–F52); they are reported for the author, not resolved.
No theorem, equation value or parameter value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(05952a6).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned. CI is green on origin/main (05952a6,
round 85). 12 of the 18 SSOT release blockers are closed. Of the 6 open, 4 wait on the author
(B-11, B-13, B-14, B-16) and 2 on external people (B-07, B-17). 10 of the 20 v1.1 deposit files
have a v1.2 draft, and every draft scans with 0 uncited corpus-pattern hits. Conformance: 23 of 26
pass; TC-01 waits on approvals, TC-21 on the 10 missing drafts, and TC-25 is not implemented
(application layer). The locked record is now mirrored in full, and the mirror shows seven
disagreements (F46–F52) that the author must settle before Amendment 2 is filed; two of them
(F46 Pred 1.B, F47 Pred 7.B) change which result counts as falsification. The round-86 commits are
local and unpushed.

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final registry (09:38–10:01 ET;
traceability, approval list, pytest and make_report rerun 10:03–10:06 after a fix to make_traceability.py):
- `make_ssot_tables.py`: SSOT tables rewritten from the registry and re-pinned (221a5f91… → 7f96da0b…); the conformance line now reads 23 pass, 2 partial, 1 not implemented.
- `ssot_locators.py --write`: **240 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: **20 deposit files, 10 with a v1.2 draft; 0 uncited hits in the drafts; 0 pin problems**.
- Extraction: **2,138 verified, 0 failed** (start of round: 1,687): 98 parameters, 8 bridge and observable records, 2,032 prediction-register records.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems; parallel build, no fallback.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **638 passed, 1 skipped** (start of round: 589 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- make_report (`--lean-ok`): 198 theorems axiom-audited; 457 of 458 test functions passed (one skipped); pilot criteria 6 of 7 (the seventh is the CI run itself).
- Planted faults on the real pinned text layer: **17 of 17 caught** (a changed threshold, scenario order, software version, frequency band, prior, bound or deadline; a dropped row; an invented sentence; a cell planted on Table 14's caption-only page; text planted before the end anchor that opens Table 5's last page; a split row moved one word; '≥' removed from a text-layer map; an end anchor moved inside a table; a heading edited); three registers also on a synthetic layer in CI.
- Clean clone of f1c0d48 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **587 passed, 52 skipped** (639 in all, as locally; 20 more skips than round 85, exactly the round-86 draft comparisons).

CI: apgi-lean origin/main **05952a6 (round 85): all five check runs succeeded** (Lean build and axiom
audit, Python 3.11 and 3.12, apgi-validation cross-check, verification report), read from the GitHub
check-runs API at the start of this round. apgi-implementation 1078826 green (run 46172623145). The
round-86 commits are not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules**; all axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (**38 pass**, 2 partial, 3 open, 1 not implemented).
- Conformance tests: **23 pass, 2 partial (TC-01 approvals, TC-21 release corpus), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF record registered and PDF-verified: **all 23 tables** (Tables 3, 12, 13, 15, 16, 17, 19 and Appendix E from earlier rounds; Tables 1, 2, 4–11, 14, 18, 20–23 this round) and **all prose from p. 1 to the end of Appendix E** (81 prose registers: 7 from round 84, 68 from round 85, 6 this round), in six sections without a gap. Not registered: the References.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 2,202 (61a); errata: 8, Proposed.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **The whole locked record is mirrored.** 429 new records reproduce their tables and passages
   on their pinned pages; with the earlier slices, every table and every paragraph from the title
   page to the end of Appendix E has a verified record, and consecutive registers meet without a
   gap. Two page-boundary shapes (a caption that closes a page, an end anchor that opens one) are
   handled once in the segmenter and tested, rather than per table.
2. **The per-protocol tables agree with the registers in their codes.** Tables 5–11 list exactly
   the Table 19 codes in the same order and exactly the Table 15 codes. Table 14 is the §3.5.2
   scenario partition. Tables 2, 3, 4, 18 and 19 name the same eight protocols. Table 23 states
   the registry's θ₀ band and default, θ_floor, γ_sig and τ_θ ranges and the α_psy floor.
3. **They disagree in seven decision rules or notations** (F46–F52; docs/REMAINING-TASKS.md
   lists each with the words that state it and a suggested reading). The two HIGH items: Pred 1.B
   is falsified by a nonsignificant interaction in Table 5 and §7 but not in Table 19 (F46); Pred
   7.B is one estimand in Tables 11 and 15 and §7 but two in Table 19, whose primary falsifier is a
   nonsignificant group difference (F47). Against SSOT v1.2: the record gives κ the band SSOT
   assigns to κ_syn (F51), and its reduced-model precision equation carries a restoring term
   ρ_Π·Πⁱ_opt that EQ-PREC-ODE-1 lacks (F52, checked exactly).

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- F46–F52 are readings of the record that the author confirms or rejects; none is registered as
  an erratum. The errata A2-E1…A2-E8 are not filed; A2-E3 waits for the author's confirmation.
- No analysis code is compared against the record (application layer, TC-25).
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none carries an uncited hit).
- Author items: F36, F37, F38, F39; the Supplementary symbol mapping; O1; F31.
- Records are compared with the PDF after squashing whitespace, brackets and dashes, so a dash or
  bracket difference is not seen. Glyph assignments rest on context; only those for characters
  squash keeps can change a result, and the cell match confirms each of those used this round.
- The builders (.scratch/r86) are local and untracked; the committed extraction report and the
  tests carry the result.
- The draft-dependent checks run only where the untracked drafts exist; extraction and the v1.1
  scan only where the corpus and the deposit folder exist.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; OP-V12 a
  declared design point (B-13); no theorem connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main 05952a6 equalled local main at the start; working tree clean; CI green.
- **Defects the tools caught:** none in the existing code, proofs or tests. In this round's own
  work: make_traceability.py lacked a rendering branch for Tables 1 and 2 (the routine's
  traceability step failed and pytest's traceability-current test with it; fixed and rerun). Before
  merge, the builders' verification rejected four first-pass registers (an end anchor that recurs in
  three Table 1 cells, a start anchor that recurs earlier on p. 142, and the two page-boundary
  shapes), each fixed at the builder or in the segmenter, not in a record.
- **Planted faults:** as in §2.
- **Clean clone:** as in §2.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-86
commits; the cross-check of Tables 5–11 against Table 19 compares numbers, not wording; the
second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 85 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 94 → 94 → 94
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 89 → 89 → 89
- Testing 98 → 98 → 98
- Reproducibility 96 → 96 → 96
- Documentation 96 → 96 → 96
- Publication readiness 82 → 82 → 82
- **Overall 94 → 94 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; decide F46–F52 (or instruct Claude to draft them as errata A2-E9 onward);
  confirm A2-E3; F36; F38 and F39; F37; the Supplementary symbol mapping; O1; confirm task 22 (F31);
  carry-forward or revision for the 10 deposit files without a draft; file Amendment 2 (B-14);
  approve records (61a); release steps (B-11, B-16); fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: F46–F52 as errata once instructed; Tables 5–11 and 19 against Tables 12
  and 17; the References against APGI-References.bib.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
