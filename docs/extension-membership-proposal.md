# Extension membership of the manifest-free parameters: proposal (task 61a, second part)

Round 88, 2026-11-29. Proposed by Claude for the author's review; nothing is assigned in the registry until the author approves (`approve_records.py`). The 69 parameters are those `docs/record-approval-list.md` lists as counted in no manifest. Each is placed by the SSOT §11 module table (the equation it enters) or, where it is not a model parameter, by its role. Two need a decision the SSOT does not make.

## Core (minimal core; SSOT §10–§8, counted as derived, label or bound rather than fitted) (11)

- `theta_operating_lower` θ_lo: θ₀ band label of the core threshold
- `theta_operating_upper` θ_hi: θ₀ band label of the core threshold
- `gamma_theta` γ_θ: = 1/τ_θ (EQ-ALLO-1)
- `lambda` λ: = 1 − exp(−dt/τ_S) (EQ-LEAK-1)
- `tau_sigma` τ_σ: = 1/γ_sig (EQ-IGN-1)
- `ne_subdominance_bound` max |γ_NE|·g_NE: NE clamp of SSOT Step 5 (EQ-NE-1)
- `gamma_NE` γ_NE: NE factor of θ_eff (EQ-THEFF-1; 0 recovers θ)
- `beta_DA` β_DA: DA bias of SSOT Step 5
- `alpha_EMA` α_EMA: precision estimator (EQ-EMA-1/2)
- `beta_Sigma` β_Σ: = 1 − α_EMA (EQ-EMA-1)
- `c_3` c₃: optional action-cost term of EQ-COST-1 (0 unless declared)

## Extension: Somatic marker (EQ-PREC-SM-1, EQ-SM-1) (5)

- `beta_SM` β_SM
- `beta_somatic` β_somatic: linear variant; one of the two is declared per analysis
- `M_hat` M̂(c,a)
- `gamma_V` γ_V
- `gamma_A_M` γ_A^M

## Extension: Valence transform Ψ (EQ-PSI-1, EQ-MS-1) (5)

- `alpha_plus` α⁺
- `alpha_minus` α⁻
- `gamma_plus` γ⁺
- `gamma_minus` γ⁻
- `m_Psi` m_Ψ

## Extension: Fast refractory (EQ-REF-1) (1)

- `tau_ref` τ_ref

## Proposed: Biphasic refractory (R5) (1)

- `tau_fac` τ_fac

## Extension: Urgency (EQ-URG-1, R7) (1)

- `tau_u` τ_u

## Proposed: Anticipatory cost (EQ-ANT-1) (1)

- `T_ant` T_ant

## Extension: Temporal strata (EQ-MS-1 … EQ-MS-4, EQ-PREC-ODE-1, EQ-GEO-1, EQ-GRAD-1) (15)

- `C_down` C_down
- `C_up` C_up
- `alpha_Pi` α_Π
- `tau_Pi` τ_Π
- `gamma_psi` γ_ψ
- `C_down_tau_Pi` C_down·τ_Π
- `C_up_tau_Pi` C_up·τ_Π
- `kappa_down` κ_down
- `kappa_nn` κ_{k,k+1}
- `w_level` w_ℓ, w_res: level weights (EQ-MS-2)
- `h_hier` h
- `tau_min` τ_min
- `tau_max` τ_max
- `tau_0_geo` τ₀: analytic sampling only (R9)
- `k_geo` k: analytic sampling only (R9)

## Extension: Oscillatory gate (EQ-KUR-1, EQ-KUR-2) (2)

- `K_ell` K_ℓ
- `K_ell_m` K_ℓm

## Extension: Reservoir (EQ-RES-1, EQ-RES-2) (5)

- `rho_res` ρ_res
- `rho_crit` ρ_crit: regime label
- `N_res` N
- `tau_res` τ_res
- `dt_reservoir` Δt_res: step rule while the reservoir is active

## Canonical v1.2 analysis form: Cusp attractor (EQ-CUSP-1, EQ-CUSP-2) (2)

- `a_cusp` a
- `u_0` u₀

## Measurement / bridge (not a model parameter; R12 and the κ bridge) (9)

- `kappa` κ
- `kappa_syn` κ_syn
- `kappa_pop` κ_pop
- `kappa_beh` κ_beh
- `R_L` R_L
- `c_theta` c_θ: composite κ·Δb·λ_c of the v1.1 cost term
- `k_B` k_B: physical constant
- `T_body` T_env: convention
- `landauer_310K` E_L: physical law

## Observation model (Pred 1.E; EQ-OBS-2), not the access model (4)

- `alpha_psy` α_psy
- `alpha_psy_log` α_psy,log: descriptive
- `lambda_lapse` λ_lapse: nuisance
- `g_guess` g: nuisance

## Pre-registered criterion or label (record, not model) (5)

- `bf10_threshold_pred_0B` BF₁₀*
- `r_HIGH` r_HIGH
- `err_gate` err_gate: proposed reading (A2.5)
- `alpha_DFA` α_DFA: MS-H1 prediction
- `protocol_seeds` seed_P1…P7: reproducibility label

## Author decision needed (no SSOT §11 module names it) (2)

- `gamma_M_theta` γ_M^θ: EQ-ALLO-R1 reduced allostatic form: a declared reduced form of the core update, or an Extension
- `gamma_A_theta` γ_A^θ: as γ_M^θ

**Decided 2026-11-29 (round 91):** both are a *declared reduced form of the core threshold update (EQ-ALLO-R1)*, not an Extension (parameters.json `membership`). λ_allo and τ_allo (registered in round 89, after this proposal) remain unassigned: the author has not yet chosen a membership for the θ_slow baseline.

**Decided 2026-11-30 (round 94):** λ_allo and τ_allo carry the membership *Descriptive: Glossary and Notation only (no v1.2 equation)* (parameters.json `membership`). No v1.2 equation, SSOT module, Lean theorem or test uses them; they are stated only in the Glossary entry "Allostatic meta-learning" and the Notation Appendix rows they were registered from, so the membership states a checked fact and adds no model claim. No parameter is left without a membership.

Total: 69.
