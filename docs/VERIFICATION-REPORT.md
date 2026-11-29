# APGI formal verification: report (round 83, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 bb7dbab2… (round 80's draft plus the author's e-mail decision D16).
Production code is checked through pinned cross-tests: apgi-implementation at **7ec6313** (run here
at 1078826, which adds only a lint fix) and apgi-validation at 604a3d9. The locked OSF
pre-registration (v1.1, Amendment 1) is checked through its sha256-pinned PDF; the published v1.1
corpus through the committed Zenodo deposit manifest (10.5281/zenodo.23551315, 20 files).

Round 83 delta (details in docs/REMAINING-TASKS.md): OSF Appendix E (the hypothesis ↔
prediction-code concordance, 15 items, pp. 147–148) registered and verified (TC-26, sixth slice)
and cross-checked against Tables 12, 13, 15 and 19; a latent flaky twin test fixed (float
underflow in `test_drive_term_monotone_iff`, found by the clean-clone audit); verify_all rebuilds
Lean module by module when the parallel build fails on this PC. CI confirmed green on the last two
pushes. No new author finding. No theorem, equation value or parameter value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(b520dcf).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned; CI is green on origin/main (b520dcf).
12 of the 18 SSOT release blockers are closed. Of the 6 open, 4 wait on the author (B-11, B-13,
B-14, B-16) and 2 on external people (B-07, B-17). 10 of the 20 v1.1 deposit files have a v1.2
draft, and every draft scans with 0 uncited corpus-pattern hits. TC-25 is not implemented, TC-01
waits on approvals, and TC-21 (10 files without a draft) and TC-26 (exclusion and admissibility
rules, methods) are partial. The four round-83 commits are local and unpushed.

## 2. Evidence

This PC (Windows, Python 3.12.9, numpy 2.1.3, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final tree:
- `make_ssot_tables.py`: both SSOT copies current (SSOT unchanged, bb7dbab2…).
- `ssot_locators.py --write`: **240 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: **20 deposit files, 10 with a v1.2 draft; 0 uncited hits in the drafts; 0 pin problems**.
- Extraction: **231 verified, 0 failed** (start of round: 215); OSF Appendix E verified on both pages.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems. The parallel build failed twice this round ("failed to read file … .olean", no elaboration error, in four untouched modules); each module built alone, then the library, completed; the routine's build then passed.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **469 passed, 1 skipped** (start of round: 453 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- Planted faults on the Appendix E register: on the real pinned text layer, a changed number, a dropped item, swapped items, removed prefixes and H5 "corrected" to 3.A–3.D each fail extraction; on a synthetic text layer (in CI), the same kinds plus a missing "↔", a repeated-header declaration and a split item.
- Clean clone of 52372d8 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **450 passed, 20 skipped** (470 in all, as locally: 469 + 1).

CI: apgi-lean origin/main **b520dcf: all five check runs succeeded** (Lean build and axiom audit,
Python 3.11 and 3.12, apgi-validation cross-check, verification report; 29 Nov 03:10 UTC);
**77bc571 (round 81) likewise** (02:01 UTC). Read from the GitHub check-runs API. apgi-implementation
1078826 green (run 46172623145). The round-83 commits are not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules**; all axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented).
- Conformance tests: **22 pass, 3 partial (TC-01 approvals, TC-21 release corpus, TC-26 rules and methods), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF record registered and PDF-verified: **6 of the 6** tables named in TC-26 (12, 13, 15, 16, 17, 19) **plus the Appendix E concordance**; the exclusion and admissibility rules and the methods remain.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 393 (61a).
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **Appendix E is part of the mirrored record.** 15 items, verified against the pinned PDF on
   both pages with nothing dropped or added; the v1.2 draft's list equals it. The register shape
   needed two opt-in options of the existing verifier, not a second one.
2. **The concordance agrees with the tables, with one known exception.** Every H number, every
   code-less target and every number it states matches Tables 12, 13, 15 and 19. H5 lists
   3.A, 3.B, 3.D where Table 12 lists 3.A–3.D: the third reading already named in
   KC-OSF-TIER-H5 and corrected by the author's 2026-11-27 decision in Amendment 2. It is now an
   exact machine-checked set.
3. **One twin test could fail at random, and now cannot.** `test_drive_term_monotone_iff` asserted
   a strict float inequality that underflow can turn into a tie (p₂ = 5·10⁻³²⁴); the theorem
   over ℝ is unaffected. The strict claim is now checked on exact rationals of the same inputs,
   and the float twin is checked to be the correctly rounded product.
4. **CI agrees with the local routine** on the last two pushes, the first CI result a session
   has confirmed.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Tables 12, 13, 15, 16, 17, 19 and Appendix E are registered. The exclusion and
  data-admissibility rules and the methods are not, and no analysis code is compared against the
  record (TC-26 remainder, application layer).
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none of them carries an uncited hit).
- The Competing-Theories draft is a pandoc conversion of the v1.1 .docx; its words were compared
  with the deposit PDF, its layout was not.
- Author items: two multi-scale integration forms (F36); Competing-Theories uₜ (F37); Table 17 vs
  Table 15 severity (F38); Table 15 thresholds missing from Table 19 (F39).
- The cited-mention rule accepts any match within 160 characters of its own pattern ID.
- The locked record contradicts itself on severity tiers and on H5's codes (1.F; 3.C and 3.D
  under H5, and 3.C missing from Appendix E's H5; 6.A–6.C via Table 17); decided for 1.F and H5,
  open until OSF Amendment 2 is filed.
- OP-V12 is a declared design operating point; r_max is not fitted (B-13).
- Glyph assignments for private-use code points in the pinned OSF PDF rest on context. Only those
  for characters that squash keeps (":", "+", "±", "~", "<", "↔", "’") can change a result; the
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

- **Baseline.** origin/main b520dcf equalled local main at the start; working tree clean; CI green.
- **Defects the tools caught:** the first clean clone (42f2645) failed one test of 470
  (`test_drive_term_monotone_iff`, Hypothesis falsifying example z = 0.5, p₁ = 0, p₂ = 5e−324),
  a pre-existing float defect in the test, fixed and pinned with `@example`; the Appendix E
  cross-check found no discrepancy that the record does not already carry.
- **Planted faults:** as in §2; a removed glyph-map entry does not fail on Appendix E, because all
  its private-use glyphs are deleted by squash anyway (recorded in the register note).
- **Clean clone of 52372d8:** as in §2.
- **Lake:** two parallel-build failures on this PC, attributed to memory (7.5 GB, 0.5–1.1 GB free);
  the module-by-module build completed; verify_all now falls back to it.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-83
commits; the second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 82 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 94 → 94 → 94
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 89 → 89 → 89
- Testing 98 → 97 → 98
- Reproducibility 95 → 96 → 96
- Documentation 96 → 96 → 96
- Publication readiness 81 → 81 → 81
- **Overall 94 → 94 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean (four commits); F36 (multi-scale integration form); F38 and F39 (in
  Amendment 2 or the v1.2 draft); F37; the Supplementary symbol mapping; O1 (stale SSOT copies
  outside the repo); confirm task 22 (F31); carry-forward or revision for the 10 deposit files
  without a draft; file Amendment 2 (B-14); approve records (61a); release steps (B-11, B-16);
  fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: the exclusion and data-admissibility rules (TC-26), then the methods.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
