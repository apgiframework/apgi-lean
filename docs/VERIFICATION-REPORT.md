# APGI formal verification: report (2026-12-10)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2. Production code is checked through pinned cross-tests against
apgiframework/apgi-implementation at 7ec6313. The locked OSF pre-registration (v1.1, Amendment 1)
is checked through its sha256-pinned PDF; Amendment 2 is registered as errata A2-E1 … A2-E53; the
published v1.1 corpus is checked through the committed Zenodo deposit manifest
(10.5281/zenodo.23551315).

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. An approval records an author's decision, not a truth.

## 1. Verdict

**Lean work: complete for this SSOT.** Every registry claim with a Lean target is proved,
except CL-26, which is blocked by a missing SSOT equation, and its three open obligations
(CL-53–CL-55). **The formal and computational
layers are publication-quality for a v1.2 verification preprint.** The framework release waits
on three author steps: the Zenodo publication and tag (B-11), the close of the Amendment 2 filing record (B-14), and the re-pin of
the sources to the published v1.2 files (B-16).

- Every proof builds with `lake build --wfail`. Each of the 465 theorems has a pinned axiom
  list within [propext, Classical.choice, Quot.sound]. The library has no sorry, admit or axiom
  declaration. CI also runs the independent `axiom-audit` (lean-action) over every `Apgi` declaration.
- CI (GitHub Actions, "APGI verification") passed on `main` at 5261f7c.
- 13 of the 18 SSOT release blockers are closed. B-07 and B-17 (external review) were waived by
  the author on 2026-12-09 and not performed. B-11, B-14 and B-16 are the author's release steps.
- Release corpus: 15 of the 20 v1.1 deposit files have a v1.2 draft, with 0 uncited
  corpus-pattern hits and 0 pin problems.
- Extraction against the v1.1 deposit and the v1.2 drafts: 2,140 verified, 0 failed.
- Conformance: 24 of 26 pass. TC-21 is partial and TC-25 is not implemented (application layer).

## 2. Coverage

- Theorems: 465 in 21 proof modules, all axiom-audited.
- Registered equations with a Lean-backed statement: 66 of 66 (EQ-BCAST-1, EQ-BCAST-2,
  EQ-BCAST-3, EQ-FB-1 and EQ-MS-6 are proposed extensions).
- Claims: 62 (55 proved, 1 assumed, 6 unresolved).
  - Unresolved: CL-26 (blocked by the SSOT) and its open obligations CL-53 (closed-loop
    feedback), CL-54 (unbounded noise), CL-55 (coupled L0–L4); CL-36 (H10, empirical), CL-7
    (human hysteresis, empirical).
  - Proved CL-26 obligations (conditional on stated bounds): CL-49 component boundedness,
    CL-50 deterministic transition invariance, CL-51 ignition reset invariance, CL-52
    bounded-input stability.
  - Round 102 partial results, Proposed and awaiting approval, each conditional on its stated
    hypotheses: CL-56 small-gain certificate, proposed feedback law EQ-FB-1 and hybrid
    ignition; CL-57 three noise regimes with an explicit heavy-tail counterexample; CL-58
    bottom-up L0–L4 cascade and proposed per-level threshold law EQ-MS-6; CL-59 reservoir
    certificates and memory capacity; CL-60 routing over the broadcast graph; CL-61
    information value I(Y;M|H) of the broadcast message; CL-62 concrete reference estimator,
    learning-gain regimes and explicit CFG-CORE certificates. The canonical dense reservoir
    meets none of the reservoir certificates 1–3 (`reservoir-certificates.json`).
  - Assumed: CL-8 (κ has no canonical value, a literature fact).
- Requirements: 44 (39 pass, 1 partial, 3 open, 1 not implemented).
- Parameters: 101, each with verified evidence or a computed rule. Membership: 30 in CFG-CORE,
  71 assigned, 0 unassigned.
- Records: 2,228; 2,216 approved, 12 round-102 records awaiting the author. Errata: 53.
- Known conflicts: 3 open entries, 7 detections, all acknowledged. Corpus patterns: 17.

## 3. What the Lean work establishes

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

## 4. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:
- CL-26 (blocked by the SSOT), CL-36 and CL-7 (empirical), CL-8 (literature).
- CL-49–CL-52 are conditional: bounded observations, a bounded reference mean, η_pred·Π_max ≤ 1
  and the radius budgets of `PipeStableAdmissible`. The bounds scale with 1/ε_stab and are
  finite but loose at CFG-CORE (ε_stab = 10⁻⁸).
- The reservoir contraction theorems assume maxᵢ Σⱼ|W_res,ij| < 1. The registered ρ_res is a
  spectral radius and does not imply it; a dense Gaussian W_res at N_res = 1000 fails it
  (`test_registered_reservoir_does_not_meet_row_sum_condition`).
- EQ-BCAST-1 is an interface: its theorems follow from the definition and say nothing about
  neural communication. Functional broadcast (ΔL_broadcast on held-out data) is not formalized.
- CL-48 covers the unclamped ODE and forward Euler. The SSOT fixes the step rule and the
  clamp, not the integrator.
- Trajectory theorems assume `PipeAdmissible`. The Tier-3 → Tier-2 bridge is unresolved, and κ
  has no value. No theorem connects the cusp normal form to the stochastic pipeline.
- Amendment 2 was filed on 2026-12-09 as an update to the registration osf.io/yk29g (DOI unchanged). Its errata A2-E1 … A2-E53 are registered.
- The event-rate study fixes Π, Γ and w. r_max is a design value, and its fit is an
  estimation task.

## 5. Open items

- **Author, at the Zenodo release:** publish the record (DOI 10.5281/zenodo.25024109), tag
  apgi-implementation and apgi-lean (no GitHub Releases), record the tag and DOI in the release
  manifest, then re-pin the 7 changed sources and re-source the 34 candidate parameter rows (B-16).
  The procedure is in docs/REMAINING-TASKS.md.
- **Limits of this verification:** the same toolchain made the changes and ran the checks; a clean-clone
  run on a second machine and an independent human review (waived under B-07 and B-17) would add
  assurance that no automated step replaces.
