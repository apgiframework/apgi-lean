# Repository map

The directory layout of the repository, and how to change the specification. The short map is in the README.

## Layout

```
apgi-lean/
├── specification/            canonical registry: the single source of truth
│   ├── parameters.json       values, units, ranges, roles, source IDs, record status
│   ├── equations.json        equation IDs → Lean theorems → Python → tests
│   ├── requirements.json     SSOT requirement → proof/test traceability (REQ-*)
│   ├── bridges.json          bridge and measurement assumptions with falsifiers
│   ├── hypotheses.json       OSF Tables 15, 12, 13 and 16 (predictions, hypotheses, falsifiers), verbatim, PDF-verified
│   ├── blockers.json         SSOT §30.1 release blockers with closure evidence and §32 gate records
│   ├── units.json            base dimensions (AU is its own dimension)
│   ├── epistemic-claims.json proved / tested / assumed / empirical / unresolved
│   ├── symbols.json, configurations.json, revisions.json
│   ├── source-manifest.json  corpus documents and their sha256 pins
│   └── known-conflicts.json  acknowledged open conflicts + corpus defect patterns
├── Apgi/
│   ├── Spec.lean             GENERATED from parameters.json (hash-pinned)
│   ├── Pilot.lean            pilot theorems, unit types, self-enforcing axiom audit
│   ├── Dynamics.lean         hazard, leaky integrator, NE clamp, allostatic step, Ψ, Πⁱ_eff, cusp iff
│   ├── Core.lean             minimal core: excess drive, m₀ = √(2/π), hard-threshold limit,
│   │                         read-out non-interference, exactly-once reset, cusp folds
│   ├── Extensions.lean       extension equations (prediction, DA, urgency, report, strata, loop gain, …)
│   ├── Coverage.lean         a Lean statement for every remaining registered equation
│   ├── Pipeline.lean         the full 15-step pipeline step, trajectory invariants, causal lag,
│   │                         hazard sampler measure, the rejected 17-step orders
│   ├── Strata.lean           L0–L4, geometric spacing and its limitations, τ_Π step rule,
│   │                         H10 as a hypothesis, decoupled Lyapunov bound
│   ├── Epistemic.lean        tier currencies, Tier-3 exit rule, κ calibration rule
│   ├── Stability.lean        TC-13: no division by zero on any trajectory, explicit drive bound,
│   │                         two-sided bound on S, EQ-STEP-1 gain bound
│   ├── Identifiability.lean  TC-08a–c and TC-08g: margin, joint-scale, gain-product and
│   │                         η_θ-weight degeneracies of the event likelihood and the pipeline
│   ├── BoundedStability.lean CL-49–CL-52: bounded forcing, compact invariants, reservoir row sum
│   ├── Broadcast.lean        EQ-BCAST-1 access interface (proposed)
│   ├── ReferenceEstimator.lean  concrete sliding-window estimator (EQ-STD-1)
│   ├── Certificates.lean     learning regimes, sharp bounds, explicit CFG-CORE certificates
│   ├── SmallGain.lean        weighted small gain, EQ-FB-1 (proposed), hybrid ignition (CL-56)
│   ├── StochasticStability.lean  three noise regimes, moment and tail bounds (CL-57)
│   ├── CoupledStrata.lean    L0–L4 cascade, EQ-MS-6 (proposed) (CL-58)
│   ├── ReservoirMemory.lean  reservoir certificates, fading memory, capacity (CL-59)
│   ├── BroadcastGraph.lean   EQ-BCAST-2 routing graph (proposed) (CL-60)
│   └── InformationValue.lean EQ-BCAST-3 information value, conditional DPI (CL-61)
├── docs/                     REPRODUCIBILITY.md, VERIFICATION-REPORT.md, VERIFICATION-LEDGER.md,
│                             REPOSITORY-MAP.md, REMAINING-TASKS.md; generated: traceability-matrix.md,
│                             assumption-inventory.md, record-approval-list.md, v1.2-*.md, ...
└── verification/
    ├── python/               reference implementation, generator, checker, extractor, tests
    ├── data/                 zenodo-v1.1- and zenodo-v1.2-SHA256SUMS.txt (the published deposit manifests, verbatim)
    ├── reports/              conflicts, extraction, proof status, release manifest, traceability.csv,
    │                         v12-release-corpus.json (v1.1 deposit vs v1.2 drafts, TC-21 scan),
    │                         recovery-pipeline.json (TC-08d–g study),
    │                         production-run-report.json (TC-10/TC-14, pinned production core)
    └── verify_all.ps1        the full local routine
```

## Changing the specification

1. Edit `specification/*.json` (never the generated `Apgi/Spec.lean` or the generated docs).
2. `python verification/python/generate_lean.py` — proofs that break report a real change.
3. `python verification/python/make_traceability.py` — regenerates the matrix and inventory.
   Where the v1.2 SSOT draft is present (docs/apgi-v-1-2/, not under version control),
   `python verification/python/make_ssot_tables.py` regenerates its registry-derived parts
   (header, golden vectors, Lean status, theorem and claim registers) and re-pins it; run it
   before source extraction and `generate_lean.py`.
4. Resolving a conflict? Set its entry in `known-conflicts.json` to `"resolved"`;
   the checker fails on stale entries so the record cannot drift.
