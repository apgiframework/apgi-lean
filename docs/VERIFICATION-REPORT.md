# APGI formal verification: report (round 102c, 2026-12-04)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2 working draft, sha256 66e06860… (registry-derived tables regenerated;
no hand edit). Production code is checked through pinned cross-tests: apgi-implementation at
1078826 and apgi-validation at 604a3d9 (origin is at da1999c, four later author commits). The
locked OSF pre-registration (v1.1, Amendment 1) is checked through its sha256-pinned PDF; the
published v1.1 corpus through the committed Zenodo deposit manifest (10.5281/zenodo.23551315).

Round 102c delta: F65 recorded as an acknowledged difference (KC-BETA-SM-RANGE, with a containment test) and F62 decided (code citations in the release manifest). Routine green: pytest 753 passed / 1 skipped / 0 failed; Lean 7248 jobs after the sequential fallback. Release steps: docs/RELEASE-v1.2-STEPS.md.

Round 102b delta: the Amendment 2 filing file is final (A2-E1 … A2-E53; A2.4 load factor fully
crossed; no checklist inside). A2-E53 (F64) is registered and proved in Lean (six statements in
Apgi/Coverage.lean, section A2-E53). Protocols-JSON 1.2.0 is rebuilt against the final file. Paper 1
Appendix A.4 now states the executed full-pipeline recovery study instead of the F61 gap. The
post-filing steps are one script, dry-run on a copy. `verify_all.ps1` 22:08–22:31 ET, every step exit 0: `lake build --wfail` 7248 jobs (all modules rebuilt after the registry hash moved), consistency 7 / 0 / 0, extraction 2,140 / 0, release corpus 16 of 20 with 0 uncited hits, pytest **751 passed / 1 skipped / 0 failed**, validation 15 / 2.

Round 102 delta (details in docs/REMAINING-TASKS.md): no registry record, equation or proof
changed. The full routine is green (verify_all.ps1 19:56–20:15 ET: `lake build --wfail` 7248 jobs on
the first attempt, consistency 7 / 0 / 0, pytest 747 passed / 1 skipped / 0 failed, validation 15 / 2).
submission_readiness.py now flags ⟨…⟩ fill-in placeholders and reads the release-file drafts. The
Amendment 2 filing text had two provenance lines that stopped at A2-E51; corrected filing options and a
proposed F64 note (A2-E53) are prepared for the author. The SSOT PDF rendered from 66e06860… passes
`release_corpus.py --export`.

Round 100 delta:
- CL-46, the recovery study's Fisher-information bound, is proved in Lean for finite outcome
  sets (was assumed).
- CL-48 is new: the SSOT's precision ODE is an open-loop contraction under a per-level
  condition. With one τ_Π and one C_down, the precision half of the §12.5 Lyapunov rate holds
  at every loop gain. The clamped Euler step contracts in the max norm, the registered
  per-level setting included.
- CL-26 stays unresolved. The SSOT does not contain the equation it needs.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. An approval records an author's decision, not a truth.

## 1. Verdict

**Lean work: complete for this SSOT.** Every registry claim with a Lean target is proved,
except CL-26, which is blocked by a missing SSOT equation. **The formal and computational
layers are publication-quality for a v1.2 verification preprint. The framework release is not
publication-ready.**

- Every proof builds with `lake build --wfail` (7248 jobs). Each of the 248 theorems has a
  pinned axiom list within [propext, Classical.choice, Quot.sound]. The library has no sorry,
  admit or axiom declaration.
- CI was green on 3a3d3ba (round 99); round 100 (9d857e5) is pushed. The round-102 commit is local until the author pushes.
- 13 of the 18 SSOT release blockers are closed. Of the 5 open, 3 wait on the author (B-11,
  B-14 on 2026-12-04, B-16 task 25) and 2 on external people (B-07, B-17).
- 16 of the 20 v1.1 deposit files have a v1.2 draft, with 0 uncited corpus-pattern hits; the three release files (README, CHANGELOG, References.bib) have drafts.
- Conformance: 24 of 26 pass. TC-21 is partial (6 drafts missing), and TC-25 is not
  implemented (application layer).

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1`, 22:54–23:30 ET, apgi-implementation at 1078826:
- `make_ssot_tables.py` re-pinned the SSOT 61e9097f… → 66e06860…. `ssot_locators.py --write`
  exited 0.
- `release_corpus.py`: 14 of 20 drafted, 0 uncited hits, 0 pin problems.
- Extraction: **2,140 verified, 0 failed**.
- `generate_lean.py`: registry hash d1e39284….
- **`lake build --wfail`.** The parallel build failed with std::bad_alloc, a known memory
  limit on this PC. All 12 modules then built one at a time with `--wfail`, and the retry
  completed with **Build completed successfully (7248 jobs)**.
- `check_consistency.py`: **7 open (acknowledged), 0 unacknowledged, 0 stale**.
- OSF cross-check: 9 flags, 0 unreviewed, 0 findings. References: 77 of 77.
- Recovery report: regenerated with unchanged numbers. Only the code hash moved (docstring).
- pytest with production: **746 passed, 1 skipped, 0 failed**. test_production_validation.py
  at 604a3d9: **15 passed, 2 skipped**.
- GitHub Actions "APGI verification" on 3a3d3ba: all five jobs succeeded, 2026-12-02
  02:42–02:43 UTC (API read 02:45 UTC).
- Scratch compiles before the library: .scratch/r100/Scratch.lean and Scratch2.lean
  (`lake env lean`, axioms printed: every theorem [propext, Classical.choice, Quot.sound]).

## 3. Proof and test coverage

- Theorems: **248 in 10 proof modules** (+18 this round), all axiom-audited.
- Registered equations with a Lean-backed statement: 61 of 61.
- Claims: **48** (44 proved, 1 assumed, 3 unresolved).
  - Unresolved: CL-26 (blocked by the SSOT), CL-36 (H10, empirical), CL-7 (human
    hysteresis, empirical).
  - Assumed: CL-8 (κ has no canonical value, a literature fact).
- Requirements: 44 (39 pass, 1 partial, 3 open, 1 not implemented).
- Parameters: 101, each with verified evidence or a computed rule. Membership: 30 in CFG-CORE,
  71 assigned, 0 unassigned.
- Records: all approved, CL-46 and CL-48 by the author on 2026-12-01. Errata: 52.
- Known conflicts: 3 open entries, 7 detections, all acknowledged. Corpus patterns: 17.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **No report can identify more than the event sequence (CL-46).**
   - `fisher_dpi_fin`: the kernel must not depend on the parameter, and every input
     probability must be positive.
   - `fisher_dpi_quad`: the bound holds in every parameter direction.
   - `fisher_dpi_unidentified`: a direction unidentified from B(t) is unidentified from
     reports.
   - Scope: finite outcome sets, which covers the recovery study's B(t) and EQ-OBS-2. The
     general measure-theoretic version is not formalized.
2. **The SSOT precision ODE is open loop and contracting (CL-48).**
   - No SSOT equation feeds Π back into ε or z.
   - Two solutions with the same inputs approach each other at rate λ when
     λ ≤ 1/τ_Π,ℓ + (C_down,ℓ − C_down,ℓ−1)/2 at every level.
   - With one τ_Π and an exogenous top input, λ = 1/τ_Π for every C_down. EQ-LOOP-1 then
     plays no role in precision stability.
   - At the registered per-level values the Lean condition fails at L2. A float64 check, not a
     proof, finds the unweighted norm still contracting.
   - The clamped forward-Euler step is a per-level max-norm contraction under the SSOT step
     rule.
3. **CL-26's blocker is exact.**
   - The θ half couples θ_ℓ to Π_{ℓ+1} only through the EQ-MS-4 target. That target varies
     with cos φ̄_{ℓ+1}(t), so it is not autonomous, and it enters through κ_down rather than
     the loop gain.
   - No SSOT equation closes the loop.
   - Proving the conjecture as stated would need a new scientific assumption. That is the
     author's decision, not a verification step.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:
- CL-26 (blocked by the SSOT), CL-36 and CL-7 (empirical), CL-8 (literature).
- CL-48 covers the unclamped ODE and forward Euler. The SSOT fixes the step rule and the
  clamp, not the integrator.
- Trajectory theorems assume `PipeAdmissible`. The Tier-3 → Tier-2 bridge is unresolved, and κ
  has no value. No theorem connects the cusp normal form to the stochastic pipeline.
- Amendment 2 is accepted but not filed. A2-E42 … A2-E52 stay open to revision until the
  filing on 2026-12-04.
- The event-rate study fixes Π, Γ and w. r_max is a design value, and its fit is an
  estimation task.

## 6. Independent end-to-end audit

- **Baseline.** Local main equalled origin/main 3a3d3ba; working tree clean; CI green on it.
- **Defects found:**
  1. The first CL-48 text and theorems assumed one τ_Π for every level. They were generalized
     to per-level values before commit, and the author re-approved the narrower text.
  2. The "Next step" in REMAINING-TASKS still asked for the round-94 push.
  3. This report still described round 94.
  4. The handoff called apgi-validation unchanged. Origin is at da1999c.
  5. APGI-Protocols-JSON.zip records SSOT aa39e9ac…. It is rebuilt after the filing.
- **Limits.**
  - The same agent made the changes and ran the audit, on one PC.
  - There was no clean-clone run this round.
  - CI runs on the round-100 commits only after the push.
  - The second reader and the four reviewers are human steps that no audit replaces.

## 7. Scores (1–100): round 99 → round 100

- Architecture 96 → 96
- Mathematical correctness 97 → 97
- Specification coverage 99 → 99
- Implementation 95 → 95
- Proof completeness 93 → 94 (CL-46 proved; CL-48 added; only CL-26 left, blocked by the
  SSOT)
- Testing 98 → 98
- Reproducibility 97 → 97
- Documentation 98 → 98
- Publication readiness 89 → 89
- **Overall 96 → 96**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author:
  - Push apgi-lean (round 100).
  - File Amendment 2 on 2026-12-04 and give the DOI (B-14).
  - Then tag v1.2 and mint the DOI (B-11). Run B-16 task 25.
  - Decide F62.
- External: the second reader (B-07) and four reviewers (B-17).
- Machine, after the filing:
  - Amendment-2 wording in 7 drafts.
  - The Advances and Protocols drafts.
  - Rebuild Protocols-JSON with the DOI.
  - Re-render the SSOT PDF.
- Specification: CL-26 needs a closed-loop or per-level θ equation in the SSOT.
- Data: the r_max fit. Outside this repository: TC-25.
