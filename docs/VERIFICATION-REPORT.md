# APGI formal verification: report (round 84, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 bb7dbab2… (round 80's draft plus the author's e-mail decision D16).
Production code is checked through pinned cross-tests: apgi-implementation at **7ec6313** (run here
at 1078826, which adds only a lint fix) and apgi-validation at 604a3d9. The locked OSF
pre-registration (v1.1, Amendment 1) is checked through its sha256-pinned PDF; the published v1.1
corpus through the committed Zenodo deposit manifest (10.5281/zenodo.23551315, 20 files).

Round 84 delta (details in docs/REMAINING-TASKS.md): OSF Table 3 (protocol-specific sample sizes
and exclusion criteria, pp. 18–22) and seven exclusion and data-admissibility passages (§4.2.1,
§4.3.2, the Protocol 1 and 6 gates, the Protocol 1 threshold, the Protocol 4 gating, the Protocol 6
exclusion thresholds) registered and verified, one record per sentence (TC-26, seventh slice);
every power statement of Table 3 recomputed; six divergences inside the locked record found and
pinned (F40–F45, author). No theorem, equation value or parameter value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(de80056).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned; CI is green on origin/main (de80056).
12 of the 18 SSOT release blockers are closed. Of the 6 open, 4 wait on the author (B-11, B-13,
B-14, B-16) and 2 on external people (B-07, B-17). 10 of the 20 v1.1 deposit files have a v1.2
draft, and every draft scans with 0 uncited corpus-pattern hits. TC-25 is not implemented, TC-01
waits on approvals, and TC-21 (10 files without a draft) and TC-26 (the methods) are partial. The
locked record's admissibility rules disagree with themselves in two places that change who is
analysed (F40, F41); Amendment 2 should resolve them before data collection. The two round-84
commits are local and unpushed.

## 2. Evidence

This PC (Windows, Python 3.12.9, numpy 2.1.3, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final tree:
- `make_ssot_tables.py`: both SSOT copies current (SSOT unchanged, bb7dbab2…).
- `ssot_locators.py --write`: **240 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: **20 deposit files, 10 with a v1.2 draft; 0 uncited hits in the drafts; 0 pin problems**.
- Extraction: **268 verified, 0 failed** (start of round: 231); Table 3 and the seven rule passages verified on the first full pass.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems; the parallel build passed (no module-by-module fallback this round).
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **519 passed, 1 skipped** (start of round: 469 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- Table 3 power statements: **14 of 14 recompute** to their stated precision (exact noncentral t, Fisher z, one-df F; the design read for each is named in test_admissibility.py).
- Planted faults on the round-84 registers: **12 of 12 caught** on the real pinned text layer (a changed threshold, amplitude or window; a relabelled clause; a Table 3 cell edit in a split row; a dropped, swapped or invented sentence; E098 removed from the glyph map; the bullet prefix removed; a wrong end page; a moved split point); seven kinds also on a synthetic text layer in CI.
- Clean clone of b64da20 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **492 passed, 28 skipped** (520 in all, as locally: 519 + 1).

CI: apgi-lean origin/main **de80056 (round 83): all five check runs succeeded** (Lean build and axiom
audit, Python 3.11 and 3.12, apgi-validation cross-check, verification report; 29 Nov 06:32–06:34
UTC), read from the GitHub check-runs API. apgi-implementation 1078826 green (run 46172623145). The
round-84 commits are not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules**; all axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented).
- Conformance tests: **22 pass, 3 partial (TC-01 approvals, TC-21 release corpus, TC-26 methods), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF record registered and PDF-verified: **6 of the 6** tables named in TC-26 (12, 13, 15, 16, 17, 19), **the Appendix E concordance, Table 3 and the exclusion and data-admissibility rules** (7 passages, 21 records); the methods remain.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 422 (61a).
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **The exclusion and admissibility rules are part of the mirrored record.** Table 3 (8 rows,
   three split by page breaks) and seven passages, 21 records, each passage reproduced between two
   anchors with nothing dropped or added; the v1.2 draft equals each. The prose shape needed no
   verifier change, only an empty header.
2. **The numbers agree.** The participant gate is "> 30%" in all eleven records that state it, the
   amplitude criterion 150 µV in all five, the online ±200 µV always an alert; Table 3's sample
   sizes are Table 12's Min n cells; all 14 power statements of Table 3 recompute.
3. **The wording does not.** Six divergences in the locked record (F40–F45): two change who is
   analysed (Protocol 6 counts different trials toward the 30%; Protocol 4 gates per session in a
   crossover), four are local (a wrong section reference, "no further trimming" against §4.2.1's
   artifact detection, 64 enrolled for 15% attrition, the gate named for three protocols in
   Table 3). Each is pinned by a test with the record's own words.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Tables 3, 12, 13, 15, 16, 17, 19, Appendix E and the exclusion and admissibility rules are
  registered. The methods are not, and no analysis code is compared against the record (TC-26
  remainder, application layer).
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none of them carries an uncited hit).
- The Competing-Theories draft is a pandoc conversion of the v1.1 .docx; its words were compared
  with the deposit PDF, its layout was not.
- Author items: two multi-scale integration forms (F36); Competing-Theories uₜ (F37); Table 17 vs
  Table 15 severity (F38); Table 15 thresholds missing from Table 19 (F39); the admissibility
  rules (F40–F45).
- Table 3's power statements are recomputed under textbook designs that the test names; the
  record states the design only for Protocols 0 and 3.
- The cited-mention rule accepts any match within 160 characters of its own pattern ID.
- The locked record contradicts itself on severity tiers and on H5's codes (1.F; 3.C and 3.D
  under H5, and 3.C missing from Appendix E's H5; 6.A–6.C via Table 17); decided for 1.F and H5,
  open until OSF Amendment 2 is filed.
- OP-V12 is a declared design operating point; r_max is not fitted (B-13).
- Glyph assignments for private-use code points in the pinned OSF PDF rest on context. Only those
  for characters that squash keeps (":", "+", "±", "~", "<", ">", "≈", "↔", "’") can change a result; the
  others document the reading.
- Register cells are compared after squashing whitespace, brackets and dashes, so a dash or
  bracket difference between draft and PDF is not seen.
- The draft-dependent checks run only where the untracked drafts exist; extraction and the
  v1.1 scan only where the corpus and the deposit folder exist.
- Twin tests check float behaviour of the reference code; where a theorem's claim is strict, the
  strictness is checked exactly (round 83) or under a stated tolerance.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; no theorem
  connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main de80056 equalled local main at the start; working tree clean; CI green.
- **Defects the tools caught:** none in this repository's code, proofs or tests. The cross-checks
  found the six record divergences F40–F45; the power recomputation found no numeric error.
- **Planted faults:** as in §2.
- **Clean clone of b64da20:** as in §2; the eight extra skips are the v1.2-draft comparisons.
- **Lake:** the parallel build passed this round.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-84
commits; F40–F45 are readings of the record's text, which the author confirms or rejects; the
second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 83 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 94 → 94 → 94
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 89 → 89 → 89
- Testing 98 → 98 → 98
- Reproducibility 96 → 96 → 96
- Documentation 96 → 96 → 96
- Publication readiness 81 → 81 → 81
- **Overall 94 → 94 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean (two commits); F40 and F41 (who is analysed in Protocols 6 and 4), then
  F42–F45, in Amendment 2 or the v1.2 draft; F36 (multi-scale integration form); F38 and F39; F37;
  the Supplementary symbol mapping; O1 (stale SSOT copies outside the repo); confirm task 22 (F31);
  carry-forward or revision for the 10 deposit files without a draft; file Amendment 2 (B-14);
  approve records (61a); release steps (B-11, B-16); fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: the methods (TC-26).
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
