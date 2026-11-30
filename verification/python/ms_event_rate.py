"""Stimulus-free event rate at the declared operating point OP-V12, single-level and multi-scale (SSOT §9.5).

SSOT §9.5 (EQ-RESET-2, F53): in multi-scale mode an ignition scales the Level-1 integrator G₁ (and the
reservoir state when active) by ρ_retain; G_ℓ for ℓ ≥ 2 is untouched, so the Level ℓ ≥ 2 share of S survives
a reset. The SSOT therefore asks that the stimulus-free event rate in multi-scale mode at the declared operating
point be reported. This module runs that study and writes verification/reports/ms-event-rate.json.

Every step is built from apgi_ref primitives (the Lean-twinned functions), so the study inherits their tests:
  single level   S_inst = |zᵉ|_ex + |zⁱ|_ex (EQ-DRIVE-1, Π_rel = 1), S ← (1 − λ)S + λS_inst (EQ-LEAK-1),
                 S ← ρ_retain·S on an event (EQ-RESET-1)
  multi-scale    a_ℓ = |z_ℓ|_ex (EQ-MS-5, Ψ off), G_ℓ ← e^{−dt/τ_ℓ}G_ℓ + (1 − e^{−dt/τ_ℓ})a_ℓ (EQ-MS-5),
                 S = Σ w_ℓ Π_ℓ Γ_ℓ G_ℓ (EQ-MS-3), G₁ ← ρ_retain·G₁ on an event (EQ-RESET-2)
  both           B_t = σ(γ_sig(S − θ_eff)) (EQ-IGN-2), P(event) = 1 − exp(−r_max B_t dt) (EQ-HAZARD-1),
                 decision on the S held before the step's update (SSOT §10 order, as apgi_ref.core_step)

Declared study assumptions (none is an SSOT value; each is listed in the report):
  - stimulus-free standardized errors: zᵉ, zⁱ (single level) and one z_ℓ per level (multi-scale) are independent
    N(0, 1) draws; standardization is taken as exact (TC-07 input; the core's sliding windows are not simulated);
  - Π_rel = Π_ℓ = 1 and Γ_ℓ = 1 (precision at its reference value, oscillatory gate off), reservoir off (w_res = 0),
    w_ℓ uniform (SSOT §6.3: "uniform at init"), four levels with τ_ℓ = τ₀·k^ℓ, τ₀ = 0.05 s, k = 133 (EQ-GEO-1);
  - θ_eff = θ₀ = 0.62 AU throughout: CFG-CORE placeholders η_θ = δ_reset = 0, no refractory term, no NE/5-HT/urgency;
  - dt = 0.01 s, τ_S = 0.3 s, ρ_retain = 0.3 (CORE_DEFAULTS); OP-V12 γ_sig = 7.5, θ₀ = 0.62 AU, r_max = 10 s⁻¹;
  - G_ℓ start at their stationary mean 0; the first BURN_IN_S seconds of every run are not counted. With
    τ₃ ≈ 32.7 h and τ₄ ≈ 181 d, G₃ and G₄ barely move in a run of this length: their contribution is reported,
    and it is close to zero by construction, not by measurement.

Usage: python ms_event_rate.py [--check]
"""
from __future__ import annotations

import hashlib
import inspect
import json
import math
import sys
from pathlib import Path

import numpy as np

import apgi_ref as R

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "verification" / "reports" / "ms-event-rate.json"

DESIGN = dict(
    seed=20261130, runs=8, duration_s=1000.0, burn_in_s=60.0, cluster_window_s=0.5,
    dt=R.CORE_DEFAULTS["dt"], tau_S=R.CORE_DEFAULTS["tau_S"], rho_retain=R.CORE_DEFAULTS["rho_retain"],
    gamma_sig=R.OP_V12["gamma_sig"], theta0=R.OP_V12["theta0"], r_max=R.OP_V12["r_max"],
    levels=4, tau0=0.05, k=133.0,
)
MODES = ("single_level", "multi_scale_L1_reset", "multi_scale_all_reset", "multi_scale_no_reset")
MODE_NOTE = {
    "single_level": "minimal core: two channels, one leaky S, S ← ρ·S on an event (EQ-RESET-1)",
    "multi_scale_L1_reset": "SSOT v1.2 rule (EQ-RESET-2): only G₁ is scaled on an event",
    "multi_scale_all_reset": "rejected F53 alternative, for contrast: every G_ℓ scaled on an event",
    "multi_scale_no_reset": "contrast: no reset at all, to isolate what the Level-1 reset does",
}
TWINS = (R.ignition_prob, R.hazard_prob, R.leak_gain, R.leak_step, R.excess, R.drive, R.reset,
         R.ms_level_input, R.ms_level_step, R.ms_reset_level1, R.ms_reset_all, R.ms_integrated,
         R.geo_timescale, R.operating_point)


def source_hash() -> str:
    """sha256 of this module plus the source of every apgi_ref primitive it uses."""
    h = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n"))
    for f in TWINS:
        h.update(inspect.getsource(f).encode("utf-8"))
    return h.hexdigest()


def design_hash() -> str:
    return hashlib.sha256(json.dumps(DESIGN, sort_keys=True).encode("utf-8")).hexdigest()


def level_taus(d: dict = DESIGN) -> list[float]:
    return [R.geo_timescale(l, d["tau0"], d["k"]) for l in range(1, d["levels"] + 1)]


def run(mode: str, seed_seq: np.random.SeedSequence, d: dict = DESIGN, steps: int | None = None) -> dict:
    """One stimulus-free run. Returns event counts after burn-in and summary statistics of S."""
    dt = d["dt"]
    n = steps if steps is not None else int(round(d["duration_s"] / dt))
    burn = min(n, int(round(d["burn_in_s"] / dt)))
    g = np.random.Generator(np.random.PCG64(seed_seq))
    L = d["levels"]
    width = 2 if mode == "single_level" else L
    Z = g.standard_normal((n, width))
    U = g.random(n)
    lam_S = R.leak_gain(dt, d["tau_S"])
    lams = [R.leak_gain(dt, tau) for tau in level_taus(d)]
    w = [1.0 / L] * L
    ones = [1.0] * L
    S, G = 0.0, [0.0] * L
    events, times = 0, []
    s_sum = s_sq = 0.0
    lvl_sq = [0.0] * L
    for t in range(n):
        if mode != "single_level":
            S = R.ms_integrated(w, ones, ones, G)                          # EQ-MS-3 read-out
        b = R.ignition_prob(d["gamma_sig"], S, d["theta0"])                # EQ-IGN-2 on the held S
        B = int(U[t] < R.hazard_prob(d["r_max"], b, dt))                  # EQ-HAZARD-1
        if t >= burn:
            s_sum += S
            s_sq += S * S
            if mode != "single_level":
                for l in range(L):
                    lvl_sq[l] += (w[l] * G[l]) ** 2
            if B:
                events += 1
                times.append(t * dt)
        zt = Z[t]
        if mode == "single_level":
            S = R.reset(S, B, d["rho_retain"])                             # EQ-RESET-1
            S = R.leak_step(S, R.drive(1.0, float(zt[0]), 1.0, float(zt[1])), lam_S)  # EQ-DRIVE-1, EQ-LEAK-1
        else:
            if B and mode == "multi_scale_L1_reset":
                G = R.ms_reset_level1(G, d["rho_retain"])                  # EQ-RESET-2
            elif B and mode == "multi_scale_all_reset":
                G = R.ms_reset_all(G, d["rho_retain"])
            G = R.ms_level_step(lams, G, [R.ms_level_input(float(z)) for z in zt])  # EQ-MS-5, Ψ off
    m = n - burn
    gaps = np.diff(np.asarray(times)) if len(times) > 1 else np.asarray([])
    out = {"events": events, "exposure_s": m * dt, "S_mean": s_sum / m,
           "S_sd": math.sqrt(max(0.0, s_sq / m - (s_sum / m) ** 2)),
           "pairs_within_window": int(np.sum(gaps <= d["cluster_window_s"])), "intervals": int(len(gaps))}
    if mode != "single_level":
        out["level_rms"] = [math.sqrt(v / m) for v in lvl_sq]
    return out


def summarise(runs: list[dict], d: dict = DESIGN) -> dict:
    ev = sum(r["events"] for r in runs)
    T = sum(r["exposure_s"] for r in runs)
    rate = ev / T
    half = 1.96 * math.sqrt(ev) / T
    s = {"events": ev, "exposure_s": T, "rate_per_s": rate, "rate_ci95_normal": [rate - half, rate + half],
         "rate_over_floor_hazard": rate / R.operating_point(d["gamma_sig"], d["theta0"], d["r_max"])["baseline_rate"],
         "S_sd_mean_over_runs": sum(r["S_sd"] for r in runs) / len(runs),
         "S_mean_mean_over_runs": sum(r["S_mean"] for r in runs) / len(runs)}
    iv = sum(r["intervals"] for r in runs)
    s["fraction_of_intervals_within_window"] = (sum(r["pairs_within_window"] for r in runs) / iv) if iv else None
    s["poisson_expectation_within_window"] = 1.0 - math.exp(-rate * d["cluster_window_s"])
    if "level_rms" in runs[0]:
        s["level_rms_of_weighted_G"] = [sum(r["level_rms"][l] for r in runs) / len(runs) for l in range(d["levels"])]
    s["per_run_events"] = [r["events"] for r in runs]
    return s


def build(d: dict = DESIGN) -> dict:
    seqs = np.random.SeedSequence(d["seed"]).spawn(d["runs"])
    modes = {m: summarise([run(m, s, d) for s in seqs], d) for m in MODES}
    op = R.operating_point(d["gamma_sig"], d["theta0"], d["r_max"])
    return {
        "schema": "apgi-ms-event-rate/1",
        "purpose": "SSOT §9.5 (EQ-RESET-2, F53 follow-up): stimulus-free event rate in multi-scale mode at the "
                   "declared operating point OP-V12, with the single-level core and two reset contrasts.",
        "design": d, "design_sha256": design_hash(), "source_sha256": source_hash(),
        "level_taus_s": level_taus(d),
        "operating_point": op,
        "modes": {m: {"rule": MODE_NOTE[m], **modes[m]} for m in MODES},
        "assumptions": [
            "stimulus-free standardized errors are independent N(0,1) draws (one per channel, one per level); "
            "standardization taken as exact",
            "Π_rel = Π_ℓ = 1, Γ_ℓ = 1, reservoir off (w_res = 0), w_ℓ = 1/4 (uniform at init), Ψ off",
            "θ_eff = θ₀ = 0.62 AU: η_θ = δ_reset = 0, no refractory, neuromodulatory or urgency term",
            "G_ℓ start at their stationary mean 0; G₃, G₄ (τ ≈ 32.7 h, 181 d) barely move in a 1000 s run",
            "rate CI is the normal approximation ±1.96·√n/T over pooled runs",
        ],
        "limitation": "A study of the reference equations at one declared point, not a fit and not a prediction "
                      "about data. r_max is a design value until fitted (B-13). The multi-scale weights, "
                      "precisions and gates are at their initial values; a fitted model can differ.",
    }


def _rounded(x, nd: int = 9):
    if isinstance(x, float):
        return round(x, nd)
    if isinstance(x, dict):
        return {k: _rounded(v, nd) for k, v in x.items()}
    if isinstance(x, list):
        return [_rounded(v, nd) for v in x]
    return x


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):   # round 92: a cp1252 console (non-interactive PowerShell) cannot print γ, θ
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    rep = _rounded(build())
    if "--check" in argv:
        old = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.exists() else None
        if old != rep:
            print(f"{REPORT.relative_to(ROOT)} is stale: rerun ms_event_rate.py")
            return 1
        print(f"{REPORT.relative_to(ROOT)} is current")
        return 0
    REPORT.write_text(json.dumps(rep, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {REPORT.relative_to(ROOT)}")
    print(f"  OP-V12: γ_sig·θ₀ {rep['operating_point']['gamma_sig_theta0']}, floor "
          f"{rep['operating_point']['propensity_floor']}, floor hazard {rep['operating_point']['baseline_rate']} /s")
    for m, r in rep["modes"].items():
        print(f"  {m}: {r['events']} events in {r['exposure_s']} s → {r['rate_per_s']} /s "
              f"(×{r['rate_over_floor_hazard']} floor), S sd {r['S_sd_mean_over_runs']}, "
              f"≤0.5 s intervals {r['fraction_of_intervals_within_window']} (Poisson {r['poisson_expectation_within_window']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
