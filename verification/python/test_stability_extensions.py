"""Float64 twins of the CL-26 follow-up modules: Apgi/ReferenceEstimator.lean, Certificates.lean,
SmallGain.lean, StochasticStability.lean, CoupledStrata.lean, BroadcastGraph.lean and
InformationValue.lean.

Lean proves each statement over ℝ. These tests hold the apgi_ref twins to the same statements on
random admissible inputs. None of them is evidence about the brain; EQ-FB-1, EQ-MS-6, EQ-BCAST-2
and EQ-BCAST-3 are proposed extensions, not SSOT equations.
"""
import math
import random

import numpy as np
import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

import apgi_ref as R
import registry

SETTINGS = settings(max_examples=60, deadline=None, suppress_health_check=[HealthCheck.too_slow])
TOL = 1e-9
EQ = {e["id"]: e for e in registry.load("equations.json")["equations"]}
CL = {c["id"]: c for c in registry.load("epistemic-claims.json")["claims"]}


# ------------------------------------------------------- reference estimator ----
@SETTINGS
@given(st.integers(2, 30), st.lists(st.floats(-5, 5), min_size=0, max_size=60), st.floats(-5, 5))
def test_reference_window(cap, w, eps):
    """Lean: Apgi.refPush_length, Apgi.refPush_eq_append, Apgi.refWindow_excludes_current,
    Apgi.refWindow_mean_bounded, Apgi.refWindow_variance_nonneg, Apgi.refWindow_variance_le,
    Apgi.refWindow_sd_bounded, Apgi.reference_estimator_L2_bound. core_step's push agrees."""
    w = w[-cap:]
    new = R.ref_push(cap, w, eps)
    assert len(new) == min(len(w) + 1, cap) and new[-1] == eps
    st_ = {"ref_e": list(w)}
    st_["ref_e"].append(eps)
    del st_["ref_e"][:-cap]
    assert st_["ref_e"] == new
    mu, sd = R._ref_stats(w)                          # statistics used for ε are pre-push
    E = max([abs(x) for x in w], default=0.0)
    assert abs(mu) <= E + TOL and 0 <= sd <= max(1.0, E) + TOL
    if len(w) >= 2:
        m2 = sum(x * x for x in w) / len(w)
        assert mu ** 2 + sd ** 2 == pytest.approx(m2, abs=1e-9)
        assert sd ** 2 <= E ** 2 + TOL


def test_reference_sd_can_be_zero():
    """Lean: Apgi.refWindow_sd_zero: a constant window has σ_ref = 0, so no positive lower SD is
    guaranteed and |z| ≤ |ε − μ|/(σ_min + ε_stab) needs σ ≥ σ_min as a hypothesis."""
    assert R._ref_stats([0.7, 0.7])[1] == 0.0
    z = R.standardize(1.0, 0.7, 0.0)
    assert z == pytest.approx(0.3 / R.EPS_STAB)


@SETTINGS
@given(st.floats(-10, 10), st.floats(-5, 5), st.floats(0, 3), st.floats(0, 3))
def test_standardize_sharp_bound(eps, mu, smin, extra):
    """Lean: Apgi.standardize_sharp_bound: σ ≥ σ_min ⇒ |z| ≤ |ε − μ|/(σ_min + ε_stab)."""
    z = R.standardize(eps, mu, smin + extra)
    assert abs(z) <= abs(eps - mu) / (smin + R.EPS_STAB) * (1 + 1e-12) + TOL


# --------------------------------------------------------- learning regimes ----
@SETTINGS
@given(st.floats(0, 4), st.floats(-5, 5), st.floats(-5, 5))
def test_learning_regimes(g, xhat, x):
    """Lean: Apgi.learning_regime_error, Apgi.learning_regime_contracting,
    Apgi.learning_regime_unstable, Apgi.learning_regime_strict_growth,
    Apgi.learning_regime_overshoot: |x̂' − x| = |1 − g|·|x̂ − x|."""
    e1 = abs(R.gain_step(xhat, x, g) - x)
    assert e1 == pytest.approx(abs(1 - g) * abs(xhat - x), abs=1e-9)
    if 1e-6 < g < 2 - 1e-6:
        assert abs(1 - g) < 1
    if g >= 2:
        assert e1 >= abs(xhat - x) - 1e-9
    if g > 1:
        assert not (0 <= R.gain_step(0.0, 1.0, g) <= 1)


@SETTINGS
@given(st.floats(0, 1.99), st.floats(0, 3), st.integers(0, 2**31))
def test_prediction_ball(G, r, seed):
    """Lean: Apgi.prediction_ball_step, Apgi.prediction_ball_radius: for 0 ≤ G < 2 the ball of
    radius R = 2r/(2 − G) around the observation centre is invariant when |x − c| ≤ r."""
    rng = random.Random(seed)
    Rad, c = 2 * r / (2 - G), rng.uniform(-3, 3)
    xhat = c + rng.uniform(-Rad, Rad)
    for _ in range(200):
        xhat = R.gain_step(xhat, c + rng.uniform(-r, r), G)
        assert abs(xhat - c) <= Rad + 1e-9


def test_registered_eta_range_is_contracting():
    """Lean: Apgi.cfgCore_learning_gain_bounded: η ∈ (0, 0.2) and Π_max = 10 give
    η·Π_max ∈ (0, 2); η·Π_max ≤ 1 exactly when η ≤ 0.1 (the old PipeStableAdmissible range)."""
    P = {p["id"]: p for p in registry.load("parameters.json")["parameters"]}
    rng = P["eta_pred"]["range"]
    lo, hi = float(rng["lo"]), float(rng["hi"])
    assert (lo, hi) == (0.0, 0.2) and R.CORE_DEFAULTS["pi_max"] == 10.0
    for eta in np.linspace(lo, hi, 41)[1:-1]:
        g = eta * R.CORE_DEFAULTS["pi_max"]
        assert 0 < g < 2 and ((g <= 1) == (eta <= 0.1 + 1e-15))


# ------------------------------------------------------------- small gain ----
@SETTINGS
@given(st.integers(1, 8), st.floats(0.05, 1.0), st.integers(0, 2**31))
def test_feedback_contraction(n, gmin, seed):
    """Lean: Apgi.feedback_interval_preserving, Apgi.fbStep_gain_inequality,
    Apgi.apgi_feedback_gain_certificate, Apgi.apgi_feedback_contraction (EQ-FB-1, proposed)."""
    rng = np.random.default_rng(seed)
    g = rng.uniform(gmin, 1, n)
    h = rng.uniform(0, 1, n) * (1 - g)
    P = rng.uniform(0, 1, (n, n))
    P /= P.sum(1, keepdims=True)
    A = R.fb_gain(g, h, P)
    assert np.all(A >= -TOL) and np.all(A.sum(1) <= 1 - gmin + 1e-9)
    a, b = rng.uniform(-2, 2, n), rng.uniform(-2, 2, n)
    d0 = np.max(np.abs(a - b))
    for t in range(1, 40):
        x = rng.uniform(-1, 1, n)
        a, b = R.fb_step(g, h, P, x, a), R.fb_step(g, h, P, x, b)
        assert np.max(np.abs(a - b)) <= (1 - gmin) ** t * d0 + TOL
    lo, hi = -1.0, 1.0
    y = rng.uniform(lo, hi, n)
    assert np.all((R.fb_step(g, h, P, rng.uniform(lo, hi, n), y) >= lo - TOL))


@SETTINGS
@given(st.floats(-30, 30), st.floats(-30, 30), st.floats(-10, 10), st.floats(0, 5))
def test_ignition_lipschitz(s1, s2, k, theta):
    """Lean: Apgi.abs_logistic_sub_le, Apgi.ignitionProb_lipschitz,
    Apgi.hazard_probability_lipschitz: |ΔB| ≤ |k|/4·|ΔS|, |ΔP| ≤ r·dt·|k|/4·|ΔS|."""
    b1, b2 = R.ignition_prob(k, s1, theta), R.ignition_prob(k, s2, theta)
    assert abs(b1 - b2) <= abs(k) / 4 * abs(s1 - s2) + TOL
    r, dt = 10.0, 0.01
    assert abs(R.hazard_prob(r, b1, dt) - R.hazard_prob(r, b2, dt)) <= \
        r * dt * abs(k) / 4 * abs(s1 - s2) + TOL


def test_coupled_ignition_mismatch():
    """Lean: Apgi.drawEvent_mismatch_iff, Apgi.coupled_ignition_mismatch_probability: under one
    shared uniform draw the two events differ with probability exactly |p₁ − p₂|."""
    rng = np.random.default_rng(4)
    u = rng.uniform(0, 1, 400_000)
    for p1, p2 in ((0.2, 0.5), (0.9, 0.1), (0.3, 0.3)):
        freq = np.mean((u < p1) != (u < p2))
        assert freq == pytest.approx(abs(p1 - p2), abs=4e-3)


def test_hybrid_expected_contraction():
    """Lean: Apgi.expected_transition_contraction, Apgi.hybrid_feedback_stability:
    E|F_u(x) − F_u(y)| ≤ L·d + J·|p(x) − p(y)| for the hazard-switched hybrid step."""
    L, J = 0.8, 0.5
    F0, F1 = (lambda x: L * x), (lambda x: L * x + J)
    p = lambda x: 1 / (1 + math.exp(-x))
    u = np.random.default_rng(5).uniform(0, 1, 200_000)
    for x, y in ((0.3, -0.4), (2.0, 1.5), (-1.0, 1.0)):
        fx = np.where(u < p(x), F1(x), F0(x))
        fy = np.where(u < p(y), F1(y), F0(y))
        assert np.mean(np.abs(fx - fy)) <= L * abs(x - y) + J * abs(p(x) - p(y)) + 3e-3


# ---------------------------------------------------------- stochastic regimes ----
def test_prediction_L2_drift_and_heavy_tail():
    """Lean: Apgi.prediction_L2_drift, Apgi.prediction_L2_stability (finite second moment σ²:
    E(x̂' − c)² ≤ (1 − g)(x̂ − c)² + gσ²) and Apgi.prediction_heavy_tail_unbounded (infinite
    second moment: the prediction's second moment is infinite after one step)."""
    rng = np.random.default_rng(6)
    g, c, x = 0.3, 0.5, 4.0
    xi = c + rng.standard_normal(1_000_000)               # σ² = 1
    lhs = np.mean((R.gain_step(x, xi, g) - c) ** 2)
    assert lhs <= (1 - g) * (x - c) ** 2 + g * 1.0 + 1e-2
    # Cauchy noise: the running sample second moment of the prediction keeps growing.
    cauchy = rng.standard_cauchy(2_000_000)
    m = np.cumsum((R.gain_step(x, c + cauchy, g) - c) ** 2) / np.arange(1, cauchy.size + 1)
    assert m[-1] > 10 * m[10_000]


def test_threshold_L2_bounded():
    """Lean: Apgi.threshold_L2_bounded, Apgi.thresholdStep_affine_bound: with
    |θ' − θ₀| ≤ q|θ − θ₀| + q|F| and E F² ≤ M₂, E(θₜ − θ₀)² ≤ qᵗ E(θ₀' − θ₀)² + q²M₂/(1 − q)².
    The step is the canonical allostatic update then exact decay (q = e^{−dt/τ_θ}), floor off."""
    rng = np.random.default_rng(7)
    q, theta0, M2, n = 0.9, 0.35, 0.04, 4000
    tau = -1.0 / math.log(q)
    th = np.full(n, theta0 + 1.0)
    for t in range(1, 41):
        F = rng.standard_normal(n) * math.sqrt(M2)
        th = np.array([R.threshold_step(x, theta0, 1.0, f, 0.0, 0.0, 0, 1.0, tau, floor=-1e9)
                       for x, f in zip(th, F)])
        e2 = float(np.mean((th - theta0) ** 2))
        assert e2 <= q ** t * 1.0 + q ** 2 * M2 / (1 - q) ** 2 + 5e-3


# ------------------------------------------------------------ coupled strata ----
@SETTINGS
@given(st.integers(0, 2**31))
def test_coupled_strata(seed):
    """Lean: Apgi.strataBoundary_wellDefined (L0 has no threshold), Apgi.strataInput_mem,
    Apgi.coupledStrataStep_preserves_bounds, Apgi.strata_async_invariant,
    Apgi.strata_cascade_certificate_exists, Apgi.strata_epoch_contraction,
    Apgi.coupled_L0_L4_stability: a symmetric box [−M, M] with |cᵢ|Mᵢ₋₁ ≤ Mᵢ is invariant, and
    two cascades under the same input contract geometrically."""
    rng = np.random.default_rng(seed)
    lam = rng.uniform(0.05, 1, 5)
    c = rng.uniform(-1, 1, 5)
    M = np.empty(5)
    M[0] = 2.0
    for i in range(1, 5):
        M[i] = abs(c[i]) * M[i - 1] + rng.uniform(0, 1)
    K = 2 * max(1.0, float(np.max(np.abs(c))))
    w = K ** np.arange(5)
    q = float(np.max(1 - lam + lam * np.abs(c) / K * (np.arange(5) > 0)))
    G = rng.uniform(-1, 1, 5) * M
    for _t in range(60):                      # asynchronous: any subset of levels updates
        mask = rng.random(5) < 0.7
        G = np.where(mask, R.coupled_strata_step(lam, c, rng.uniform(-M[0], M[0]), G), G)
        assert np.all(np.abs(G) <= M + TOL)
    G, H = rng.uniform(-1, 1, 5) * M, rng.uniform(-1, 1, 5) * M
    d0 = np.max(np.abs(G - H) / w)
    for t in range(1, 60):
        x0 = rng.uniform(-M[0], M[0])
        G, H = R.coupled_strata_step(lam, c, x0, G), R.coupled_strata_step(lam, c, x0, H)
        assert np.max(np.abs(G - H) / w) <= q ** t * d0 + TOL
    assert q < 1


@SETTINGS
@given(st.floats(0.25, 0.85), st.floats(0, 1), st.floats(0, 0.99), st.floats(0, 0.3),
       st.integers(0, 2**31))
def test_hierarchical_threshold_bounded(theta0, kappa, q, M, seed):
    """Lean: Apgi.hierThetaStep_bound, Apgi.hierarchical_threshold_bounded (EQ-MS-6, proposed):
    |θₜ − θ₀| ≤ θ₀/2 + qM/(1 − q) for every precision-ratio and phase sequence."""
    rng = random.Random(seed)
    Rb = theta0 / 2 + q * M / (1 - q)
    th = theta0 + rng.uniform(-Rb, Rb)
    for _ in range(300):
        th = R.hier_theta_step(theta0, kappa, q, th, rng.uniform(0, 1), rng.uniform(-7, 7),
                               rng.uniform(-M, M))
        assert abs(th - theta0) <= Rb + 1e-9


# ------------------------------------------------------------ broadcast graph ----
def _rand_graph(rng, n, p):
    return [[(i != j and rng.random() < p) for j in range(n)] for i in range(n)]


def _reachable(adj, src):
    seen, stack = {src}, [src]
    while stack:
        i = stack.pop()
        for j, e in enumerate(adj[i]):
            if e and j not in seen:
                seen.add(j)
                stack.append(j)
    return seen


@SETTINGS
@given(st.integers(1, 12), st.floats(0, 0.5), st.integers(0, 2**31))
def test_graph_broadcast(n, p, seed):
    """Lean: Apgi.reachSet_mono, Apgi.mem_reachSet_iff_walk, Apgi.reachSet_saturates,
    Apgi.graph_no_ignition_no_delivery, Apgi.content_integrity, Apgi.unreachable_recipient,
    Apgi.delivery_time_bound, Apgi.reachable_recipient, Apgi.global_reachability,
    Apgi.graphBroadcast_star (EQ-BCAST-2, proposed)."""
    rng = random.Random(seed)
    adj = _rand_graph(rng, n, p)
    src = rng.randrange(n)
    des = [rng.random() < 0.7 for _ in range(n)]
    reach = _reachable(adj, src)
    sat = R.reach_set(adj, src, n - 1)
    assert sat == reach and R.reach_set(adj, src, 3 * n) == sat
    for t in range(n + 2):
        assert R.reach_set(adj, src, t) <= R.reach_set(adj, src, t + 1)
    for r in range(n):
        for t in range(n + 2):
            assert R.graph_broadcast(adj, src, des, False, "c", t, r) is None
            got = R.graph_broadcast(adj, src, des, True, "c", t, r)
            assert got in (None, "c")
            if r not in reach:
                assert got is None
        if r in reach and des[r]:
            assert R.graph_broadcast(adj, src, des, True, "c", n - 1, r) == "c"
    star = [[(i == src and j != src) for j in range(n)] for i in range(n)]
    for r in range(n):
        assert R.graph_broadcast(star, src, des, True, "c", 1, r) == R.broadcast(des, True, "c", r)


# --------------------------------------------------------- information value ----
def _rand_joint(rng, nh, nm, ny, zeros=0.3):
    p = rng.random((nh, nm, ny)) * (rng.random((nh, nm, ny)) > zeros)
    if p.sum() == 0:
        p[0, 0, 0] = 1.0
    return p / p.sum()


@SETTINGS
@given(st.integers(1, 4), st.integers(1, 5), st.integers(1, 4), st.integers(0, 2**31))
def test_information_value(nh, nm, ny, seed):
    """Lean: Apgi.Joint.info_value_eq_condMI, Apgi.Joint.condMI_nonneg,
    Apgi.Joint.condMI_le_log_card, Apgi.Joint.posterior_optimal, Apgi.Joint.benefit_le_condMI,
    Apgi.gibbs_inequality, Apgi.entropy_le_log_card (EQ-BCAST-3, proposed; nats)."""
    rng = np.random.default_rng(seed)
    p = _rand_joint(rng, nh, nm, ny)
    I = R.cond_mutual_info(p)
    Lw, Lwo = R.log_loss(p, R.posterior_with(p)), R.log_loss(p, R.posterior_without(p))
    assert Lwo - Lw == pytest.approx(I, abs=1e-9)
    assert -1e-12 <= I <= math.log(nm) + 1e-9
    q = rng.random((nh, nm, ny)) + 1e-3
    q /= q.sum(2, keepdims=True)
    assert R.log_loss(p, q) >= Lw - 1e-9
    assert Lwo - R.log_loss(p, q) <= I + 1e-9
    pm = p.sum((0, 2))
    Hm = -float(np.sum(pm[pm > 0] * np.log(pm[pm > 0])))
    assert Hm <= math.log(nm) + 1e-9


@SETTINGS
@given(st.integers(1, 4), st.integers(2, 6), st.integers(1, 4), st.integers(1, 4),
       st.integers(0, 2**31))
def test_conditional_data_processing(nh, nm, ny, nout, seed):
    """Lean: Apgi.Joint.push, Apgi.Joint.push_pHY, Apgi.Joint.push_pH, Apgi.Joint.sum_comp_push,
    Apgi.Joint.condMI_push_le, Apgi.Joint.condMI_push_const, Apgi.Joint.condMI_zero_of_condIndep,
    Apgi.broadcast_off_no_information: processing f(M) never adds information; a constant
    message (no ignition ⇒ `none`) and a conditionally independent one carry none."""
    rng = np.random.default_rng(seed)
    p = _rand_joint(rng, nh, nm, ny)
    table = [int(rng.integers(nout)) for _ in range(nm)]
    pf = R.push_message(p, lambda m: table[m], nout)
    assert pf.sum() == pytest.approx(1.0)
    assert np.allclose(pf.sum(1), p.sum(1))
    assert R.cond_mutual_info(pf) <= R.cond_mutual_info(p) + 1e-9
    assert R.cond_mutual_info(R.push_message(p, lambda m: 0, 1)) == pytest.approx(0, abs=1e-12)
    ph = rng.random(nh)
    ph /= ph.sum()
    pm_h = rng.random((nh, nm))
    pm_h /= pm_h.sum(1, keepdims=True)
    py_h = rng.random((nh, ny))
    py_h /= py_h.sum(1, keepdims=True)
    ind = ph[:, None, None] * pm_h[:, :, None] * py_h[:, None, :]
    assert R.cond_mutual_info(ind) == pytest.approx(0, abs=1e-12)


def test_information_is_not_energy():
    """EQ-BCAST-3 is in nats and is never converted to κ (ATP/bit) without a calibration: the
    proposed records say so, and the κ equations keep their own units."""
    assert "calibration" in EQ["EQ-BCAST-3"]["claims"]["scope"]
    assert EQ["EQ-BR-2"]["units"] != EQ["EQ-BCAST-3"]["units"]


# ------------------------------------------------------------ registry status ----
def test_cl26_not_closed():
    """CL-26 and its open obligations stay unresolved; the new results are separate proposed
    claims, each conditional on stated hypotheses."""
    assert CL["CL-26"]["status"] == "unresolved"
    for cid in ("CL-53", "CL-54", "CL-55"):
        assert CL[cid]["status"] == "unresolved"
    for cid in ("CL-56", "CL-57", "CL-58", "CL-59", "CL-60", "CL-61", "CL-62"):
        assert CL[cid]["status"] == "proved" and CL[cid]["record_status"] == "Proposed"
    for eid in ("EQ-FB-1", "EQ-MS-6", "EQ-BCAST-2", "EQ-BCAST-3"):
        assert EQ[eid]["record_status"] == "Proposed"
