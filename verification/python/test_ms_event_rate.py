"""SSOT §9.5 (EQ-RESET-2, F53 follow-up) and TC-14: the stimulus-free event rate in multi-scale mode at OP-V12.

The committed report verification/reports/ms-event-rate.json is made by ms_event_rate.py (verify_all.ps1 runs
it). These tests check that it is current, reproduce one run per mode exactly, and check the rates against an
independent Gaussian approximation and against what EQ-RESET-2 implies for the levels ℓ ≥ 2.
"""
import json

import numpy as np
import pytest

import apgi_ref as R
import ms_event_rate as M


@pytest.fixture(scope="module")
def report():
    return json.loads(M.REPORT.read_text(encoding="utf-8"))


def test_report_is_current(report):
    """The committed report was made from this design and this code; rerun ms_event_rate.py if this fails."""
    assert report["design_sha256"] == M.design_hash()
    assert report["source_sha256"] == M.source_hash()
    assert report["design"] == M.DESIGN
    assert set(report["modes"]) == set(M.MODES)


@pytest.mark.parametrize("mode", M.MODES)
def test_first_run_reproduces(report, mode):
    """Run 0 of every mode, recomputed from the seed, gives the committed event count."""
    seq = np.random.SeedSequence(M.DESIGN["seed"]).spawn(M.DESIGN["runs"])[0]
    assert M.run(mode, seq)["events"] == report["modes"][mode]["per_run_events"][0]


def test_reported_at_op_v12(report):
    """TC-14: γ_sig·θ₀, σ(−γ_sig·θ₀) and the floor hazard are reported, at the declared point OP-V12 (B-13)."""
    op = report["operating_point"]
    assert (M.DESIGN["gamma_sig"], M.DESIGN["theta0"], M.DESIGN["r_max"]) == (7.5, 0.62, 10.0)
    assert op["gamma_sig_theta0"] == pytest.approx(4.65)
    assert op["propensity_floor"] == pytest.approx(0.009471, abs=1e-6)
    assert op["baseline_rate"] == pytest.approx(0.094710, abs=1e-6)


@pytest.mark.parametrize("mode", M.MODES)
def test_rate_matches_gaussian_approximation(report, mode):
    """Independent check: with S ~ N(mean, sd²) at its measured moments, r_max·E[σ(γ_sig(S − θ₀))] (80-point
    Gauss–Hermite) lies inside the simulated rate's 95% interval."""
    r = report["modes"][mode]
    x, w = np.polynomial.hermite_e.hermegauss(80)
    w = w / w.sum()
    S = r["S_mean_mean_over_runs"] + r["S_sd_mean_over_runs"] * x
    approx = M.DESIGN["r_max"] * float(np.sum(w / (1.0 + np.exp(-M.DESIGN["gamma_sig"] * (S - M.DESIGN["theta0"])))))
    lo, hi = r["rate_ci95_normal"]
    assert lo <= approx <= hi


def test_single_level_noise_raises_rate_above_floor(report):
    """SSOT §9.3: noise in S raises the realized rate above the floor hazard (the logistic is convex below its
    midpoint). In the single-level core the whole interval lies above r_max·σ(−γ_sig·θ₀)."""
    r = report["modes"]["single_level"]
    assert r["rate_ci95_normal"][0] > report["operating_point"]["baseline_rate"]


@pytest.mark.parametrize("mode", [m for m in M.MODES if m != "single_level"])
def test_multi_scale_rate_is_at_the_floor(report, mode):
    """Multi-scale, stimulus-free: S = Σ w_ℓ G_ℓ has a far smaller spread than the single-level S (τ₁ ≈ 6.65 s
    against τ_S = 0.3 s, weights 1/4), so the realized rate sits at the floor hazard: the floor lies inside the
    interval and the rate is below the single-level rate."""
    r = report["modes"][mode]
    lo, hi = r["rate_ci95_normal"]
    assert lo <= report["operating_point"]["baseline_rate"] <= hi
    assert r["S_sd_mean_over_runs"] < 0.1 * report["modes"]["single_level"]["S_sd_mean_over_runs"]
    assert hi < report["modes"]["single_level"]["rate_ci95_normal"][0]


def test_level1_reset_leaves_higher_levels_untouched(report):
    """EQ-RESET-2 (Lean: msStepL1_higher_indep): with the same draws, G_ℓ for ℓ ≥ 2 follow the same path whether
    or not Level-1 resets happen, so their RMS is identical; the all-level reset lowers it."""
    l1 = report["modes"]["multi_scale_L1_reset"]["level_rms_of_weighted_G"]
    no = report["modes"]["multi_scale_no_reset"]["level_rms_of_weighted_G"]
    al = report["modes"]["multi_scale_all_reset"]["level_rms_of_weighted_G"]
    assert l1[1:] == no[1:]
    assert al[1] < l1[1]
    assert l1[0] < no[0]


def test_level_timescales_are_geometric(report):
    """EQ-GEO-1: τ_ℓ = τ₀·k^ℓ with τ₀ = 0.05 s, k = 133 (6.65 s, 14.74 min, 32.68 h, 181.1 d)."""
    taus = report["level_taus_s"]
    assert taus[0] == pytest.approx(6.65)
    assert taus[1] / 60 == pytest.approx(14.74, abs=0.01)
    assert taus[2] / 3600 == pytest.approx(32.68, abs=0.01)
    assert taus[3] / 86400 == pytest.approx(181.1, abs=0.1)
    assert taus == pytest.approx([R.geo_timescale(l) for l in range(1, 5)], rel=1e-9)
