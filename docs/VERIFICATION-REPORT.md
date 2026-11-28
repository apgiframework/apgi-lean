# APGI formal verification: report (round 79, 2026-11-28)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 68697dd1… (round 78's numbered draft with its registry-generated
registers regenerated). Production code is checked through pinned cross-tests: apgi-implementation
at **7ec6313** (run here at 1078826, which adds only a lint fix) and apgi-validation at 604a3d9. The
locked OSF pre-registration (v1.1, Amendment 1) is checked through its sha256-pinned PDF; the
bibliography through Crossref and DataCite (round 78).

Round 79 delta (details in docs/REMAINING-TASKS.md): every SSOT section locator in the registry
(236) and in the Lean, Python, documentation and CI sources now resolves against the numbered
SSOT, and anchored locators are checked against the content of the section they cite (F26
closed). The B-09 and B-18 gate records carry their commit. A lint failure in the unpushed
apgi-implementation commit was found and fixed before push (F28), and the verification routine
now regenerates the approval list and the section index (F29). No theorem, equation or
parameter value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(1971c02).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned. 12 of the 18 SSOT release blockers
are closed. Of the 6 open, 4 wait on the author (B-11 tag and DOI, B-14 filing Amendment 2,
B-16 release hygiene, B-13 fitting r_max once data exist) and 2 on external people (B-07 second
reader, B-17 reviewers). TC-25 is not implemented, TC-01 waits on approvals, TC-26 is partial,
and rounds 78–79 are not pushed, so their CI is not observed.

## 2. Evidence

This PC (Windows, Python 3.12.9, numpy 2.1.3, Lean 4.36.0, Mathlib v4.36.0),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final tree:
- `make_ssot_tables.py`: both SSOT copies current; SRC-SSOT-V12D re-pinned 3169b7c7… → 68697dd1….
- `ssot_locators.py --write`: **236 registry locators, 0 problems**; every source locator resolves.
- Extraction: **158 verified, 0 failed**.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **409 passed, 1 skipped** (start of round: 401 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped** (SSOT-V1, declared variant).
- apgi-implementation at 1078826: `ruff check .` and `ruff format --check .` pass at ruff 0.16.0
  (the CI pin); at 7ec6313 `ruff check .` failed (I001).
- Clean clone of f55e02c (CI path, no drafts or corpus): Spec.lean in sync; consistency 3 / 0 / 0;
  traceability in sync; locators 0 problems against the committed index; pytest with production
  **399 passed, 11 skipped** (410 in all, as locally).

CI: round 77 (5802022) green on GitHub (run 46088485414). Rounds 78–79 not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules**; 198/198 axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44; 38 pass, 2 partial, 3 open, 1 not implemented.
- Conformance tests: **23 pass, 2 partial, 1 not implemented** (unchanged).
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- SSOT locators: **236 of 236** registry locators resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **A registry citation names the section it means.** 201 locators that followed older SSOT
   numberings were remapped one by one against the heading they name, and a test now rejects a
   locator that cites a missing section or a section that does not hold its equation, conformance
   test or claim. Planted offset −1 and −2 faults are caught.
2. **The check runs where the draft does not.** The SSOT draft is git-ignored; a committed section
   index, tied to the SRC-SSOT-V12D hash, lets CI run the same check.
3. **The gate records are complete.** Every closed blocker names a commit that exists.
4. **The production push will not fail on lint.** ruff at the CI pin found I001 in 7ec6313; 1078826
   fixes it without changing behaviour.
5. **The routine regenerates everything the tests compare.** The approval list and the section index
   were missing from verify_all.ps1.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Tables 12, 13 and 15 of the pre-registration are registered. The H↔Pred crosswalk (p. 148),
  Tables 16, 17 and 19, the exclusion and data-admissibility rules and the methods are not, and
  no analysis code is compared against the record (TC-26 remainder, application layer).
- The locked record contradicts itself on three severity tiers (1.F; 3.C and 3.D under H5).
  The author has decided both (1.F is tier B; H5 takes per-code tiers); the conflicts stay open
  and detected until OSF Amendment 2 is filed.
- OP-V12 is a declared design operating point. r_max is not fitted, so B-13 stays open, and
  every simulation figure is conditional on that declaration.
- The SSOT locator check sees references written "SSOT §n" and the two SSOT-only registry
  fields; a bare "§n" meaning the SSOT is not checked (the known ones were prefixed in round 79).
- The draft-fidelity and SSOT-condensation checks run only where the untracked drafts exist
  (skipped in CI); extraction runs only where the corpus exists (CI checks the committed
  report by hash).
- The extraction's punctuation handling deletes private-use glyphs except where a per-source
  glyph map is registered (the OSF Table 12, 13 and 15 pages); minus signs are squashed everywhere,
  so a sign is never verified by quote matching alone, and "cell for cell" means equal up to
  whitespace, brackets and dashes.
- Trajectory theorems assume `PipeAdmissible`; the TC-13 theorems add ε_stab > 0 and a
  nonnegative reference spread; `traj_S_mem_Icc` is conditional on bounded errors.
- The recovery study observes events, not reports (CL-46, assumed); the dispositions and the
  20 % gate are decided and drafted for OSF Amendment 2, not yet registered. K7 gate decisions stay
  provisional: K7b needs data and the mathematical-contracts file (S1-REG-04) is not qualified,
  so nothing is production-exposable.
- Unchanged: Lyapunov only at loop gain 0 (CL-26 open); H10 a hypothesis (CL-36); loop gain a
  design heuristic; the Tier-3 → Tier-2 bridge unresolved; κ without a value; no theorem
  connects the cusp normal form to the stochastic pipeline.
- The 17-step processing loop of the proposed SSOT is not adopted by the SSOT (§10 in the numbered draft); the canonical
  15-step pipeline is the one formalized (Apgi/Pipeline.lean), and the rejected orders are
  stated there as theorems about their difference.

## 6. Independent end-to-end audit

- **Baseline.** Round 78's tip (1971c02) rerun before any change: 401 passed, 1 skipped; build,
  extraction and consistency as reported in round 78.
- **Defects this round's checks caught:** the remap's first pass left two locators that cite the
  right topic but not the section holding the equation or statement (EQ-EMA-2 cited only the
  parameter row; the requirements note cited a nonexistent §3.4); the anchor check found both.
  The first full run failed `test_record_approval_list_is_current` because the routine did not
  regenerate the list (F29). ruff at its CI pin found F28. Each was found by a tool, not by reading.
- **Clean clone of f55e02c** without drafts or corpus (numbers in §2). `lake build` was not repeated
  in the clone; the local `--wfail` build covers the same sources and CI repeats it.

Limits: the same agent did the work and the audit, on one PC; rounds 78–79 have no CI run; the
push needs the author's SSH key, which this session cannot use; mypy here (1.16.1, numpy 2.1.3)
differs from the CI pins (1.19.0, numpy < 2) and reports one error in a file the pinned commit does
not touch; the second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100), initial → final this round

- Architecture 96 → 96
- Mathematical correctness 94 → 94
- Specification coverage 99 → 99
- Implementation 95 → 95
- Proof completeness 89 → 89
- Testing 98 → 98
- Reproducibility 93 → 94
- Documentation 95 → 96
- Publication readiness 80 → 80
- **Overall 94 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Pushes (author's key): apgi-implementation 7ec6313 and 1078826 first, then apgi-lean rounds 78–79.
- Author: file Amendment 2 after setting its four open values (B-14); approve records from the
  review list and assign Extension membership (61a); the v1.2 release steps: tasks 22, 23 and
  25, tag and DOI (B-11, B-16); fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: the TC-26 remainder (Tables 16, 17, 19, the p. 148 crosswalk, the
  admissibility rules), after the push and a green CI.
- Outside this repository: TC-25.
- Open research: CL-26 (coupled Lyapunov conjecture) and CL-36 (H10 ordering) are hypotheses.
