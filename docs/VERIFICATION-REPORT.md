# APGI formal verification: report (round 82, 2026-11-28)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 bb7dbab2… (round 80's draft plus the author's e-mail decision D16).
Production code is checked through pinned cross-tests: apgi-implementation at **7ec6313** (run here
at 1078826, which adds only a lint fix) and apgi-validation at 604a3d9. The locked OSF
pre-registration (v1.1, Amendment 1) is checked through its sha256-pinned PDF; the published v1.1
corpus through the committed Zenodo deposit manifest (10.5281/zenodo.23551315, 20 files).

Round 82 delta (details in docs/REMAINING-TASKS.md): OSF Table 19 (prediction protocols, Pred 0.A
to 7.G, 40 rows, pp. 72–84) registered and verified (TC-26, fifth slice), so all six OSF tables
TC-26 names are in the registry; a latent defect in the draft-table reader fixed (rows with an
empty first cell were dropped); one new author finding (F39: six Table 15 thresholds absent from
Table 19). No theorem, equation value or parameter value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(77bc571).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned. 12 of the 18 SSOT release blockers
are closed. Of the 6 open, 4 wait on the author (B-11, B-13, B-14, B-16) and 2 on external people
(B-07, B-17). 10 of the 20 v1.1 deposit files have a v1.2 draft, and every draft scans with 0
uncited corpus-pattern hits. TC-25 is not implemented, TC-01 waits on approvals, and TC-21
(10 files without a draft) and TC-26 (crosswalk, rules, methods) are partial. The three
round-82 commits are local and unpushed, so CI has not confirmed this round.

## 2. Evidence

This PC (Windows, Python 3.12.9, numpy 2.1.3, Lean 4.36.0, Mathlib v4.36.0),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final tree:
- `make_ssot_tables.py`: both SSOT copies current (SSOT unchanged, bb7dbab2…).
- `ssot_locators.py --write`: **240 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: **20 deposit files, 10 with a v1.2 draft; 0 uncited hits in the drafts; 0 pin problems**.
- Extraction: **215 verified, 0 failed** (start of round: 174); OSF Table 19 verified on all 13 pages.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems. The build inside verify_all crashed once (0xC0000005 in Apgi.Extensions, a file this round did not touch, no elaboration error); the standalone rebuild passed and the report was regenerated with `--lean-ok`.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **453 passed, 1 skipped** (start of round: 445 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- Planted faults on the Table 19 register (number changed, row dropped, rows swapped, glyph-map entry removed, split tail corrupted): each fails extraction.
- Clean clone of bc61303 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **435 passed, 19 skipped** (454 in all, as locally: 453 + 1).

CI: apgi-lean origin/main 77bc571 (round 81, pushed by the author); its run is not confirmed from
here (only cached GitHub pages are reachable). apgi-implementation 1078826 green (run 46172623145).
The round-82 commits (be07705, bc61303 and the docs commit) are not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules**; all axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented).
- Conformance tests: **22 pass, 3 partial (TC-01 approvals, TC-21 release corpus, TC-26 crosswalk, rules and methods), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF tables registered and PDF-verified: **6 of the 6** named in TC-26 (Tables 12, 13, 15, 16, 17, 19); the crosswalk, rules and methods remain.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 378 (61a).
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **Table 19 is part of the mirrored record.** 40 rows, Pred 0.A to 7.G, nine split across page
   breaks, verified cell for cell against the pinned PDF on all 13 pages; the v1.2 draft's copy
   equals it. With it, all six OSF tables TC-26 names are registered.
2. **Tables 19 and 15 agree on structure.** Table 19's codes are exactly Table 15's 40 protocol
   codes (all but MS-H1, MS-H2), each once, and each sits under the protocol Table 15 gives it.
3. **They do not agree on detail.** Six Table 15 rows state thresholds that Table 19 omits; where
   both state a statistic, the numbers match; the record names no precedence (F39).
4. **The draft-copy checks are now sound for blank first cells.** The reader dropped such rows;
   Tables 12–17 were unaffected (checked against the old rule), Table 19 would not have been.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Tables 12, 13, 15, 16, 17 and 19 are registered. The H↔Pred crosswalk (Appendix E, p. 148), the
  exclusion and data-admissibility rules and the methods are not, and no analysis code is
  compared against the record (TC-26 remainder, application layer).
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none of them carries an uncited hit).
- The Competing-Theories draft is a pandoc conversion of the v1.1 .docx; its words were compared
  with the deposit PDF, its layout was not.
- Author items: two multi-scale integration forms (F36); Competing-Theories uₜ (F37); Table 17 vs
  Table 15 severity (F38); Table 15 thresholds missing from Table 19 (F39).
- The cited-mention rule accepts any match within 160 characters of its own pattern ID.
- The locked record contradicts itself on severity tiers (1.F; 3.C and 3.D under H5; 6.A–6.C via
  Table 17); decided for 1.F and H5, open until OSF Amendment 2 is filed.
- OP-V12 is a declared design operating point; r_max is not fitted (B-13).
- Glyph assignments for private-use code points in the pinned OSF PDF rest on context (two more
  this round: E097 = "<", E1DC = "↔").
- Register cells are compared after squashing whitespace, brackets and dashes, so a dash or
  bracket difference between draft and PDF is not seen.
- The draft-dependent checks run only where the untracked drafts exist; extraction and the
  v1.1 scan only where the corpus and the deposit folder exist.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; no theorem
  connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main 77bc571 equalled local main at the start; working tree clean.
- **Defects the tools caught:** building Table 19's register exposed the draft reader's dropped
  rows; reading Table 19 against Table 15 found F39; extraction verified Table 19 on the real
  pinned PDF on the first run.
- **Planted faults:** a changed number, a dropped row, swapped rows, a missing glyph-map entry and
  a corrupted split tail each fail extraction; the old separator rule reads Table 19's draft as
  9 rows and would fail the draft-copy test.
- **Clean clone of bc61303:** as in §2; pytest 435 passed, 19 skipped (454 = 453 + 1).
- **Lake:** one crash inside the full routine (0xC0000005, untouched module), standalone rebuild
  green; recorded, not explained further.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-82
commits and round 81's run is unconfirmed from here; the second reader and the four reviewers are
human steps this audit does not replace.

## 7. Scores (1–100): round 81 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 94 → 94 → 94
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 89 → 89 → 89
- Testing 98 → 97 → 98
- Reproducibility 95 → 95 → 95
- Documentation 96 → 96 → 96
- Publication readiness 81 → 81 → 81
- **Overall 94 → 94 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; F36 (multi-scale integration form); F38 and F39 (in Amendment 2 or the
  v1.2 draft); F37; the Supplementary symbol mapping; O1 (stale SSOT copies outside the repo);
  confirm task 22 (F31); carry-forward or revision for the 10 deposit files without a draft; file
  Amendment 2 (B-14); approve records (61a); release steps (B-11, B-16); fit r_max when data exist
  (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: the Appendix E crosswalk (TC-26), then the admissibility rules.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
