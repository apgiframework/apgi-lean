"""Float64 twins of Apgi/BoundedStability.lean and Apgi/Broadcast.lean (CL-26 decomposition).

Lean proves each statement over ℝ. These tests hold the apgi_ref realisation to the same
statements on random admissible parameters, inputs and draws. They also check the one
assumption Lean cannot check: whether the registered reservoir parameters satisfy the
row-sum contraction condition (they do not, for a dense random W at ρ_res ∈ [0.7, 0.95]).
"""
import math
import random
from fractions import Fraction as F

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

import apgi_ref as R
import registry

SETTINGS = settings(max_examples=60, deadline=None, suppress_health_check=[HealthCheck.too_slow])
EQ = {e["id"]: e for e in registry.load("equations.json")["equations"]}
CL = {c["id"]: c for c in registry.load("epistemic-claims.json")["claims"]}
PAR = {p["id"]: p for p in registry.load("parameters.json")["parameters"]}
TOL = 1e-9


# ---------------------------------------------------------------- Step 1: recurrence ----
def test_bounded_forcing_recurrence_exact():
    """Lean: Apgi.bounded_forcing_recurrence, Apgi.bounded_forcing_le_max (exact fractions)."""
    rng = random.Random(26)
    for _ in range(200):
        q = F(rng.randint(0, 99), 100)
        b = F(rng.randint(-50, 50), 10)
        v = [F(rng.randint(-100, 100), 10)]
        for _t in range(40):
            v.append(q * v[-1] + b - F(rng.randint(0, 20), 10))  # any slack ≥ 0
        for t, vt in enumerate(v):
            closed = q ** t * v[0] + b * (1 - q ** t) / (1 - q)
            assert vt <= closed
            assert vt <= max(v[0], b / (1 - q))


def test_bounded_forcing_eventually():
    """Lean: Apgi.bounded_forcing_eventually: the run settles below b/(1 − q) + ε."""
    q, b, v = 0.9, 0.3, 50.0
    for _ in range(400):
        v = q * v + b
    assert v <= b / (1 - q) + 1e-6


# ----------------------------------------------------------------------- reservoir ----
def _row_scaled(rng, n, q):
    W = rng.standard_normal((n, n))
    return W * (q / np.max(np.sum(np.abs(W), axis=1)))


def test_tanh_one_lipschitz():
    """Lean: Apgi.tanh_hasDerivAt, Apgi.abs_tanh_sub_le."""
    rng = np.random.default_rng(1)
    a, b = rng.uniform(-20, 20, 10_000), rng.uniform(-20, 20, 10_000)
    assert np.all(np.abs(np.tanh(a) - np.tanh(b)) <= np.abs(a - b) + 1e-15)


@SETTINGS
@given(st.integers(1, 12), st.integers(1, 4), st.floats(0.05, 0.98), st.integers(0, 2**31))
def test_res_step_lipschitz_and_decay(n, m, q, seed):
    """Lean: Apgi.resStep_lipschitz, Apgi.resStep_contraction, Apgi.resStep_initial_state_decay,
    Apgi.resTraj_echo_state: ‖xₜ − yₜ‖_∞ ≤ qᵗ‖x₀ − y₀‖_∞ under identical inputs."""
    rng = np.random.default_rng(seed)
    W, Win = _row_scaled(rng, n, q), rng.standard_normal((n, m)) * 3
    assert R.reservoir_row_sum_norm(W) <= q + 1e-12
    x, y = rng.uniform(-1, 1, n), rng.uniform(-1, 1, n)
    d0 = np.max(np.abs(x - y))
    for t in range(1, 60):
        z = rng.standard_normal(m) * 5
        xn, yn = R.reservoir_step(x, W, Win, z), R.reservoir_step(y, W, Win, z)
        assert np.max(np.abs(xn - yn)) <= q * np.max(np.abs(x - y)) + TOL
        x, y = xn, yn
        assert np.max(np.abs(x - y)) <= q ** t * d0 + TOL


def test_res_unique_fixed_point():
    """Lean: Apgi.resStep_unique_fixedPoint: iteration from different starts reaches one point."""
    rng = np.random.default_rng(7)
    W, Win, z = _row_scaled(rng, 8, 0.6), rng.standard_normal((8, 2)), np.array([0.4, -1.3])
    pts = []
    for _ in range(5):
        x = rng.uniform(-1, 1, 8)
        for _t in range(200):
            x = R.reservoir_step(x, W, Win, z)
        pts.append(x)
    assert max(np.max(np.abs(p - pts[0])) for p in pts) < 1e-12


@SETTINGS
@given(st.integers(1, 30), st.integers(0, 2**31))
def test_res_readout_bounded(n, seed):
    """Lean: Apgi.resReadout_bounded, Apgi.resReadout_step_bounded: 0 ≤ S_res ≤ Σ|wᵢ|."""
    rng = np.random.default_rng(seed)
    w = rng.standard_normal(n) * 4
    x = R.reservoir_step(rng.uniform(-1, 1, n), rng.standard_normal((n, n)) * 3,
                         rng.standard_normal((n, 2)), rng.standard_normal(2) * 10)
    s = R.reservoir_readout(w, x)
    assert 0.0 <= s <= float(np.sum(np.abs(w))) + TOL


def test_registered_reservoir_does_not_meet_row_sum_condition():
    """The Lean contraction theorems are conditional on maxᵢ Σⱼ|Wᵢⱼ| < 1. A dense Gaussian W of the
    registered size N_res scaled to the registered spectral radius ρ_res ∈ [0.7, 0.95] has
    row-sum norm far above 1, so the theorems do NOT certify such a reservoir: the echo-state
    property for it rests on the weaker spectral-radius heuristic, not on this proof."""
    N = int(PAR["N_res"]["value"])
    lo, hi = float(PAR["rho_res"]["range"]["lo"]), float(PAR["rho_res"]["range"]["hi"])
    W = np.random.default_rng(0).standard_normal((N, N))
    W = W / np.max(np.abs(np.linalg.eigvals(W)))
    for rho in (lo, hi):
        assert R.reservoir_row_sum_norm(rho * W) > 1.0
    assert "row-sum" in " ".join(EQ["EQ-RES-1"].get("claims", {}).values())


# ---------------------------------------------------------------------- multiscale ----
@SETTINGS
@given(st.integers(0, 2**31), st.floats(0.0, 1.0))
def test_ms_all_levels_invariant(seed, rho):
    """Lean: Apgi.msLevelStep_preserves_bounds, Apgi.msReset_preserves_bounds,
    Apgi.msStepL1_preserves_bounds, Apgi.msTraj_invariant, Apgi.msAllLevels_invariant,
    Apgi.msAgg_bounded, Apgi.msAgg_box_bounded (five integrators, Level-1 reset)."""
    rng = random.Random(seed)
    a = [rng.uniform(-3, 0) if i == 0 else rng.uniform(-3, 1) for i in range(5)]
    b = [rng.uniform(0, 3) if i == 0 else a[i] + rng.uniform(0, 3) for i in range(5)]
    lam = [R.leak_gain(0.01, tau) for tau in (0.05, 0.3, 2.0, 15.0, 120.0)]
    c = [rng.uniform(-2, 2) for _ in range(5)]
    G = [rng.uniform(a[i], b[i]) for i in range(5)]
    for _t in range(200):
        if rng.random() < 0.2:
            G = R.ms_reset_level1(G, rho)
        x = [rng.uniform(a[i], b[i]) for i in range(5)]
        G = [R.leak_step(G[i], x[i], lam[i]) for i in range(5)]
        for i in range(5):
            assert a[i] - TOL <= G[i] <= b[i] + TOL
        agg = sum(ci * gi for ci, gi in zip(c, G))
        assert abs(agg) <= sum(abs(c[i]) * max(abs(a[i]), abs(b[i])) for i in range(5)) + TOL


# ----------------------------------------------------------- threshold, refractory ----
@SETTINGS
@given(st.floats(-5, 5), st.floats(-2, 2), st.floats(-2, 2), st.floats(-2, 2), st.floats(-1, 1),
       st.sampled_from([0, 1]), st.floats(0.001, 0.5), st.floats(0.05, 50.0))
def test_threshold_step_bounded(theta, eta, C, V, delta, B, dt, tau):
    """Lean: Apgi.thresholdStep_bounded: |θ' − θ₀| ≤ q|θ − θ₀| + qM with q = e^{−Δt/τ}."""
    theta0 = 0.35
    q, M = math.exp(-(dt / tau)), abs(eta * (C - V) + delta * B)
    th = R.threshold_step(theta, theta0, eta, C, V, delta, B, dt, tau)
    assert abs(th - theta0) <= q * abs(theta - theta0) + q * M + TOL


def test_threshold_traj_bounded():
    """Lean: Apgi.thetaTraj, Apgi.decayFactor_lt_one, Apgi.thresholdTraj_bounded."""
    rng = random.Random(3)
    theta0, eta, delta, dt, tau = 0.35, 0.4, 0.2, 0.01, 0.5
    q, th, th0 = math.exp(-(dt / tau)), 4.0, 4.0
    M = abs(eta) * 2.0 + abs(delta)
    for t in range(1, 2000):
        C, V, B = rng.uniform(-1, 1), rng.uniform(-1, 1), rng.choice([0, 1])
        th = R.threshold_step(th, theta0, eta, C, V, delta, B, dt, tau)
        assert abs(th - theta0) <= q ** t * abs(th0 - theta0) + q * M * (1 - q ** t) / (1 - q) + TOL
        assert abs(th - theta0) <= max(abs(th0 - theta0), q * M / (1 - q)) + TOL


@SETTINGS
@given(st.floats(0.0, 2.0), st.floats(0.001, 0.1), st.floats(0.01, 2.0), st.integers(0, 2**31))
def test_refractory_bounded(delta_ref, dt, tau_ref, seed):
    """Lean: Apgi.refractoryStep, Apgi.coreStep_r_eq, Apgi.refractoryStep_bounded,
    Apgi.refractoryTraj, Apgi.refractoryTraj_le."""
    rng = random.Random(seed)
    r0 = rng.uniform(0, 3)
    cap = max(r0, delta_ref / (1 - math.exp(-(dt / tau_ref))))
    r = r0
    for _t in range(300):
        r = R.refractory_step(r, rng.choice([0, 1]), dt, tau_ref, delta_ref)
        assert -TOL <= r <= cap * (1 + 1e-12) + TOL


# ------------------------------------------------------------------------ pipeline ----
params_st = st.fixed_dictionaries({
    "rho_retain": st.floats(0.0, 1.0), "tau_S": st.floats(0.05, 5.0),
    "delta_ref": st.floats(0.0, 0.5), "delta_reset": st.floats(-0.5, 0.5),
    "eta_theta": st.floats(-1.0, 1.0), "c1": st.floats(-1.0, 1.0), "c2": st.floats(-1.0, 1.0),
    "v1": st.floats(0.0, 1.0), "v2": st.floats(0.0, 1.0), "beta_da": st.floats(-1.0, 1.0),
    "r_max": st.floats(0.0, 50.0), "gamma_sig": st.floats(0.0, 20.0),
    "eta_pred_e": st.floats(0.0, 0.1), "eta_pred_i": st.floats(0.0, 0.1),
    "eps_stab": st.floats(0.5, 2.0), "tau_theta": st.floats(0.05, 20.0),
})


@SETTINGS
@given(params_st, st.floats(0.1, 5.0), st.lists(st.tuples(st.floats(-1, 1), st.floats(-1, 1),
       st.floats(0, 1)), min_size=1, max_size=80))
def test_pipeline_bounded_input_stability(over, A, draws):
    """Lean: Apgi.CoreBox, Apgi.CoreInv, Apgi.CoreBoxAdmissible, Apgi.coreBoxSet,
    Apgi.coreBox_isCompact, Apgi.coreInv_mem_box, Apgi.retain_leak_mem_Icc,
    Apgi.coreStep_preserves_compact_invariant, Apgi.InputBounds, Apgi.forcingBound,
    Apgi.PipeStableAdmissible, Apgi.PipeStableInv, Apgi.predictionStep_mem_Icc,
    Apgi.predError_sub_mean_le, Apgi.pipeLog_bounded, Apgi.pipeStep_preserves_stableInv,
    Apgi.pipeline_bounded_input_stability, Apgi.pipeline_theta_eventually.
    Inputs in [−A, A]; the sliding-window mean of errors in [−2A, 2A] is then at most 2A."""
    p = {**R.CORE_DEFAULTS, **over}
    assert p["eta_pred_e"] * p["pi_max"] <= 1 and p["eta_pred_i"] * p["pi_max"] <= 1
    es, pm = p["eps_stab"], p["pi_max"]
    Ze = (2 * A + 2 * A) / es
    Zi = (2 * A + 2 * A) / es + abs(p["beta_da"])
    L = -(R.M0 * (pm / p["pi_bar_e"] + pm / p["pi_bar_i"]))
    U = pm / p["pi_bar_e"] * Ze + pm / p["pi_bar_i"] * Zi
    M = abs(p["eta_theta"]) * (abs(p["c1"]) * max(abs(L), abs(U)) + abs(p["c2"]) + abs(p["v1"]) * Ze
                               + abs(p["v2"]) * Zi) + abs(p["delta_reset"])
    q = math.exp(-(p["dt"] / p["tau_theta"]))
    qr = math.exp(-(p["dt"] / p["tau_ref"]))
    R_th = q * M / (1 - q)
    R_r = p["delta_ref"] / (1 - qr)
    s = R.core_state(p)
    for xe, xi, u in draws:
        s, log = R.core_step(s, A * xe, A * xi, p, u)
        assert L - TOL <= s["S"] <= U * (1 + 1e-12) + TOL
        assert abs(s["theta"] - p["theta0"]) <= R_th * (1 + 1e-12) + TOL
        assert s["theta"] >= R.THETA_FLOOR
        assert -TOL <= s["r"] <= R_r * (1 + 1e-12) + TOL
        assert -A - TOL <= s["xhat_e"] <= A + TOL and -A - TOL <= s["xhat_i"] <= A + TOL


# ----------------------------------------------------------------------- broadcast ----
@SETTINGS
@given(st.lists(st.booleans(), min_size=1, max_size=12), st.booleans(), st.integers())
def test_broadcast_interface(designated, ignition, content):
    """Lean: Apgi.broadcast, Apgi.broadcast_off, Apgi.broadcast_on, Apgi.broadcast_content_consistency,
    Apgi.broadcast_ignition_dependency, Apgi.pipeBroadcast, Apgi.pipeBroadcast_isSome_iff."""
    got = [R.broadcast(designated, ignition, content, r) for r in range(len(designated))]
    for r, g in enumerate(got):
        assert (g is not None) == (ignition and designated[r])
        if not ignition:
            assert g is None
    assert len({g for r, g in enumerate(got) if designated[r]}) <= 1


def test_broadcast_is_proposed_extension():
    """The interface is a proposed architectural extension, not a canonical equation (author
    approval of the record, 2026-12-16, does not change its record status)."""
    e = EQ["EQ-BCAST-1"]
    assert e["record_status"] == "Proposed" and e["approved_by"]


# ------------------------------------------------------------------ CL-26 decomposition ----
def test_cl26_split_into_obligations():
    """CL-26 stays unresolved; the provable obligations are separate proved claims (CL-49–52,
    and the round-102 partial results CL-56–62), and the three open obligations CL-53–55 are
    recorded as unresolved."""
    assert CL["CL-26"]["status"] == "unresolved"
    proved = [c for c in CL.values() if c.get("splits") == "CL-26" and c["status"] == "proved"]
    open_ = [c for c in CL.values() if c.get("splits") == "CL-26" and c["status"] == "unresolved"]
    assert len(proved) == 11 and len(open_) == 3
    assert {c["id"] for c in open_} == {"CL-53", "CL-54", "CL-55"}
    for c in proved:
        assert c["evidence"]
