# Independent mathematical review: brief

Lean checks that each theorem follows from its premises. It cannot check that the premises and the
statement express the scientific proposition intended. That is what an independent reviewer is asked to
judge. Review requirements B-07 and B-17 are currently waived by the author; this brief exists so a
reviewer can start without reading the whole repository.

## What to review, in priority order

1. **CL-26 decomposition** (`Apgi/BoundedStability.lean`; claims CL-49–CL-55).
   - Do CL-49–CL-52 state what their names say, and only that? Check every hypothesis of
     `PipeStableAdmissible`, `CoreBoxAdmissible` and `pipeline_bounded_input_stability`.
   - Is the reference-mean bound along the trajectory (`hμe`, `hμi`) an acceptable assumption for
     the sliding-window estimator of `apgi_ref`? It holds there, because the window mean of errors
     each bounded by b − a is bounded by b − a. It is stated, not derived, because `RefEstimator`
     is abstract.
   - Are CL-53–CL-55 the right open obligations, and is anything missing from them?
2. **Reservoir contraction** (`resStep_contraction`, `resStep_initial_state_decay`).
   - The condition is maxᵢ Σⱼ|Wᵢⱼ| < 1. The registered ρ_res is a spectral radius, and a dense
     Gaussian reservoir at that radius fails the condition
     (`test_registered_reservoir_does_not_meet_row_sum_condition`). Is the scope note on EQ-RES-1
     sufficient to stop the theorem being cited for the registered reservoir?
3. **Broadcast interface** (`Apgi/Broadcast.lean`, `BroadcastGraph.lean`, `InformationValue.lean`;
   EQ-BCAST-1–3, CL-60, CL-61). Confirm that no text presents these definitional properties as
   results about neural communication. Check that I(Y;M|H) in nats is never converted to κ.
4. **Round-102 partial results** (CL-56–CL-62). For each, check that the hypotheses are
   stated in the claim text and that the text does not claim more than the theorem proves:
   - the small-gain certificate and the proposed laws EQ-FB-1 and EQ-MS-6 (`SmallGain.lean`,
     `CoupledStrata.lean`);
   - the noise regimes (`StochasticStability.lean`), in particular the drift hypothesis of
     `conditional_drift_to_recurrence`;
   - the reservoir certificates (`ReservoirMemory.lean`), against
     `verification/reports/reservoir-certificates.json`.
5. **Thermodynamic bridges** (EQ-LAND-1, EQ-BR-1–3; `Apgi/Coverage.lean`). Check that the unit and
   κ conventions match the physics they cite.

## How to reproduce

```bash
lake exe cache get && lake build --wfail
python -m venv .venv && .venv/bin/pip install -r verification/python/requirements.txt
.venv/bin/python verification/python/check_consistency.py
cd verification/python && ../../.venv/bin/python -m pytest -q
```

## What a review should produce

A list of statements the reviewer judges mis-stated, over-claimed or missing a hypothesis, each with
the theorem name, plus a sign-off that the remaining statements match their registry text. The
author records the outcome against B-07 and B-17.
