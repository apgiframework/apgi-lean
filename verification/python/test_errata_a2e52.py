"""Round 99: Amendment 2 note A2-E52 (F63), proved in Lean.

The note maps the registered §1.5 threshold equation (OSF p. 5, locked record G0a-81) to SSOT v1.2 EQ-ALLO-C1:
(a) the registered cost increment c_θ·Cₜ is the per-event increment that v1.2 splits into δ_reset·B(t) and
η_θ·c₂·B(t−1); (b) Δ_info·V_info is η_θ·V; (c) the additive NE rate and the multiplicative read-out
θ_eff = θ·(1 + γ_NE·g_NE) agree only at stationarity, when τ_θ·γ_NE^θ·NE = θ*·γ_NE·g_NE. The Lean theorems
are in Apgi/Coverage.lean (section A2-E52); the functions below are their exact-fraction and float64 twins.
"""
from __future__ import annotations

import math
import re
from fractions import Fraction as F

import registry
from extract_sources import apply_errata, errata

ERR = {e["id"]: e for e in errata()}
LEAN = (registry.ROOT / "Apgi" / "Coverage.lean").read_text(encoding="utf-8")
EQ = {e["id"]: e for e in registry.load("equations.json")["equations"]}
CL = {c["id"]: c for c in registry.load("epistemic-claims.json")["claims"]}
REG = {g["table"]["id"]: g for g in registry.load("hypotheses.json")["registers"]}
LOCKED = "dθₜ/dt = −(θₜ − θ₀)/τ_θ + c_θ · Cₜ − Δ_info · V_info,t + γ_NE^θ · NE(t)"


def test_a2e52_is_a_note_bound_to_the_locked_equation():
    e = ERR["A2-E52"]
    assert (e["kind"], e["register"], e["after_row"], e["finding"]) == ("note", "OSF-G0a", "G0a-81", "F63")
    row = next(r for r in REG["OSF-G0a"]["rows"] if r["id"] == "G0a-81")
    assert row["text"] == LOCKED and row["evidence"] == [{"source": "SRC-OSF", "page": 5}]
    ids = [r["id"] for r in apply_errata("OSF-G0a", REG["OSF-G0a"]["rows"])]
    assert ids[ids.index("G0a-81") + 1] == "A2-E52"
    note = e["corrected"]
    assert note.startswith("Note (no equation changes).") and "Protocol analyses use the registered form" in note
    assert "τ_θ·γ_NE^θ·NE = θ*·γ_NE·g_NE" in note and "RD-C2-RESET" in note


def test_a2e52_names_proved_audited_theorems_linked_to_equations_and_claim():
    names = re.findall(r"Apgi\.(\w+)", ERR["A2-E52"]["reason"])
    assert len(names) == 12
    linked = set(EQ["EQ-ALLO-C1"]["lean"]) | set(EQ["EQ-NE-1"]["lean"])
    for n in names:
        assert re.search(rf"^theorem {n}\b", LEAN, re.M), n
        assert f"#print axioms Apgi.{n}" in LEAN, n
        assert f"Apgi.{n}" in linked, n
    assert CL["CL-47"]["status"] == "proved"
    assert sorted(CL["CL-47"]["evidence"]) == sorted(f"Apgi.{n}" for n in names)


def rate(th, th0, tau, ct, C, d, vi, g, ne):
    """Apgi.osfThetaRate: the registered §1.5 rate."""
    return -(th - th0) / tau + ct * C - d * vi + g * ne


def test_twin_cost_and_value_mapping():
    """osfThetaRate_eq_allo: c_θ = η_θ·c₂, C = B(t−1), Δ_info = η_θ, V_info = V, NE = 0 give EQ-ALLO-C1."""
    th, th0, tau = F(7, 10), F(7, 20), F(20)
    for eta, c2, bp, v1, v2, ze, zi in ((F(1, 10), F(3, 2), 1, F(1, 2), F(1, 4), F(-2), F(3)),
                                        (F(2), F(0), 0, F(1), F(0), F(1, 3), F(0))):
        v = v1 * abs(ze) + v2 * abs(zi)
        assert rate(th, th0, tau, eta * c2, bp, eta, v, F(5), 0) == -(th - th0) / tau + eta * (c2 * bp - v)


def test_twin_stationary_point_and_ne_agreement():
    """osfThetaRate_eq_zero_iff, osf_ne_stationary_shift, osf_ne_stationary_agree_iff."""
    th0, tau, d = F(7, 20), F(20), F(1, 100)
    for g, ne in ((F(1, 50), F(1, 2)), (F(-1, 50), F(1))):
        star = th0 + tau * (d + g * ne)
        assert rate(star, th0, tau, 1, d, 0, 0, g, ne) == 0
        assert rate(star + F(1, 1000), th0, tau, 1, d, 0, 0, g, ne) != 0
        assert star - (th0 + tau * d) == tau * g * ne
    base, gam, gn = th0 + tau * d, F(1, 5), F(1)
    k = base * gam * gn / tau
    assert th0 + tau * (d + k) == base * (1 + gam * gn)
    assert th0 + tau * (d + 2 * k) != base * (1 + gam * gn)


def test_twin_transient_gap():
    """osf_ne_transient_gap, osf_ne_transient_ne, alloPath_tendsto (float64)."""
    th0, tau, d, gam, gn = 0.35, 20.0, 0.01, 0.2, 1.0
    base = th0 + tau * d
    k = base * gam * gn / tau
    star = th0 + tau * (d + k)

    def path(t):
        return star + (base - star) * math.exp(-t / tau)

    for t in (0.0, 1.0, 20.0, 100.0):
        assert math.isclose(base + tau * k - path(t), tau * k * math.exp(-t / tau), rel_tol=1e-12, abs_tol=1e-15)
        assert path(t) != base * (1 + gam * gn)
    assert abs(path(2000.0) - base * (1 + gam * gn)) < 1e-12


def test_twin_reset_cost_two_step():
    """reset_cost_two_step, reset_cost_two_step_eq, osf_cost_matches_v12_iff (q stands for e^{−dt/τ})."""
    th, th0, a0, a1, q = F(1, 2), F(7, 20), F(1, 10), F(-1, 20), F(9, 10)

    def dec(x):
        return th0 + (x - th0) * q

    def v12(dl, w):
        return dec(dec(th + a0 + dl) + a1 + w)

    def osf(c):
        return dec(dec(th + a0) + a1 + c)

    for dl, w in ((F(1, 5), F(1, 10)), (F(0), F(3, 10))):
        assert v12(dl, w) == th0 + q ** 2 * (th - th0 + a0) + q * a1 + q * (q * dl + w)
        assert osf(q * dl + w) == v12(dl, w)
        assert osf(q * dl + w + F(1, 100)) != v12(dl, w)
    assert v12(F(1, 5), F(1, 10)) == v12(F(0), F(1, 10) + q * F(1, 5))
    assert dec(th + a0 + F(1, 5)) - dec(th + a0) == q * F(1, 5)
