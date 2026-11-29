# APGI verification system

Machine-checked consistency, proofs, and numerical tests for the APGI
(Allostatic Precision-Gated Ignition) specification, measured against the APGI
Single Source of Truth (SSOT), framework v1.2.

A Lean proof establishes a consequence of a definition. It is never evidence
that APGI describes the brain. See `specification/epistemic-claims.json` and
`docs/assumption-inventory.md`.

## What is verified, and how

- **Proved (Lean 4, Mathlib):** bounds, monotonicity, invariance and conditional
  properties of the registered definitions, including bounded-state invariants of
  the full 15-step pipeline along every trajectory. `lake build --wfail` fails on
  any `sorry` or warning; every theorem's axiom list is pinned with `#guard_msgs`.
- **Conditional:** theorems that carry an explicit extra hypothesis (for example the
  upper bound on S needs a bound on S_inst; the Lyapunov bound is proved at loop gain 0).
- **Tested:** float64 twins of every theorem (Hypothesis), golden vectors at 50 digits,
  timestep-refinement convergence, NaN/Inf and overflow handling (TC-13), the §17
  parameter-recovery gate on synthetic data (TC-08), a cross-implementation distributional
  test (TC-19), and cross-checks of the pinned production code: its core equals the
  reference step for step (TC-04), and its clamped-step fraction, operating point and
  stimulus-free event rate are reported (TC-10, TC-14; `verification/reports/production-run-report.json`).
  Known production divergences are strict xfails, so a fix fails CI until it is recorded.
- **Located:** every SSOT section locator in the registry and in the Lean, Python and CI sources
  resolves against the numbered SSOT, and anchored locators (an equation's own locator, a
  requirement's conformance test, the claim register) must cite the section that holds the record
  (`verification/python/ssot_locators.py`; CI uses the committed `verification/reports/ssot-index.json`).
- **Registered (OSF):** seven tables, the hypothesis ↔ prediction-code concordance (Appendix E) and seven exclusion and data-admissibility passages of the locked pre-registration are in
  `specification/hypotheses.json`, cell for cell: the Master Prediction Register (Table 15), the
  falsifiable hypothesis register (Table 12), the non-falsifiable, conditional or asymmetric
  commitments (Table 13) the framework-level falsifiers F1, F2 and F_res (Table 16) the falsification criteria by epistemic tier and severity (Table 17) and the prediction protocols, Pred 0.A to 7.G (Table 19), plus Appendix E's 15 H ↔ Pred items, the protocol-specific sample sizes and exclusion criteria (Table 3) and the exclusion and admissibility rules (§4.2.1, §4.3.2, the Protocol 1, 4 and 6 gates and thresholds), one record per sentence. Source extraction checks every row against the sha256-pinned PDF and
  that the rows reproduce each table with nothing dropped or added; a cross-table check finds
  where the record disagrees with itself (two open tier conflicts, KC-OSF-TIER-1F and
  KC-OSF-TIER-H5; Table 17 against Table 15 adds F38; Table 19 against Table 15 adds F39; Appendix E against Table 12 omits 3.C under H5, already named in
  KC-OSF-TIER-H5; the admissibility rules add F40–F45). Every power statement of Table 3 is recomputed (`verification/python/osf_power.py`). Round 85 registers the record's prose: 68 prose registers, 1,351 records (one per heading, sentence or bullet), covering the protocol bodies of §7 without a gap and §3, §4 and Appendices A–C between their tables (`sections` in hypotheses.json gives the order); every count, total, α allocation and power statement checked in them recomputes (`verification/python/test_methods.py`). The author's answers to F40–F45 are eight errata (`hypotheses.json` `errata`, Amendment 2 §A2.6), each bound to the locked words it corrects; the records stay the locked text. Round 86 registers the rest: Tables 1, 2, 4–11, 14, 18 and 20–23 as cell registers (169 rows) and the front matter, §1–§2 and the §5, §6 and Appendix D headings as prose (260 records), so every table of the record is registered and the record is registered from its first page to the end of Appendix E without a gap (only the References are not). The cross-checks this allows (`verification/python/test_tables.py`) find the per-protocol tables 5–11 consistent with Tables 15 and 19 in their codes and report seven disagreements of the record with itself or with the SSOT (F46–F52). Round 87 answers them as Amendment 2 errata A2-E9 … A2-E35 (one decision rule per prediction code; every κ band named κ_syn) and keeps the OSF reduced precision equation as a named variant of EQ-PREC-ODE-1, with the decomposition, equivalence condition and bounded equilibrium proved in Lean (`verification/python/test_errata_f46_f52.py`). Round 88 answers F37, F38 and F39 the same way (A2-E36 … A2-E41: Table 17's severity is the Table 15 tier of the code whose falsifier a row states, detected by `check_consistency.py` and acknowledged as KC-OSF-T17-SEVERITY; Table 15 fills Table 19's omissions; the OSF's u(t) is SSOT S_inst; `verification/python/test_errata_r88.py`). TC-26 passes on the record side; comparing analysis code with the record stays with the application layer (TC-25).
- **Release corpus (v1.1 → v1.2):** the v1.1 Zenodo deposit manifest is committed
  (`verification/data/zenodo-v1.1-SHA256SUMS.txt`); `verification/python/release_corpus.py` matches
  each deposit file to its v1.2 draft and source pin, scans both for the corpus defect patterns
  (TC-21; `docs/v1.2-release-corpus.md`), and with `--export` rejects a PDF rendering of the SSOT
  that is not the current draft. The 17-row execution table of the Mathematical Specification and
  the 15-step SSOT pipeline are mapped step by step (EQ-PIPE-1 crosswalk).
- **Release state:** `specification/blockers.json` registers the 18 SSOT release blockers (12 closed)
  and generates the SSOT's blocker table and gate records; `verification/reports/doi-check.json`
  records the Crossref/DataCite check of every bibliography DOI; the declared operating point
  OP-V12 (`configurations.json`) is proved in Lean and used by the reference and production.
- **Assumed / empirical:** bridges and registered hypotheses (`specification/bridges.json`,
  CL-* claims). They are stated as hypotheses and never proved.

`docs/traceability-matrix.md` maps every requirement to its Lean theorems and tests;
`docs/assumption-inventory.md` lists every hypothesis those results rest on. Both are
generated from the registry.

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
│   └── Identifiability.lean  TC-08a–c and TC-08g: margin, joint-scale, gain-product and
│                             η_θ-weight degeneracies of the event likelihood and the pipeline
├── docs/                     REMAINING-TASKS.md, REPRODUCIBILITY.md, VERIFICATION-REPORT.md,
│                             traceability-matrix.md, assumption-inventory.md (generated)
└── verification/
    ├── python/               reference implementation, generator, checker, extractor, tests
    ├── data/                 zenodo-v1.1-SHA256SUMS.txt (the published v1.1 deposit manifest, verbatim)
    ├── reports/              conflicts, extraction, proof status, release manifest, traceability.csv,
    │                         v12-release-corpus.json (v1.1 deposit vs v1.2 drafts, TC-21 scan),
    │                         recovery-pipeline.json (TC-08d–g study),
    │                         production-run-report.json (TC-10/TC-14, pinned production core)
    └── verify_all.ps1        the full local routine
```

## Run locally

See `docs/REPRODUCIBILITY.md` for the exact environment. In short:

```bash
lake exe cache get && lake build --wfail          # Lean (needs ~15 GB free)

pip install -r verification/python/requirements.txt
python verification/python/generate_lean.py --check
python verification/python/check_consistency.py
python verification/python/make_traceability.py --check
APGI_IMPL_PATH=path/to/apgi-implementation python verification/python/production_report.py --check
cd verification/python && python -m pytest -q --junitxml=../reports/junit.xml && cd ../..
python verification/python/make_report.py --junit verification/reports/junit.xml --lean-ok
python verification/python/extract_sources.py --corpus path/to/published-pdfs --corpus path/to/apgi-v-1-2 --write
                                                                 # verify evidence against sha256 pins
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

## License

Code: MIT (`LICENSE`). Registry records and documentation text: CC BY 4.0.
