# APGI verification system

Machine-checked consistency, proofs, and numerical tests for the APGI (Allostatic Precision-Gated Ignition) specification, measured against the APGI Single Source of Truth (SSOT), framework v1.2.

[![APGI verification](https://github.com/apgiframework/apgi-lean/actions/workflows/lean_action_ci.yml/badge.svg)](https://github.com/apgiframework/apgi-lean/actions/workflows/lean_action_ci.yml)
[![Lean](https://img.shields.io/badge/Lean-4.36.0-5b6b7f)](lean-toolchain)
[![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-5b6b7f)](verification/python/requirements.txt)
[![License: MIT](https://img.shields.io/badge/code-MIT-2a5db0)](LICENSE)
[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.21632263-2a5db0)](https://doi.org/10.5281/zenodo.21632263)

[Paper](https://doi.org/10.5281/zenodo.21632263) · [Specification](specification/) · [Quickstart](#quickstart) · [Documentation](docs/VERIFICATION-REPORT.md) · [Archive](https://doi.org/10.5281/zenodo.21632263)

![APGI Lean verification architecture: the SSOT and pinned sources feed a registry that Lean, the Python checks and the source extraction check, and that generates the traceability and audit reports](docs/img/apgi-lean-verification-scheme.svg)

> A Lean proof establishes a consequence of a definition. It is never evidence that APGI describes the brain. See `specification/epistemic-claims.json` and `docs/assumption-inventory.md`.

## What this repository does

APGI is specified in a numbered Single Source of Truth, in four papers and in a locked OSF pre-registration. This repository turns that specification into a machine-readable registry (`specification/*.json`) and checks the registry three ways:

- it generates the Lean definitions and proves properties of them;
- it runs numerical tests of the same definitions and of the pinned production code;
- it checks every registered value, table cell and locator against the sha256-pinned source documents.

Every statement in the registry carries a status: proved, conditional, tested, located, registered, assumed or empirical. The status says what kind of evidence stands behind it, so nothing proved is mistaken for something empirical.

## Status and scope

State as of 2026-12-10, for APGI v1.2.

- **Lean work is complete for this SSOT.** Every registry claim with a Lean target is proved, except CL-26, which needs an equation the SSOT does not state. CL-26 is split into independently verifiable obligations: four are proved conditionally (CL-49–CL-52, `Apgi/BoundedStability.lean`) and three stay open (CL-53–CL-55); none of them closes CL-26. Round 102 adds conditional partial results for each open obligation and for the reservoir and broadcast extensions (CL-56–CL-62; modules `ReferenceEstimator`, `Certificates`, `SmallGain`, `StochasticStability`, `CoupledStrata`, `ReservoirMemory`, `BroadcastGraph`, `InformationValue`). They are Proposed records awaiting the author's approval, and CL-26, CL-53, CL-54 and CL-55 stay unresolved.
- **CI passes on `main`.** The workflow runs `lake build --wfail` and the Python suite.
- **The v1.2 release is in progress.** The OSF Amendment 2 update was filed on 2026-12-09 (registration DOI unchanged, 10.17605/OSF.IO/YK29G). The Zenodo v1.2 DOI 10.5281/zenodo.25024109 is reserved; the record is not yet published. After publication the sources are re-pinned to the published v1.2 files (release blocker B-16; steps in `docs/REMAINING-TASKS.md`).
- **Out of scope:** empirical data, analysis code and the application layer (comparing analysis code with the pre-registration, TC-25) live with the protocols, not here.

## Highlights

- **What Lean checks.** Bounds, monotonicity, invariance and conditional properties of the registered definitions, including bounded-state invariants of the full 15-step pipeline along every trajectory. `lake build --wfail` fails on any `sorry` or warning, and every theorem's axiom list is pinned to `propext`, `Classical.choice` and `Quot.sound`.
- **What the Python tests check.** Float64 twins of the theorems, golden vectors at 50 digits, timestep refinement, NaN and overflow handling, the parameter-recovery gate on synthetic data, and cross-checks of the pinned reference implementation. Known production divergences are strict expected failures, so a fix fails CI until it is recorded.
- **What stays an assumption or an empirical question.** Bridges between tiers, registered hypotheses and the claims that carry an explicit extra hypothesis. They are stated as hypotheses and never proved.
- **One command to build:** `lake exe cache get && lake build --wfail`
- **Full verification report:** [`docs/VERIFICATION-REPORT.md`](docs/VERIFICATION-REPORT.md). The detailed ledger of every check is [`docs/VERIFICATION-LEDGER.md`](docs/VERIFICATION-LEDGER.md), and the traceability matrix is [`docs/traceability-matrix.md`](docs/traceability-matrix.md).

## Quickstart

```bash
git clone https://github.com/apgiframework/apgi-lean && cd apgi-lean

# Lean: every theorem and every axiom pin (needs about 15 GB free)
lake exe cache get && lake build --wfail

# Python: registry, consistency and tests
python -m venv .venv && source .venv/bin/activate
pip install -r verification/python/requirements.txt
python verification/python/generate_lean.py --check     # Spec.lean matches the registry hash
python verification/python/check_consistency.py         # no unacknowledged or stale conflicts
cd verification/python && python -m pytest -q
```

Source extraction against the published PDFs needs one more package (`pip install pypdf`) and the document folders, so it is not part of the default run. See `docs/REPRODUCIBILITY.md`.

## Reproducibility

- **Toolchain:** Lean `v4.36.0` (`lean-toolchain`) and Mathlib `v4.36.0` (`lake-manifest.json`). Python 3.11 is the reference environment and 3.12 is also tested.
- **Pinned inputs:** every source document is pinned by sha256 in `specification/source-manifest.json`. The v1.1 Zenodo deposit manifest is committed in `verification/data/`. The v1.2 working drafts are not committed; only their pins are.
- **Generated files:** `Apgi/Spec.lean`, the traceability matrix, the assumption inventory and the reports are generated from the registry and are checked by tests for being current. Do not edit them by hand.
- **The exact procedure** for a clean clone, including the production cross-checks, is in [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md).

## Repository map

| Path | Contents |
| --- | --- |
| `specification/` | The canonical registry: parameters, equations, requirements, bridges, hypotheses, blockers, claims, sources. |
| `Apgi/` | Lean 4 modules. `Spec.lean` is generated from the registry; the others hold the definitions and proofs. |
| `verification/python/` | Reference implementation, generator, consistency checker, source extractor and tests. |
| `verification/reports/` | Generated reports: proof status, extraction, release manifest, traceability. |
| `verification/data/` | The published v1.1 deposit manifest. |
| `docs/` | Reports and generated documents. Start with `VERIFICATION-REPORT.md`; the full tree is in [`docs/REPOSITORY-MAP.md`](docs/REPOSITORY-MAP.md). |

To change the specification, edit `specification/*.json` and regenerate; the steps are in [`docs/REPOSITORY-MAP.md`](docs/REPOSITORY-MAP.md).

## How this relates to the other APGI repositories

- **[apgi-framework](https://github.com/apgiframework/apgi-framework):** the companion code for the four APGI papers, including their figure and simulation scripts (tag `v1.1.0`).
- **[apgi-implementation](https://github.com/apgiframework/apgi-implementation):** the reference implementation of the v1.2 core. It is cross-checked here at the commit recorded in `specification/known-conflicts.json` (`production.commit`).
- **[apgi-validation](https://github.com/apgiframework/apgi-validation):** the application layer. Its `apgi_core` package is cross-checked here at a pinned commit; comparing its analysis code with the pre-registration is outside this repository.
- **apgi-lean (this repository):** the registry, the Lean proofs and the verification routines.

## Validation and limitations

- A passing build means the registered definitions have the stated properties. It does not mean the framework describes the brain.
- Conditional theorems carry an explicit hypothesis; for example, the upper bound on S needs a bound on S_inst, and the Lyapunov bound is proved at loop gain 0. The full list is in `docs/assumption-inventory.md`.
- The pinned production code is checked step for step against the reference, but divergences recorded in the registry stay open until fixed.
- Release blockers B-07 (second reader) and B-17 (external reviewers) were waived by the author on 2026-12-09 and were not performed. No independent human review of the registry has taken place.
- The same toolchain made the changes and ran the checks, so the results depend on the pinned sources being the right ones.

## Citation

Cite the APGI release that this repository verifies. Until the v1.2 record is published, use the all-versions Zenodo DOI:

```bibtex
@misc{apgi_verification,
  author = {Pesochin, Dimitry},
  title  = {{APGI} verification system},
  year   = {2026},
  doi    = {10.5281/zenodo.21632263},
  url    = {https://github.com/apgiframework/apgi-lean}
}
```

After the release, cite the version DOI (10.5281/zenodo.25024109 once published) and the repository tag.

## License

Code: MIT (`LICENSE`). Registry records and documentation text: CC BY 4.0.
