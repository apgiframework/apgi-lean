"""Round 100: the last Lean-provable registry items.

(1) CL-46, the recovery bound of the full-pipeline study, was an assumed standard result. It is now proved in
Lean for finite outcome sets (Apgi/Identifiability.lean, section CL-46): the data-processing inequality for
Fisher information through a parameter-free Markov kernel, in scalar and quadratic-form (Loewner) versions,
and its corollary that a direction unidentified from B(t) is unidentified from any report.

(2) CL-48: EQ-PREC-ODE-1 as the SSOT states it is open loop (no SSOT equation makes ε_ℓ or z_{ℓ−1} depend on Π,
SSOT §12.5 and EQ-STD-1). With per-level τ_Π,ℓ and C_down,ℓ (Apgi/Coverage.lean, section CL-48): one-sided
Lipschitz bound with λ ≤ 1/τ_Π,ℓ + (C_down,ℓ − C_down,ℓ−1)/2 at every level, the trajectory bound
W(t) ≤ W(0)·e^{−2λt}, the equilibrium corollary, λ = 1/τ_Π for one τ_Π and one C_down with an exogenous top input
(so the precision half of the §12.5 rate holds at every loop gain), λ = 1/τ_Π − C_down/2 with the top level
uncoupled, and the clamped forward-Euler step as a per-level max-norm contraction under the SSOT step rule.
CL-26 (the conjecture with θ, and any closed loop) stays unresolved.

At the registered per-level values (τ_Π,ℓ = max(1 s, τ_ℓ/10), C_down,ℓ = 0.1/τ_Π,ℓ) the Lean sufficient condition
fails at L2; `test_registered_levels_symmetric_part` checks numerically (float64, a computation, not a proof) that
the linear precision system is still contractive in the unweighted norm there.

The functions below are exact-fraction and float64 twins of those theorems.
"""
from __future__ import annotations

import itertools
import math
import random
import re
from fractions import Fraction as F

import numpy as np

import apgi_ref as R
import registry

LEAN_ID = (registry.ROOT / "Apgi" / "Identifiability.lean").read_text(encoding="utf-8")
LEAN_COV = (registry.ROOT / "Apgi" / "Coverage.lean").read_text(encoding="utf-8")
EQ = {e["id"]: e for e in registry.load("equations.json")["equations"]}
CL = {c["id"]: c for c in registry.load("epistemic-claims.json")["claims"]}
REQ = {r["id"]: r for r in registry.load("requirements.json")["requirements"]}

FISHER = ["fisherFin_nonneg", "pushK_hasDerivAt", "fisher_dpi_fin", "fisher_dpi_quad", "fisher_dpi_unidentified"]
PREC = ["precField_eq_precOdeRate", "precUp_sub", "precUp_weighted_sq_sum", "precField_contract",
        "precField_contract_traj", "precPi_equilibrium_decay", "precLevel_uniform", "precLevel_bounded",
        "precPi_meets_conjectured_rate", "precPi_meets_conjectured_rate_topFree", "clampPi_lipschitz",
        "precStepClamp_contract", "precStep_condition_of_ssot"]


def _audited(src: str, name: str) -> bool:
    return bool(re.search(rf"^theorem {name}\b", src, re.M)) and f"#print axioms Apgi.{name}" in src


def test_theorems_exist_are_audited_and_linked():
    for n in FISHER:
        assert _audited(LEAN_ID, n), n
    for n in PREC:
        assert _audited(LEAN_COV, n), n
    obs = set(EQ["EQ-OBS-2"]["lean"])
    assert {f"Apgi.{n}" for n in FISHER} <= obs
    prec = set(EQ["EQ-PREC-ODE-1"]["lean"]) | set(EQ["EQ-LOOP-1"]["lean"])
    assert {f"Apgi.{n}" for n in PREC} <= prec


def test_claims_record_what_is_proved_and_what_is_not():
    c46, c48, c26 = CL["CL-46"], CL["CL-48"], CL["CL-26"]
    assert c46["status"] == "proved" and {f"Apgi.{n}" for n in FISHER} <= set(c46["evidence"])
    assert "finite" in c46["text"]
    assert c48["status"] == "proved" and {f"Apgi.{n}" for n in PREC} <= set(c48["evidence"])
    assert c26["status"] == "unresolved"
    assert "CL-48" in c26["note"] and "θ" in c26["note"]
    assert REQ["REQ-LYAPUNOV"]["status"] == "open" and "CL-48" in REQ["REQ-LYAPUNOV"]["claims"]


# ------------------------------------------------------------------ CL-46: Fisher information through a kernel

def fisher(p, dp):
    """Apgi.fisherFin: Σₓ p′(x)²/p(x)."""
    return sum(d * d / q for q, d in zip(p, dp))


def push(K, p):
    """Apgi.pushK: q(y) = Σₓ K(y | x)·p(x)."""
    return [sum(K[y][x] * p[x] for x in range(len(p))) for y in range(len(K))]


def _rand_kernel(rng, ny, nx, zeros=True):
    K = [[F(rng.randint(0 if zeros else 1, 5)) for _ in range(nx)] for _ in range(ny)]
    for x in range(nx):
        if sum(K[y][x] for y in range(ny)) == 0:
            K[0][x] = F(1)
        s = sum(K[y][x] for y in range(ny))
        for y in range(ny):
            K[y][x] /= s
    return K


def test_twin_fisher_dpi_exact():
    """fisher_dpi_fin, fisher_dpi_quad, fisher_dpi_unidentified in exact arithmetic (kernels with zero entries)."""
    rng = random.Random(100)
    for _ in range(200):
        nx, ny, k = rng.randint(1, 6), rng.randint(1, 5), rng.randint(1, 3)
        w = [F(rng.randint(1, 9)) for _ in range(nx)]
        p = [a / sum(w) for a in w]
        K = _rand_kernel(rng, ny, nx)
        assert all(sum(K[y][x] for y in range(ny)) == 1 for x in range(nx))
        q = push(K, p)
        dps = [[F(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(nx)] for _ in range(k)]
        v = [F(rng.randint(-3, 3)) for _ in range(k)]
        dpv = [sum(v[i] * dps[i][x] for i in range(k)) for x in range(nx)]
        dqv = [sum(v[i] * push(K, dps[i])[y] for i in range(k)) for y in range(ny)]
        assert dqv == push(K, dpv)
        lhs = sum((d * d / s) if s else F(0) for s, d in zip(q, dqv))  # Lean: x / 0 = 0
        assert lhs <= fisher(p, dpv)
        if fisher(p, dpv) == 0:
            assert lhs == 0


def test_twin_fisher_dpi_on_the_observation_model():
    """CL-46 at the study's own observation model: B ∈ {0,1}^T under the hazard sampler (EQ-HAZARD-1), with the
    per-step propensity depending on a parameter θ; the report (EQ-OBS-1/2) is a parameter-free kernel of B.
    The report carries at most the information of B (float64, exact enumeration of the 2^T sequences)."""
    T, dt, r_max, g, lapse = 6, 0.01, 10.0, 0.05, 0.02
    base = [3.0, 8.0, 20.0, 40.0, 15.0, 5.0]

    def probs(theta):
        h = [R.hazard_prob(r_max, b * math.exp(theta), dt) for b in base]
        out = []
        for seq in itertools.product((0, 1), repeat=T):
            out.append(math.prod(hi if s else 1.0 - hi for hi, s in zip(h, seq)))
        return out

    seqs = list(itertools.product((0, 1), repeat=T))
    rep = [R.p_report(R.p_hit(r_max, [b * s for b, s in zip(base, seq)], dt), g, lapse) for seq in seqs]
    K = [[1.0 - r for r in rep], rep]
    for theta in (-1.0, 0.0, 0.7):
        e = 1e-6
        p, pp, pm = probs(theta), probs(theta + e), probs(theta - e)
        dp = [(a - b) / (2 * e) for a, b in zip(pp, pm)]
        assert abs(sum(p) - 1.0) < 1e-12 and abs(sum(dp)) < 1e-6
        i_b = fisher(p, dp)
        i_r = fisher(push(K, p), push(K, dp))
        assert 0.0 <= i_r <= i_b * (1 + 1e-9)


# ------------------------------------------------------------------ CL-48: the precision subsystem

def field(P, u, top, tau, c):
    """Apgi.precField with per-level τ_Π,ℓ and C_down,ℓ: −Π_ℓ/τ_ℓ + u_ℓ + c_ℓ·(Π_{ℓ+1} − Π_ℓ), Π_{L+1} = top."""
    up = list(P[1:]) + [top]
    return [-p / t + a + k * (q - p) for p, a, q, t, k in zip(P, u, up, tau, c)]


def rate_bound(tau, c):
    """The level condition of precField_contract: min_ℓ 1/τ_ℓ + (c_ℓ − c_{ℓ−1})/2, c_{−1} = 0."""
    prev = [0] + list(c[:-1])
    return min(1 / t + (k - q) / 2 for t, k, q in zip(tau, c, prev))


def test_twin_field_is_prec_ode_rate():
    """precField_eq_precOdeRate against apgi_ref.prec_ode_rate (per-level τ_Π and C_down)."""
    rng = np.random.default_rng(100)
    P, eps, zd = rng.uniform(0.1, 5, 4), rng.normal(size=4), rng.normal(size=4)
    tau, c = [1.0, 5.0, 50.0, 500.0], [0.1, 0.02, 0.002, 0.0002]
    al, cu, gam, top = 0.3, 0.01, 2.0, 1.7
    u = [al * abs(e) + cu * math.tanh(gam * z) for e, z in zip(eps, zd)]
    up = list(P[1:]) + [top]
    for l, f in enumerate(field(P, u, top, tau, c)):
        assert math.isclose(f, R.prec_ode_rate(P[l], eps[l], up[l], zd[l], tau[l], al, c[l], cu, gam), rel_tol=1e-14)


def test_twin_one_sided_lipschitz_exact():
    """precField_contract (per-level), precLevel_uniform, precLevel_bounded, precPi_meets_conjectured_rate(_topFree)."""
    rng = random.Random(1000)
    for _ in range(400):
        n = rng.randint(1, 5)
        tau = [F(rng.randint(1, 50), rng.randint(1, 5)) for _ in range(n)]
        c = [F(rng.randint(0, 200), rng.randint(1, 10)) for _ in range(n)]
        if rng.random() < 0.3:
            c[-1] = F(0)  # top level uncoupled
        P = [F(rng.randint(-50, 50), 7) for _ in range(n)]
        Q = [F(rng.randint(-50, 50), 7) for _ in range(n)]
        u, top = [F(rng.randint(-9, 9)) for _ in range(n)], F(rng.randint(-9, 9))
        fp, fq = field(P, u, top, tau, c), field(Q, u, top, tau, c)
        lhs = sum((a - b) * (x - y) for a, b, x, y in zip(P, Q, fp, fq))
        W = sum((a - b) ** 2 for a, b in zip(P, Q))
        lam = rate_bound(tau, c)
        assert lhs <= -lam * W
        assert lam >= min(1 / t for t in tau) - max(c) / 2  # precLevel_bounded
        # uniform τ_Π and C_down
        t0, c0 = tau[0], c[0]
        ft = lambda X, cc: field(X, u, top, [t0] * n, cc)
        cu_ = [c0] * n
        assert rate_bound([t0] * n, cu_) >= 1 / t0  # precLevel_uniform
        lu = sum((a - b) * (x - y) for a, b, x, y in zip(P, Q, ft(P, cu_), ft(Q, cu_)))
        tau_th, G = F(rng.randint(1, 30)), F(rng.randint(0, 40), 10)
        m = min(1 / t0, 1 / tau_th)
        assert 2 * lu <= -(m * (1 - G)) * W
        cf = [c0] * (n - 1) + [F(0)]
        if c0 * t0 <= F(1, 2):
            lf = sum((a - b) * (x - y) for a, b, x, y in zip(P, Q, ft(P, cf), ft(Q, cf)))
            assert 2 * lf <= -(m * (1 - G)) * W


def test_twin_trajectory_bound():
    """precField_contract_traj / precPi_equilibrium_decay, uniform case with an exogenous top input: the error
    system d′ = A·d has A = −(1/τ_Π + C_down)·I + C_down·N (N the shift to the level above, nilpotent), so e^{At}
    is a finite sum and W(t) ≤ W(0)·e^{−2t/τ_Π} can be checked directly."""
    rng = np.random.default_rng(7)
    for tau, cd in ((1.0, 0.0), (5.0, 0.02), (2.0, 3.0), (1.0, 40.0)):
        n = 5
        N = np.diag(np.ones(n - 1), 1)
        d0 = rng.normal(size=n)
        for t in (0.0, 0.1, 1.0, 4.0, 15.0):
            E = sum(np.linalg.matrix_power(cd * t * N, k) / math.factorial(k) for k in range(n))
            d = math.exp(-(1 / tau + cd) * t) * (E @ d0)
            assert d @ d <= (d0 @ d0) * math.exp(-2 * t / tau) * (1 + 1e-12) + 1e-300


def _registered_levels(levels):
    tau = [0.05 * 133.0 ** i for i in levels]  # Apgi.levelTau (SSOT §12.2, k = 133)
    tp = [max(1.0, t / 10) for t in tau]  # Apgi.tauPiLevel
    return tp, [0.1 / t for t in tp]  # B-12: C_down = 0.1/τ_Π


def test_registered_levels_symmetric_part():
    """Computation, not a proof. At the registered per-level values the Lean level condition fails (L2), but the
    symmetric part of the linear precision system is negative definite, with largest eigenvalue below
    −0.5·min_ℓ 1/τ_Π,ℓ for either top-level reading, so V̇_Π ≤ −λV_Π with λ above min(1/τ_Π, 1/τ_θ)·(1 − 0.02)."""
    for levels in (range(1, 5), range(0, 5)):
        tp, c = _registered_levels(levels)
        assert rate_bound(tp, c) < 0
        for free_top in (False, True):
            cc = list(c)
            if free_top:
                cc[-1] = 0.0
            A = np.diag([-(1 / t + k) for t, k in zip(tp, cc)]) + np.diag(cc[:-1], 1)
            top_eig = np.linalg.eigvalsh((A + A.T) / 2).max()
            m = min(1 / t for t in tp)
            assert top_eig < -0.5 * m
            assert 2 * -top_eig >= m * (1 - 0.02)


def clamp(lo, hi, x):
    return max(lo, min(hi, x))


def test_twin_clamped_step_contracts_in_max_norm():
    """clampPi_lipschitz, precStepClamp_contract (per level), precStep_condition_of_ssot (exact), including the
    registered per-level setting."""
    rng = random.Random(42)
    for _ in range(400):
        n = rng.randint(1, 5)
        tau = [F(rng.randint(10, 1000), 10) for _ in range(n)]
        dt = min(tau) / rng.randint(10, 40)
        c = [F(rng.randint(0, 5), 10) / t for t in tau]
        if rng.random() < 0.3:
            c[-1] = F(0)
        assert all(dt * (1 / t + k) <= F(3, 20) for t, k in zip(tau, c))
        lo, hi = F(rng.randint(-5, 0)), F(rng.randint(1, 8))
        P = [F(rng.randint(-90, 90), 9) for _ in range(n)]
        Q = [F(rng.randint(-90, 90), 9) for _ in range(n)]
        u, top = [F(rng.randint(-5, 5)) for _ in range(n)], F(rng.randint(-5, 5))
        M = max(abs(a - b) for a, b in zip(P, Q))
        sp = [clamp(lo, hi, p + dt * f) for p, f in zip(P, field(P, u, top, tau, c))]
        sq = [clamp(lo, hi, q + dt * f) for q, f in zip(Q, field(Q, u, top, tau, c))]
        for l in range(n):
            assert abs(sp[l] - sq[l]) <= (1 - dt / tau[l]) * M
    tp, c = _registered_levels(range(1, 5))
    dt0 = 0.01
    assert all(dt0 <= t / 10 and k * t <= 0.5 + 1e-15 and dt0 * (1 / t + k) <= 0.15 for t, k in zip(tp, c))
