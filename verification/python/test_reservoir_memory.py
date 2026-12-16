"""Float64 twins of Apgi/ReservoirMemory.lean, and the certificate study for the registered reservoir.

Lean proves the implications (a certificate ⇒ contraction, echo state, fading memory; Σₖ Cₖ ≤ N).
These tests hold apgi_ref to the same statements on random admissible matrices, and check the
committed report verification/reports/reservoir-certificates.json (made by reservoir_certificates.py),
which records whether the registered dense reservoir meets any certificate. It meets none of 1–3.
"""
import json

import numpy as np
import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

import apgi_ref as R
import registry
import reservoir_certificates as C

SETTINGS = settings(max_examples=40, deadline=None, suppress_health_check=[HealthCheck.too_slow])
TOL = 1e-9
EQ = {e["id"]: e for e in registry.load("equations.json")["equations"]}
CFG = {c["id"]: c for c in registry.load("configurations.json")["proposed_variants"]}


def _inf(v):
    return float(np.max(np.abs(v)))


def _row_scaled(rng, n, q):
    W = rng.standard_normal((n, n))
    return W * (q / np.max(np.sum(np.abs(W), axis=1)))


@pytest.fixture(scope="module")
def report():
    return json.loads(C.REPORT.read_text(encoding="utf-8"))


# --------------------------------------------------------------------- the study ----
def test_report_is_current(report):
    """The committed report was made from this design and code; rerun reservoir_certificates.py."""
    assert report["design_sha256"] == C.design_hash()
    assert report["source_sha256"] == C.source_hash()
    assert report["design"] == C.DESIGN


def test_report_reproduces_row_sum_and_norm(report):
    """Certificates 1 and 3 at ρ_res = 0.7, recomputed from the seed, match the committed values."""
    W = C.dense_reservoir(C.DESIGN["n_res"], 0.7, C.DESIGN["seed"])
    c = report["canonical_dense"]["0.7"]
    assert R.reservoir_row_sum_norm(W) == pytest.approx(c["row_sum"], abs=1e-8)
    assert R.reservoir_spectral_norm(W) == pytest.approx(c["spectral_norm"], abs=1e-8)
    assert float(np.max(np.abs(np.linalg.eigvals(W)))) == pytest.approx(0.7, abs=1e-9)


def test_canonical_reservoir_meets_no_simple_certificate(report):
    """At every registered ρ_res the dense reservoir fails certificates 1, 2 and 3; no echo-state
    claim for it may rest on these theorems, and ρ(W) < 1 is not used as a substitute."""
    lo = float(C.PAR["rho_res"]["range"]["lo"])
    hi = float(C.PAR["rho_res"]["range"]["hi"])
    assert min(C.DESIGN["rho_res"]) == lo and max(C.DESIGN["rho_res"]) == hi
    for rho, c in report["canonical_dense"].items():
        assert c["spectral_radius"] == pytest.approx(float(rho), abs=1e-9)
        assert not c["certificate_1_row_sum"] and c["row_sum"] > 1
        assert not c["certificate_2_weighted_row_sum"] and c["perron_abs"] > 1
        assert not c["certificate_3_spectral_norm"] and c["spectral_norm"] > 1
        assert c["diag_l2_best_found"] > 1
        assert 1 in c["multistep_refuted_for_k"]


def test_cfg_res_cert_meets_row_sum_certificate(report):
    """CFG-RES-CERT (simple cycle, r = ρ_res): row sum = ‖W‖₂ = ρ(W) = r < 1 inside the range."""
    for rho, c in report["cfg_res_cert_simple_cycle"].items():
        assert c["certificate_1_row_sum"]
        assert c["row_sum"] == pytest.approx(float(rho)) and c["spectral_norm"] == pytest.approx(
            float(rho))
    W = R.simple_cycle_reservoir(12, 0.8)
    assert float(np.max(np.abs(np.linalg.eigvals(W)))) == pytest.approx(0.8)


def test_cfg_res_cert_is_optional_and_proposed():
    """CFG-RES-CERT is a proposed optional configuration; it does not alter the canonical one.
    Approving the record (an author decision) does not change its status: it stays Proposed and
    outside the canonical configuration list."""
    c = CFG["CFG-RES-CERT"]
    assert c["record_status"].startswith("Proposed") and c["status"].startswith("Proposed")
    assert "canonical" in c["note"].lower()
    canonical = {x["id"] for x in registry.load("configurations.json")["configurations"]}
    assert "CFG-RES-CERT" not in canonical


def test_capacity_in_report_is_bounded(report):
    """Apgi.memory_capacity_bound / memory_capacity_le_card: Σₖ Cₖ ≤ N in the committed runs."""
    for c in report["memory_capacity"].values():
        assert 0 <= c["total"] <= c["n"] + 1e-9
        assert 0 <= c["total_orthonormal_targets"] <= c["n"] + 1e-9


# ------------------------------------------------------------- Lipschitz bounds ----
@SETTINGS
@given(st.integers(1, 10), st.integers(1, 4), st.integers(0, 2**31))
def test_input_noise_readout_lipschitz(n, m, seed):
    """Lean: Apgi.resStep_input_lipschitz, Apgi.resStep_noise_lipschitz,
    Apgi.resStep_joint_lipschitz, Apgi.reservoir_readout_lipschitz."""
    rng = np.random.default_rng(seed)
    W, Win = _row_scaled(rng, n, 0.8), rng.standard_normal((n, m))
    p = float(np.max(np.sum(np.abs(Win), axis=1)))
    x, y = rng.uniform(-1, 1, n), rng.uniform(-1, 1, n)
    z, z2 = rng.standard_normal(m) * 3, rng.standard_normal(m) * 3
    xi = rng.standard_normal(n)
    a = R.reservoir_step(x, W, Win, z)
    assert _inf(a - R.reservoir_step(x, W, Win, z2)) <= p * _inf(z - z2) + TOL
    assert _inf(R.reservoir_step(x, W, Win, z, xi) - a) <= _inf(xi) + TOL
    assert _inf(a - R.reservoir_step(y, W, Win, z2)) <= 0.8 * _inf(x - y) + p * _inf(z - z2) + TOL
    w = rng.standard_normal(n)
    assert abs(R.reservoir_readout(w, x) - R.reservoir_readout(w, y)) <= \
        float(np.sum(np.abs(w))) * _inf(x - y) + TOL


@SETTINGS
@given(st.integers(1, 8), st.floats(0.1, 0.95), st.integers(0, 2**31))
def test_fading_memory_and_input_perturbation(n, q, seed):
    """Lean: Apgi.reservoir_input_perturbation_bound (≤ max(‖x₀ − y₀‖, pΔ/(1 − q))) and
    Apgi.reservoir_fading_memory (inputs equal from s on ⇒ ‖x_{s+k} − y_{s+k}‖ ≤ 2qᵏ)."""
    rng = np.random.default_rng(seed)
    W, Win = _row_scaled(rng, n, q), rng.standard_normal((n, 2))
    p = float(np.max(np.sum(np.abs(Win), axis=1)))
    x, y = rng.uniform(-1, 1, n), rng.uniform(-1, 1, n)
    d0, delta = _inf(x - y), 0.3
    bound = max(d0, p * delta / (1 - q))
    for _t in range(80):
        z = rng.standard_normal(2) * 2
        x = R.reservoir_step(x, W, Win, z)
        y = R.reservoir_step(y, W, Win, z + rng.uniform(-delta, delta, 2))
        assert _inf(x - y) <= bound + TOL
    s = 5
    x, y = rng.uniform(-1, 1, n), rng.uniform(-1, 1, n)
    for t in range(s + 40):
        z = rng.standard_normal(2)
        zp = z if t >= s else rng.standard_normal(2) * 4
        x, y = R.reservoir_step(x, W, Win, z), R.reservoir_step(y, W, Win, zp)
        if t + 1 >= s:
            assert _inf(x - y) <= 2 * q ** (t + 1 - s) + TOL


# --------------------------------------------------------- weighted certificates ----
@SETTINGS
@given(st.integers(2, 10), st.floats(0.1, 0.95), st.integers(0, 2**31))
def test_weighted_row_sum_certificate(n, q, seed):
    """Lean: Apgi.resStep_weighted_contraction. Scaling |W| to Perron value q gives a GainCert with
    the Perron weights, and the step contracts ‖v‖_d = maxᵢ|vᵢ|/dᵢ by q."""
    rng = np.random.default_rng(seed)
    W = rng.standard_normal((n, n)) * rng.uniform(0.1, 3, (n, n))
    perron, _ = R.reservoir_perron_bound(W)
    W = W * (q / perron)
    perron, d = R.reservoir_perron_bound(W)
    assert R.reservoir_weighted_row_sum(W, d) == pytest.approx(perron, rel=1e-7)
    Win = rng.standard_normal((n, 2))
    for _ in range(20):
        x, y, z = rng.uniform(-2, 2, n), rng.uniform(-2, 2, n), rng.standard_normal(2)
        dx = R.reservoir_step(x, W, Win, z) - R.reservoir_step(y, W, Win, z)
        assert np.max(np.abs(dx) / d) <= perron * np.max(np.abs(x - y) / d) * (1 + 1e-9) + TOL


@SETTINGS
@given(st.integers(2, 10), st.integers(0, 2**31))
def test_collatz_wielandt_lower_bound(n, seed):
    """No positive weight vector beats ρ(|W|): certificate 2 exists iff ρ(|W|) < 1 (why the study
    can decide it from one eigenvalue)."""
    rng = np.random.default_rng(seed)
    W = rng.standard_normal((n, n))
    perron, _ = R.reservoir_perron_bound(W)
    for _ in range(30):
        d = rng.uniform(0.01, 10, n)
        assert R.reservoir_weighted_row_sum(W, d) >= perron * (1 - 1e-9)


@SETTINGS
@given(st.integers(2, 10), st.floats(0.1, 0.95), st.integers(0, 2**31))
def test_weighted_l2_certificate(n, s, seed):
    """Lean: Apgi.resStep_weighted_l2_contraction: ‖DWD⁻¹‖₂ ≤ s ⇒ Σ dᵢ²(Δx⁺ᵢ)² ≤ s²Σ dᵢ²(Δxᵢ)²."""
    rng = np.random.default_rng(seed)
    d = rng.uniform(0.2, 5, n)
    M = rng.standard_normal((n, n))
    M = M * (s / np.linalg.norm(M, 2))           # ‖M‖₂ = s, M = DWD⁻¹
    W = (M * d[None, :]) / d[:, None]
    assert np.linalg.norm((d[:, None] * W) / d[None, :], 2) == pytest.approx(s)
    Win = rng.standard_normal((n, 3))
    for _ in range(20):
        x, y, z = rng.uniform(-2, 2, n), rng.uniform(-2, 2, n), rng.standard_normal(3)
        dx = R.reservoir_step(x, W, Win, z) - R.reservoir_step(y, W, Win, z)
        assert np.sum(d ** 2 * dx ** 2) <= s ** 2 * np.sum(d ** 2 * (x - y) ** 2) * (1 + 1e-9)


# ------------------------------------------------------------ multi-step chain ----
@SETTINGS
@given(st.integers(1, 8), st.integers(1, 6), st.integers(0, 2**31))
def test_step_difference_is_diagonal_chain(n, k, seed):
    """Lean: Apgi.tanh_sub_eq_mul, Apgi.resStep_diff_diag, Apgi.resTraj_diff_chain: k steps under a
    shared input differ by Δ_k W ⋯ Δ₁ W (x − y) with every Δ entry in [0, 1]."""
    rng = np.random.default_rng(seed)
    W, Win = rng.standard_normal((n, n)) * 1.5, rng.standard_normal((n, 2))
    x0, y0 = rng.uniform(-1, 1, n), rng.uniform(-1, 1, n)
    x, y, deltas = x0, y0, []
    for _ in range(k):
        z = rng.standard_normal(2)
        a, b = W @ x + Win @ z, W @ y + Win @ z
        dl = np.where(np.abs(a - b) > 1e-12, (np.tanh(a) - np.tanh(b)) / np.where(
            np.abs(a - b) > 1e-12, a - b, 1.0), 1.0)
        assert np.all(dl >= -TOL) and np.all(dl <= 1 + TOL)
        deltas.insert(0, dl)                       # the list head is applied last
        x, y = R.reservoir_step(x, W, Win, z), R.reservoir_step(y, W, Win, z)
    P = R.reservoir_chain_matrix(W, deltas)
    assert np.allclose(x - y, P @ (x0 - y0), atol=1e-9)


@SETTINGS
@given(st.integers(2, 10), st.floats(0.1, 0.95), st.integers(1, 6), st.integers(0, 2**31))
def test_row_sum_is_multistep_certificate(n, q, k, seed):
    """Lean: Apgi.rowSum_multiStepCert: under the row-sum certificate every chain has
    ‖Δ_k W ⋯ Δ₁ W‖_∞ ≤ qᵏ, so the adversarial search can never exceed qᵏ."""
    rng = np.random.default_rng(seed)
    W = _row_scaled(rng, n, q)
    assert R.reservoir_chain_adversary(W, k, rows=n) <= q ** k + TOL
    for _ in range(10):
        P = R.reservoir_chain_matrix(W, [rng.uniform(0, 1, n) for _ in range(k)])
        assert np.max(np.sum(np.abs(P), axis=1)) <= q ** k + TOL


def test_adversary_is_a_lower_bound():
    """The adversary returns the ∞-norm row of an explicit 0/1 chain, so it never exceeds the
    entrywise bound ‖|W|ᵏ‖_∞ and, at k = 1, equals the row-sum norm over its rows."""
    rng = np.random.default_rng(3)
    W = rng.standard_normal((30, 30)) / 4
    A = np.abs(W)
    for k in (1, 2, 4):
        assert R.reservoir_chain_adversary(W, k, rows=30) <= np.max(
            np.sum(np.linalg.matrix_power(A, k), axis=1)) + TOL
    assert R.reservoir_chain_adversary(W, 1, rows=30) == pytest.approx(R.reservoir_row_sum_norm(W))


# ------------------------------------------------------------- memory capacity ----
@pytest.mark.parametrize("kind", ["dense", "cycle"])
def test_memory_capacity_bound(kind):
    """Lean: Apgi.memory_capacity_bound, Apgi.memory_capacity_le_card: 0 ≤ Cₖ ≤ 1 and Σₖ Cₖ ≤ N,
    exactly with orthonormalised targets (Bessel) and also with the raw delayed inputs."""
    rng = np.random.default_rng(11)
    n, T = 20, 1500
    W = C.dense_reservoir(n, 0.9, 5) if kind == "dense" else R.simple_cycle_reservoir(n, 0.9)
    Win = rng.uniform(-0.1, 0.1, n)
    u = rng.uniform(-0.5, 0.5, T)
    X = R.reservoir_states(W, Win, u)
    for ortho in (False, True):
        Ck = R.memory_capacity(X, u, 60, 100, orthonormal=ortho)
        assert np.all(Ck >= -TOL) and np.all(Ck <= 1 + TOL)
        assert Ck.sum() <= n + 1e-9
    assert R.memory_capacity(X, u, 60, 100, orthonormal=True).sum() <= np.linalg.matrix_rank(
        X[100:]) + 1e-9


def test_memory_capacity_of_delay_line_is_reconstructed():
    """A near-linear delay line (cycle reservoir, r = 0.5 so the wrap-around rᴺ is negligible,
    small input weights) recalls recent inputs almost
    perfectly: C₁ close to 1, a sanity check that Cₖ measures delay reconstruction."""
    rng = np.random.default_rng(2)
    n = 20
    u = rng.uniform(-0.5, 0.5, 3000)
    X = R.reservoir_states(R.simple_cycle_reservoir(n, 0.5), 0.01 * rng.choice([-1.0, 1.0], n), u)
    Ck = R.memory_capacity(X, u, 5, 100)
    assert Ck[0] > 0.99


def test_res_equation_records_mention_certificate():
    """EQ-RES-1 keeps saying the proof is conditional on a certificate (row-sum)."""
    assert "row-sum" in " ".join(EQ["EQ-RES-1"].get("claims", {}).values())
