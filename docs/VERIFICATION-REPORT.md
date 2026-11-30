# APGI formal verification: report (round 89, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 d09d1577… (hand edits for F53 and F54, then its registry-derived
tables regenerated from this round's registry). Production code is checked through pinned
cross-tests: apgi-implementation at **7ec6313** (run here at 1078826, which adds only a lint fix)
and apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is checked
through its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo deposit
manifest (10.5281/zenodo.23551315, 20 files).

Round 89 delta (details in docs/REMAINING-TASKS.md): the author decided F53 and F54 by adopting
Claude's proposals. In multi-scale mode the level integrator now takes |Ψ(z_ℓ)|_ex when Ψ is on
(EQ-MS-5), and the post-ignition reset scales G₁ and the reservoir state only (EQ-RESET-2); nine
new Lean theorems state why. u(t) now means urgency only: the reservoir input is zₜ and the
Level-0 input is the observations xᵉₜ, xⁱₜ, in five drafts, with a corpus check (KC-U-INPUT).
λ_allo and τ_allo are registered (spec 0.7.0). The Amendment 2 draft holds literature-based
proposals for A2.1–A2.4 and updated open items as suggestions; filing is planned for 2026-12-01.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(3f88bf6).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned (214). The author pushed round 88
(origin/main 3f88bf6); this session could not read its CI status, and the round-89 commits are
local and unpushed. 12 of the 18 SSOT release blockers are closed. Of the 6 open, 4 wait on the
author (B-11, B-13, B-14, B-16) and 2 on external people (B-07, B-17). 10 of the 20 v1.1 deposit
files have a v1.2 draft, every draft with 0 uncited corpus-pattern hits; Glossary and
Thermodynamic-Grounding have change lists. Conformance: 23 of 26 pass; TC-01 waits on approvals,
TC-21 on the 10 missing drafts, and TC-25 is not implemented (application layer). Amendment 2
waits on the author's acceptance of the A2.1–A2.4 proposals and on filing (planned 2026-12-01).

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final registry (19:25–19:49):
- `make_ssot_tables.py`: SSOT tables rewritten from the registry and re-pinned (036b4dae… → d09d1577…).
- `ssot_locators.py --write`: **244 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: exit 0; **0 uncited hits in the drafts**, 0 pin problems.
- Extraction: **2,140 verified, 0 failed** (100 parameters).
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 214 theorems; parallel build, no fallback.
- `check_consistency.py`: **7 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **670 passed, 1 skipped** (start of round: 668 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- make_report (`--lean-ok`): 214 theorems axiom-audited; pilot criteria 6 of 7 (the seventh is the CI run itself).
- No clean-clone run this round (round 87's clean clone of e5f0603 is the last).

## 3. Proof and test coverage

- Theorems: **214 in 10 modules** (205 + 9: the F53 level input and multi-scale reset); all axiom-audited.
- Registered equations with a Lean-backed statement: 61 of 61 (EQ-MS-5 and EQ-RESET-2 added).
- Parameters: 101 (λ_allo and τ_allo added), every one with verified evidence or a computed rule.
- Requirements: 44 (**38 pass**, 2 partial, 3 open, 1 not implemented).
- Conformance tests: **23 pass, 2 partial (TC-01 approvals, TC-21 release corpus), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF record registered and PDF-verified: all 23 tables and all prose from p. 1 to the end of Appendix E. Not registered: the References.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **244 of 244** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 2,202 (61a); errata: 41 (A2-E1 … A2-E41), Proposed.
- Known conflicts: 3 open entries (KC-OSF-TIER-1F, KC-OSF-TIER-H5, KC-OSF-T17-SEVERITY), 7 detections, all acknowledged. Corpus patterns: 15.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **Ψ belongs inside the integrated drive.** With constant gains and each integrator at its
   stationary point, the integrate-then-weight read-out equals the instantaneous aggregate of the
   level drives (`ms_stationary_agree`), and for one level it does so only when the integrator is
   fed the same input the drive uses (`ms_stationary_agree_iff`). Integrating |z|_ex while the level
   salience uses |Ψ(z)|_ex would break SSOT §12.6's own agreement statement.
2. **The multi-scale reset is a Level-1 reset.** After it the read-out falls by (1 − ρ)·c₁·G₁ and by
   nothing else (`msAgg_resetL1`), and Levels ℓ ≥ 2 follow the trajectory they would follow with no
   event (`msStepL1_higher_indep`). The rejected all-level reset leaves ρ^k of every stratum after k
   events (`msResetAll_iterate`), which at ordinary event rates caps every timescale at seconds.
3. **u(t) has one meaning in the drafts.** The corpus scan now flags u(t) as a reservoir input or
   "input u(t)" (KC-U-INPUT); the five edited drafts and APGI-Specifications.md report no uncited hit.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- The errata A2-E1 … A2-E41 and the A2.1–A2.4 proposals are proposed, not filed; the author accepts,
  revises or rejects them. A2-E37's grade depends on A2.3's Pred 1.G.
- F55: the reservoir input follows the Math Spec (standardized errors); the v1.1 Paper 2 read it as
  raw input. The author confirms.
- The F53 memory bound (4.3–14.4 s) is a mean-field estimate; the stimulus-free event rate in
  multi-scale mode at OP-V12 is not yet simulated.
- No analysis code is compared against the record (application layer, TC-25).
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none carries an uncited hit).
- The draft-dependent checks run only where the untracked drafts exist.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; OP-V12 a
  declared design point (B-13); no theorem connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main 3f88bf6 equalled local main at the start; working tree clean.
- **Defects the tools caught:** none in the existing code, proofs or tests. In this round's own
  work: one Lean proof (`--wfail`), two new parameters placed in the retired list, a missing
  seeded-corpus example for the new pattern, two stale crosswalk titles, a stale SSOT equation list
  in a test, and one uncited u(t) in APGI-Specifications.md; each fixed, then the full routine rerun.
- **Clean clone:** not run this round.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-89
commits; F53 and F54 are author decisions on Claude's proposals; the drafts that carry them are
untracked, so their checks run locally only; the second reader and the four reviewers are human
steps this audit does not replace.

## 7. Scores (1–100): round 88 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 96 → 96 → 97
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 91 → 91 → 92
- Testing 98 → 98 → 98
- Reproducibility 96 → 96 → 96
- Documentation 97 → 97 → 97
- Publication readiness 87 → 87 → 88
- **Overall 95 → 95 → 95**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; accept or revise the A2.1–A2.4 proposals and confirm A2-E3; file
  Amendment 2 on 2026-12-01 and give the DOI (B-14); F55; apply or send the Glossary and
  Thermodynamic-Grounding sources; confirm task 22 (F31); approve records and the membership
  proposal (61a); release steps (B-11, B-16); fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: the multi-scale event-rate simulation; v1.2 drafts in the update-plan
  order (Figures next); Tables 5–11 and 19 against Tables 12 and 17; the References against
  APGI-References.bib.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
