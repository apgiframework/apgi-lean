# APGI formal verification: report (round 78, 2026-11-27)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 3169b7c7… (this round's corrected and numbered draft).
Production code is checked through pinned cross-tests: apgi-implementation at **7ec6313**
(new this round) and apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1,
Amendment 1) is checked through its sha256-pinned PDF; the bibliography through Crossref and
DataCite.

Round 78 delta (details in docs/REMAINING-TASKS.md): release blockers B-09 (registry
completeness) and B-18 (bibliography) are closed on machine evidence, so 12 of 18 are closed.
B-13 is declared (operating point OP-V12) and stays open until r_max is fitted. The author's
decisions on F24, R4, R8, R10, the §17 readings and task 22 are recorded, and OSF Amendment 2 is
drafted. The blocker register now generates SSOT §30.1 and a new §32 of gate records (D12). The
SSOT corrections D1–D6 and D13 are applied. Two Lean theorems are new.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(5802022).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned. 12 of the 18 SSOT release blockers
are closed. Of the 6 open, 4 wait on the author (B-11 tag and DOI, B-14 filing Amendment 2,
B-16 release hygiene, B-13 fitting r_max once data exist) and 2 on external people (B-07 second
reader, B-17 reviewers). TC-25 is not implemented, TC-01 waits on approvals, TC-26 is partial,
and round 78 is not pushed, so its CI is not observed.

## 2. Evidence

This PC (Windows, Python 3.12.9, numpy 2.1.3, Lean 4.36.0, Mathlib v4.36.0),
`verification/verify_all.ps1` with apgi-implementation at 7ec6313, on the final tree:
- `make_ssot_tables.py`: both SSOT copies current, with §30.1 and §32 generated; SRC-SSOT-V12D
  re-pinned to 3169b7c7…, SRC-MATHSPEC-V12D to 7121224b… (after D5).
- Extraction: **158 verified, 0 failed**, with all nine pins found on the live files.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **401 passed, 1 skipped** (start of round: 386 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped** (SSOT-V1, declared variant).
- apgi-implementation at the change: **2858 passed, 2 skipped**; mypy clean.
- `check_dois.py`: **490 verified, 6 accepted (reasons stated), 3 draft-only, 0 unresolved**
  over 504 bibliography DOIs plus the drafts'.
- Clean clone of 351cad2 (CI path): Spec.lean regenerates unchanged; consistency 3 open
  (acknowledged) / 0 / 0; the traceability files and the approval list regenerate unchanged;
  pytest with production at 7ec6313 **392 passed, 10 skipped** (402 in all, as locally; the
  skips are the nine draft-dependent checks and the separately run validation module).

CI: round 77 (5802022) green on GitHub (run 46088485414). Round 78 not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules** (Coverage 36, others unchanged); 198/198 axiom-audited.
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44; 38 pass, 2 partial, 3 open, 1 not implemented.
- Conformance tests: **23 pass, 2 partial, 1 not implemented** (unchanged).
- Release blockers: **12 of 18 closed** (round 77: 10).
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **The blocker register cannot drift.** §30.1 and §32 are generated from blockers.json, and
   every closed blocker must name artifacts that exist.
2. **The registry is complete against the SSOT.** Every parameter row and every equation ID is
   checked as registered, and every SSOT-internal § reference resolves.
3. **The bibliography is verified.** Every DOI resolves to the cited work, or the exception is
   stated, and the missing works the drafts cite are added.
4. **The operating point is no longer a placeholder.** OP-V12 is one record, proved in Lean
   (floor ≤ 1 %, hazard ≤ 0.1 s⁻¹) and used by the reference and production. At the production
   defaults the stimulus-free rate fell from about 33 to 0.35 events per second.
5. **Every open blocker has its next artifact prepared.** The Amendment 2 draft, the review
   packet and the approval list exist; what remains is the author's and reviewers' action.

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
- About 250 SSOT § locators in the registry follow an older SSOT numbering (F26), so a
  registry "SSOT §n" may name the wrong section of the numbered v1.2 draft.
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

- **Baseline.** Round 77's final tree (CI green) was this round's starting point.
- **Defects this round's own checks caught:** a stale draft pin satisfied by a backup in the
  corpus (F25, now a test); a provenance edit to the reduced model's τ_σ, which the author had
  frozen (reverted); two Lean lines over the lint limit that a standalone compile accepted and
  `--wfail` rejected; heading lookups broken by the new SSOT numbering; a D4 check that matched
  B-09's own title; TC-19's power check tied to the production defaults (F27). Each was found
  by a test or the build, not by reading.
- **DOI checker.** The first run reported 21 unresolved DOIs. All were Markdown-escape
  truncations in the drafts, a checker defect, which was fixed. Six hand-judged exceptions are
  listed in the code with reasons and tested as exactly that set.
- **Full rerun on the final tree** (numbers in §2) and a clean clone without drafts or corpus.

Limits: the same agent did the work and the audit, on one PC; round 78's CI has not run;
ruff was not available here, so apgi-implementation formatting is unconfirmed until its CI;
the second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100), initial → final this round

- Architecture 95 → 96
- Mathematical correctness 93 → 94
- Specification coverage 98 → 99
- Implementation 94 → 95
- Proof completeness 89 → 89
- Testing 98 → 98
- Reproducibility 93 → 93
- Documentation 93 → 95
- Publication readiness 75 → 80
- **Overall 93 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Pushes (author's key): apgi-implementation 7ec6313 first, then apgi-lean round 78.
- Author: file Amendment 2 after setting its four open values (B-14); approve records from the
  review list and assign Extension membership (61a); the v1.2 release steps: tasks 22, 23 and
  25, tag and DOI (B-11, B-16); fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: remap the registry's SSOT locators (F26); fill the B-09 and B-18
  gate commits; the TC-26 remainder.
- Outside this repository: TC-25.
- Open research: CL-26 (coupled Lyapunov conjecture) and CL-36 (H10 ordering) are hypotheses.
