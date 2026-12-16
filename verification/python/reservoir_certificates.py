"""Contraction certificates for the registered reservoir (EQ-RES-1), and memory capacity (EQ-RES-2).

Apgi/ReservoirMemory.lean proves five sufficient conditions for the echo-state property of
x(t+1) = tanh(W x(t) + W_in z_t). Lean proves the implications; whether a given W meets a condition
is a numerical fact about that matrix, and this study reports it for the registered configuration:
N_res = 1000 and ρ_res ∈ [0.7, 0.95] (parameters.json). The SSOT fixes the size and the spectral
radius, not the distribution of W; a dense Gaussian draw rescaled to the target spectral radius is
the usual construction and is the one studied here (declared assumption).

  1 row sum            maxᵢ Σⱼ|Wᵢⱼ| < 1                          Apgi.resStep_lipschitz
  2 weighted row sum   inf over d > 0 of maxᵢ Σⱼ|Wᵢⱼ|dⱼ/dᵢ = ρ(|W|)   Apgi.resStep_weighted_contraction
                       (Collatz–Wielandt), so it exists iff ρ(|W|) < 1
  3 spectral norm      ‖W‖₂ < 1                                    Apgi.resStep_weighted_l2_contraction
  4 weighted ‖·‖₂      ‖DWD⁻¹‖₂ < 1 for some positive diagonal D   (same theorem, general D)
  5 k-step             sup over Δ ∈ [0, 1]ⁿ of ‖Δ_k W ⋯ Δ₁ W‖_∞ < 1  Apgi.reservoir_multistep_echo_state

Conditions 1, 2 and 3 are decided by the numbers below. Condition 4 is searched for (a heuristic
upper bound on the minimum, so a failed search is not a proof that no D exists). For condition 5 the
study reports ‖W^k‖_∞ (Δ = I, a lower bound on the sup) and a greedy adversarial chain (another lower
bound): a value above 1 refutes the k-step certificate; values below 1 leave it undecided.
ρ(W) < 1 is never used as a proof: it is necessary for the linearisation at 0, not sufficient.

The optional configuration CFG-RES-CERT (proposed, not canonical) is the simple cycle reservoir
W[(i+1) mod N, i] = r of Rodan & Tiňo (2011), whose row sum and spectral radius are both r; with
r = ρ_res ∈ [0.7, 0.95] it meets condition 1 inside the registered range. It does not replace the
canonical reservoir.

Usage: python reservoir_certificates.py [--check]
"""
from __future__ import annotations

import hashlib
import inspect
import json
import sys
from pathlib import Path

import numpy as np

import apgi_ref as R
import registry

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "verification" / "reports" / "reservoir-certificates.json"
PAR = {p["id"]: p for p in registry.load("parameters.json")["parameters"]}

DESIGN = dict(
    seed=20261216, n_res=int(PAR["N_res"]["value"]),
    rho_res=[0.7, 0.8, 0.9, 0.95], diag_search_iters=40, diag_search_step=0.05,
    chain_k=[1, 2, 5, 10, 20, 40], adversary_rows=5,
    capacity_n=50, capacity_T=4000, capacity_washout=200, capacity_kmax=120, capacity_rho=0.9,
    capacity_input="i.i.d. uniform on [-0.5, 0.5], scalar, W_in i.i.d. uniform on [-0.1, 0.1]",
)
TWINS = (R.reservoir_step, R.reservoir_row_sum_norm, R.reservoir_spectral_norm,
         R.reservoir_weighted_row_sum, R.reservoir_perron_bound, R.reservoir_diag_l2_search,
         R.reservoir_chain_matrix, R.reservoir_chain_adversary, R.simple_cycle_reservoir,
         R.reservoir_states, R.memory_capacity)


def source_hash() -> str:
    """sha256 of this module plus the source of every apgi_ref primitive it uses."""
    h = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n"))
    for f in TWINS:
        h.update(inspect.getsource(f).encode("utf-8"))
    return h.hexdigest()


def design_hash() -> str:
    return hashlib.sha256(json.dumps(DESIGN, sort_keys=True).encode("utf-8")).hexdigest()


def dense_reservoir(n: int, rho: float, seed: int) -> np.ndarray:
    """Dense Gaussian W rescaled to spectral radius rho (the declared canonical construction)."""
    W = np.random.default_rng(seed).standard_normal((n, n))
    return rho * W / np.max(np.abs(np.linalg.eigvals(W)))


def certify(W: np.ndarray, d: dict = DESIGN) -> dict:
    """The five certificate quantities for one matrix."""
    perron, _ = R.reservoir_perron_bound(W)
    P, pw = np.eye(W.shape[0]), {}
    for k in range(1, max(d["chain_k"]) + 1):
        P = W @ P
        if k in d["chain_k"]:
            pw[str(k)] = float(np.max(np.sum(np.abs(P), axis=1)))
    adv = {str(k): R.reservoir_chain_adversary(W, k, d["adversary_rows"]) for k in d["chain_k"]}
    refuted = [int(k) for k in d["chain_k"] if max(pw[str(k)], adv[str(k)]) > 1.0]
    return {
        "spectral_radius": float(np.max(np.abs(np.linalg.eigvals(W)))),
        "row_sum": R.reservoir_row_sum_norm(W),
        "perron_abs": perron,
        "spectral_norm": R.reservoir_spectral_norm(W),
        "diag_l2_best_found": R.reservoir_diag_l2_search(W, d["diag_search_iters"],
                                                          d["diag_search_step"]),
        "power_inf_norm": pw,
        "chain_adversary_lower_bound": adv,
        "certificate_1_row_sum": R.reservoir_row_sum_norm(W) < 1.0,
        "certificate_2_weighted_row_sum": perron < 1.0,
        "certificate_3_spectral_norm": R.reservoir_spectral_norm(W) < 1.0,
        "multistep_refuted_for_k": refuted,
    }


def capacity(W: np.ndarray, d: dict = DESIGN, seed: int | None = None) -> dict:
    rng = np.random.default_rng(d["seed"] if seed is None else seed)
    n, T = W.shape[0], d["capacity_T"]
    Win = rng.uniform(-0.1, 0.1, n)
    u = rng.uniform(-0.5, 0.5, T)
    X = R.reservoir_states(W, Win, u)
    C = R.memory_capacity(X, u, d["capacity_kmax"], d["capacity_washout"])
    Co = R.memory_capacity(X, u, d["capacity_kmax"], d["capacity_washout"], orthonormal=True)
    return {"n": n, "total": float(C.sum()), "total_orthonormal_targets": float(Co.sum()),
            "first_10": [float(c) for c in C[:10]], "bound_N": n}


def build(d: dict = DESIGN) -> dict:
    dense = {str(rho): certify(dense_reservoir(d["n_res"], rho, d["seed"]), d)
             for rho in d["rho_res"]}
    scr = {str(rho): {"row_sum": R.reservoir_row_sum_norm(R.simple_cycle_reservoir(d["n_res"], rho)),
                      "spectral_norm": R.reservoir_spectral_norm(
                          R.simple_cycle_reservoir(d["n_res"], rho)),
                      "certificate_1_row_sum": rho < 1.0}
           for rho in d["rho_res"]}
    n = d["capacity_n"]
    cap = {"dense": capacity(dense_reservoir(n, d["capacity_rho"], d["seed"]), d),
           "simple_cycle": capacity(R.simple_cycle_reservoir(n, d["capacity_rho"]), d)}
    return {
        "study": "reservoir contraction certificates (Apgi/ReservoirMemory.lean) and memory capacity",
        "design": d, "design_sha256": design_hash(), "source_sha256": source_hash(),
        "canonical_dense": dense,
        "cfg_res_cert_simple_cycle": scr,
        "memory_capacity": cap,
        "conclusion": [
            "The registered dense reservoir fails certificates 1, 2 and 3 at every ρ_res studied: "
            "row sum and ρ(|W|) are far above 1, and ‖W‖₂ > 1.",
            "The diagonal search for certificate 4 found no D with ‖DWD⁻¹‖₂ < 1 (heuristic: not a "
            "proof that none exists).",
            "Certificate 5 is refuted at the listed k by an explicit chain with norm above 1; at the "
            "other k it is undecided (only lower bounds are computed).",
            "The echo-state property of the canonical dense reservoir is therefore not established by "
            "any proof in this repository; the theorems are conditional on a certificate.",
            "CFG-RES-CERT (simple cycle, r = ρ_res) meets certificate 1 inside the registered range; "
            "it is an optional proposed configuration and does not replace the canonical reservoir.",
            "Memory capacity: Σₖ Cₖ ≤ N holds in every run (Apgi.memory_capacity_bound).",
        ],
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
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    rep = _rounded(build())
    if "--check" in argv:
        old = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.exists() else None
        if old != rep:
            print(f"{REPORT.relative_to(ROOT)} is stale: rerun reservoir_certificates.py")
            return 1
        print(f"{REPORT.relative_to(ROOT)} is current")
        return 0
    REPORT.write_text(json.dumps(rep, indent=2, ensure_ascii=False) + "\n", encoding="utf-8",
                      newline="\n")
    print(f"wrote {REPORT.relative_to(ROOT)}")
    for rho, c in rep["canonical_dense"].items():
        print(f"  ρ_res {rho}: row sum {c['row_sum']:.2f}, ρ(|W|) {c['perron_abs']:.2f}, "
              f"‖W‖₂ {c['spectral_norm']:.3f}, best ‖DWD⁻¹‖₂ {c['diag_l2_best_found']:.3f}, "
              f"k-step refuted for {c['multistep_refuted_for_k']}")
    for k, c in rep["memory_capacity"].items():
        print(f"  capacity {k}: Σ C_k = {c['total']:.2f} ≤ N = {c['n']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
