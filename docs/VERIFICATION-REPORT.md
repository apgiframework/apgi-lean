# APGI formal verification: report (round 91, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 46217ed6… (its registry-derived tables regenerated from this
round's registry; no hand edit). Production code is checked through pinned cross-tests:
apgi-implementation at **7ec6313** (run here at 1078826, which adds only a lint fix) and
apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is checked
through its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo deposit
manifest (10.5281/zenodo.23551315, 20 files).

Round 91 delta (details in docs/REMAINING-TASKS.md): the author pushed round 90 (CI green on
ae7cba0), confirmed F56, placed γ_M^θ and γ_A^θ as a declared reduced form of the core update,
and confirmed the round-88 answers and both new drafts. F56 is now four Lean theorems. Three
machine tasks are done: the multi-scale stimulus-free event rate at OP-V12 (SSOT §9.5), the
cross-check of OSF Tables 5–11 and 19 against Tables 12 and 17, and the record's references
against the series bibliography. The cross-check found four disagreements inside the locked
record (F57–F60); the references check found none.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. An approval records an author's decision, not a truth. Every figure below
has a numerator and a denominator. The previous round's report is in git history (ae7cba0).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned (218). CI is green on the author's
push of round 90 (ae7cba0); the round-91 commits are local and unpushed. 12 of the 18 SSOT
release blockers are closed. Of the 6 open, 4 wait on the author (B-11, B-13, B-14, B-16) and
2 on external people (B-07, B-17). 12 of the 20 v1.1 deposit files have a v1.2 draft, every
draft with 0 uncited corpus-pattern hits. Conformance: 24 of 26 pass; TC-21 waits on the 8
missing drafts, and TC-25 is not implemented (application layer). Four new author items
(F57–F60) should be decided before Amendment 2 is filed on 2026-12-01.

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final registry (23:00–23:22):
- `make_ssot_tables.py`: SSOT tables rewritten from the registry and re-pinned (cabc7939… → 46217ed6…).
- `ssot_locators.py --write`: 0 problems.
- `release_corpus.py --zenodo … --write`: exit 0; **12 of 20** files drafted; **0 uncited hits**, 0 pin problems.
- Extraction: **2,140 verified, 0 failed** (100 parameters).
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 218 theorems; parallel build, no fallback.
- `check_consistency.py`: **7 open (acknowledged), 0 unacknowledged, 0 stale**.
- `ms_event_rate.py`, `osf_crosscheck.py`, `references_check.py`: reports written (section 4).
- apgi-lean pytest with production: **703 passed, 1 skipped** (start of round: 672 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- make_report (`--lean-ok`): 218 theorems axiom-audited; pilot criteria 6 of 7 (the seventh is the CI run itself).
- GitHub Actions "APGI verification": success on ae7cba0, f16be93, 3f88bf6 (read 2026-11-29).
- No clean-clone run this round (round 87's clean clone of e5f0603 is the last).

## 3. Proof and test coverage

- Theorems: **218 in 10 modules**; all axiom-audited.
- Registered equations with a Lean-backed statement: 61 of 61.
- Parameters: 101, every one with verified evidence or a computed rule; membership:
  30 counted in CFG-CORE, 69 assigned (author-approved), **2 unassigned** (λ_allo, τ_allo).
- Requirements: 44 (**39 pass**, 1 partial, 3 open, 1 not implemented).
- Conformance tests: **24 pass, 1 partial (TC-21 release corpus), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**.
- OSF record registered and PDF-verified: all 23 tables and all prose from p. 1 to the end of Appendix E; the References (77 entries) checked against APGI-References.bib.
- v1.1 deposit files with a v1.2 draft: **12 of 20**.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records: **2,206, all approved**; errata: 41 (A2-E1 … A2-E41), decided, filed with Amendment 2.
- Known conflicts: 3 open entries, 7 detections, all acknowledged; they close when Amendment 2 is filed. Corpus patterns: 16.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **The reduced cusp of the Thermodynamic Grounding is the canonical cusp at a = −S.** Lean
   proves the identity, the bistability condition 4S³ > 27θ², the existence of an unignited
   equilibrium x < 0 at every S once θ > 0, and the tilt U(−x) < U(x) for x > 0. The draft's
   sentence "in this reduced form ignition requires θ_t to fall below zero" is now a theorem
   about the analogy (claim CL-7 stays unresolved).
2. **Stimulus-free at OP-V12, the multi-scale model fires at the floor hazard.** Floor
   r_max·σ(−4.65) = 0.0947 s⁻¹. Single-level core 0.130 s⁻¹ (95% CI 0.122–0.139), 1.38 × the
   floor; multi-scale with the Level-1 reset 0.092 s⁻¹ (CI 0.085–0.099). The multi-scale S has
   a 30 × smaller spread at initial weights, so the reset rule barely matters there (all-level
   and no reset: 0.092 s⁻¹). An independent Gauss–Hermite approximation lies inside every
   interval, and Windows and Linux reproduce the same event counts.
3. **The locked OSF tables disagree in four places.** F57 (Pred 4.A: two different Δηₚ² under
   one symbol in Tables 12 and 17), F58 (Pred 5.C: η² ≥ 0.10 against > 0.10), F59 (Table 12 H14
   omits Pred 7.G's own LRT criterion), F60 (Pred 6.A: the occipital control and a ΔBIC conjunct
   placed differently in Tables 10 and 19). Seven further numeric differences are consistent on
   reading (merged rows, words against numbers). Every flag has a written disposition, and a new
   one fails the tests.
4. **The record's references are all in the series bibliography.** 77 of 77 (71 by DOI), no DOI
   conflict.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Amendment 2 is accepted but not filed; F57–F60 are new candidates for its errata.
- λ_allo and τ_allo have no membership.
- The event-rate study fixes Π, Γ and w at initial values and θ_eff at θ₀; it is a study of the
  reference equations at one declared point, not a prediction about data. r_max is a design value (B-13).
- The cross-check compares numbers only; criteria in words are listed for reading, not compared.
- No analysis code is compared against the record (application layer, TC-25).
- TC-21 is partial: 8 of 20 deposit files lack a v1.2 draft (none carries an uncited hit).
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; no theorem
  connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main ae7cba0 equalled local main at the start; working tree clean; CI green.
- **Defects found:** F57–F60 in the locked record. In this round's own work: a Python link to a
  non-twin function (caught by the consistency test), a cross-check first scoped too narrowly
  (it missed F58), one inaccurate disposition note, and a stale file copy delivered to this PC;
  all fixed before the final run.
- **Clean clone:** not run this round.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-91
commits; the second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 90 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 97 → 97 → 97
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 92 → 92 → 92
- Testing 98 → 98 → 98
- Reproducibility 96 → 97 → 96
- Documentation 98 → 98 → 98
- Publication readiness 89 → 89 → 89
- **Overall 96 → 96 → 96**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; decide F57–F60 before the filing; file Amendment 2 on 2026-12-01 and
  give the DOI (B-14); assign λ_allo and τ_allo; release steps (B-11, B-16: tasks 23 and 25);
  fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: v1.2 drafts in the update-plan order (Figures next, at OP-V12 with the
  mode stated); after the filing, register the DOI and rerun the cross-check on the amended record.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
