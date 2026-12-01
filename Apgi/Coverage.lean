module

public import Apgi.Core
public import Apgi.Extensions
public import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Lean statements for the remaining registered equations (scope decision (b))

Every equation in `specification/equations.json` carries at least one Lean-backed
statement. This module covers the 22 that had none after task 55: the error and
standardization rules, the EMA estimator, relative precision, the soft floor, the
step rule, the continuous and reduced threshold forms, anticipation, cost and value,
the precision ODE, level salience, aggregation, Kuramoto, the reservoir and the
thermodynamic bridges. Each theorem has a float64 twin in `test_registry_equations.py`.
-/

@[expose] public section

namespace Apgi

/-! ## EQ-ERR-1 and EQ-STD-1 -/

noncomputable def predError (x xh : ℝ) : ℝ := x - xh

theorem predError_self (x : ℝ) : predError x x = 0 := sub_self x

theorem predError_antisymm (x xh : ℝ) : predError x xh = -predError xh x := by
  unfold predError
  ring

/-- z = (ε − μ_ref)/(σ_ref + ε_stab). -/
noncomputable def standardize (ε μ σ es : ℝ) : ℝ := (ε - μ) / (σ + es)

theorem standardize_at_mean (μ σ es : ℝ) : standardize μ μ σ es = 0 := by
  simp [standardize]

/-- Errors equidistant from the reference mean standardize to opposite values. -/
theorem standardize_odd (μ σ es d : ℝ) :
    standardize (μ + d) μ σ es = -standardize (μ - d) μ σ es := by
  unfold standardize
  rw [← neg_div]
  congr 1
  ring

theorem standardize_monotone {μ σ es ε₁ ε₂ : ℝ} (hs : 0 < σ + es) (h : ε₁ ≤ ε₂) :
    standardize ε₁ μ σ es ≤ standardize ε₂ μ σ es := by
  unfold standardize
  exact div_le_div_of_nonneg_right (by linarith) hs.le

/-! ## EQ-EMA-1, EQ-EMA-2 (two-step EMA) -/

/-- α_EMA = 1 − exp(−dt/T_window). -/
noncomputable def emaAlpha (dt T : ℝ) : ℝ := 1 - Real.exp (-(dt / T))

theorem emaAlpha_mem_Ioo {dt T : ℝ} (hT : 0 < T) (hdt : 0 < dt) :
    emaAlpha dt T ∈ Set.Ioo (0 : ℝ) 1 :=
  leakGain_mem_Ioo hT hdt

noncomputable def emaMean (μ ε α : ℝ) : ℝ := (1 - α) * μ + α * ε

/-- The variance residual uses the mean μ BEFORE ε enters it. -/
noncomputable def emaVar (v μ ε α : ℝ) : ℝ := (1 - α) * v + α * (ε - μ) ^ 2

theorem emaMean_mem_Icc {lo hi μ ε α : ℝ} (hμ : μ ∈ Set.Icc lo hi) (hε : ε ∈ Set.Icc lo hi)
    (h0 : 0 ≤ α) (h1 : α ≤ 1) : emaMean μ ε α ∈ Set.Icc lo hi := by
  have h := convex_update_mem_Icc hμ hε h0 h1
  have e : emaMean μ ε α = μ + α * (ε - μ) := by
    unfold emaMean
    ring
  rw [e]
  exact h

theorem emaVar_nonneg {v μ ε α : ℝ} (hv : 0 ≤ v) (h0 : 0 ≤ α) (h1 : α ≤ 1) :
    0 ≤ emaVar v μ ε α := by
  unfold emaVar
  exact add_nonneg (mul_nonneg (by linarith) hv) (mul_nonneg h0 (sq_nonneg _))

/-- A sample at the running mean only shrinks the variance: mean-centred, not E[ε²]. -/
theorem emaVar_at_mean (v μ α : ℝ) : emaVar v μ μ α = (1 - α) * v := by
  simp [emaVar]

/-! ## EQ-PREC-REL-1 -/

noncomputable def precRel (pe pbar : ℝ) : ℝ := pe / pbar

theorem precRel_self {pbar : ℝ} (h : pbar ≠ 0) : precRel pbar pbar = 1 := div_self h

theorem precRel_mem_Icc {lo hi pe pbar : ℝ} (hb : 0 < pbar) (h : pe ∈ Set.Icc lo hi) :
    precRel pe pbar ∈ Set.Icc (lo / pbar) (hi / pbar) := by
  unfold precRel
  rw [Set.mem_Icc] at h ⊢
  exact ⟨div_le_div_of_nonneg_right h.1 hb.le, div_le_div_of_nonneg_right h.2 hb.le⟩

/-! ## EQ-FLOOR-1: the soft-threshold floor σ(−γ_sig·θ_eff) -/

/-- The floor is at most ε exactly when γ_sig·θ_eff ≥ log(1/ε − 1). -/
theorem floor_le_iff {k θ ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) :
    ignitionProb k 0 θ ≤ ε ↔ Real.log (1 / ε - 1) ≤ k * θ := by
  have he : -k * (0 - θ) = k * θ := by ring
  unfold ignitionProb
  rw [he]
  have hpos : 0 < 1 + Real.exp (k * θ) := by positivity
  have hq : 0 < 1 / ε - 1 := by
    rw [sub_pos, lt_div_iff₀ hε0]
    linarith
  rw [Real.log_le_iff_le_exp hq, div_le_iff₀ hpos, div_sub_one hε0.ne', div_le_iff₀ hε0]
  constructor <;> intro h <;> nlinarith

/-- R1 worked value: a floor ≤ 0.01 needs γ_sig·θ_eff ≥ log 99 ≈ 4.60. -/
theorem floor_le_one_percent_iff (k θ : ℝ) :
    ignitionProb k 0 θ ≤ 1 / 100 ↔ Real.log 99 ≤ k * θ := by
  have h := floor_le_iff (k := k) (θ := θ) (ε := 1 / 100) (by norm_num) (by norm_num)
  norm_num at h ⊢
  exact h

/-- B-13: the declared v1.2 operating point OP-V12 (γ_sig = 15/2, θ₀ = 31/50 AU) has a soft floor
σ(−γ_sig·θ₀) ≤ 1 %. Proof: log 99 ≤ 4.65, because
e⁴·e^0.65 ≥ 2.7182818283⁴ · (1 + 0.65 + 0.65²/2) > 99. -/
theorem opV12_floor_le_one_percent : ignitionProb (15 / 2) 0 (31 / 50) ≤ 1 / 100 := by
  rw [floor_le_one_percent_iff]
  have he : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have hq : (1 : ℝ) + 0.65 + 0.65 ^ 2 / 2 ≤ Real.exp 0.65 :=
    Real.quadratic_le_exp_of_nonneg (by norm_num)
  have h4 : Real.exp 4 = Real.exp 1 ^ 4 := by
    rw [← Real.exp_nat_mul]; norm_num
  have hsplit : Real.exp ((15 / 2 : ℝ) * (31 / 50)) = Real.exp 4 * Real.exp 0.65 := by
    rw [← Real.exp_add]; norm_num
  rw [Real.log_le_iff_le_exp (by norm_num), hsplit, h4]
  have ha : (54.5 : ℝ) ≤ Real.exp 1 ^ 4 := by
    have : (2.7182818283 : ℝ) ^ 4 ≤ Real.exp 1 ^ 4 := by gcongr
    nlinarith
  have hb : (1.86 : ℝ) ≤ Real.exp 0.65 := by nlinarith
  have hb0 : (0 : ℝ) ≤ Real.exp 0.65 := (Real.exp_pos _).le
  nlinarith [mul_le_mul ha hb (by norm_num) (by positivity)]

/-- B-13: at OP-V12 (r_max = 10 s⁻¹) the stimulus-free hazard r_max·σ(−γ_sig·θ₀) is at most 0.1 s⁻¹
(before noise in S, EQ-FLOOR-1). -/
theorem opV12_baseline_hazard_le : 10 * ignitionProb (15 / 2) 0 (31 / 50) ≤ 1 / 10 := by
  have := opV12_floor_le_one_percent
  linarith

/-! ## EQ-STEP-1 -/

/-- The step rule dt ≤ τ/10 implies the forward-Euler precondition dt ≤ τ. -/
theorem euler_step_mem_Icc_of_stepRule {lo hi x u dt τ : ℝ} (hx : x ∈ Set.Icc lo hi)
    (hu : u ∈ Set.Icc lo hi) (hτ : 0 < τ) (hdt0 : 0 ≤ dt) (hrule : dt ≤ τ / 10) :
    x + (dt / τ) * (u - x) ∈ Set.Icc lo hi :=
  euler_step_mem_Icc hx hu hτ hdt0 (by linarith)

/-! ## EQ-ALLO-C1, EQ-ALLO-R1: continuous threshold dynamics between events -/

/-- Closed-form path between ignitions with constant drive D = η_θ[C − V]:
    θ(t) = θ* + (θ(0) − θ*)·e^{−t/τ}, θ* = θ₀ + τ·D. -/
noncomputable def alloPath (θ₀ τ D θi t : ℝ) : ℝ :=
  (θ₀ + τ * D) + (θi - (θ₀ + τ * D)) * Real.exp (-(t / τ))

/-- The closed form solves dθ/dt = −(θ − θ₀)/τ + D (EQ-ALLO-C1 with ξ_θ = 0, no event). -/
theorem alloPath_hasDerivAt {θ₀ τ D θi : ℝ} (hτ : τ ≠ 0) (t : ℝ) :
    HasDerivAt (alloPath θ₀ τ D θi) (-(alloPath θ₀ τ D θi t - θ₀) / τ + D) t := by
  have h1 : HasDerivAt (fun t : ℝ => -(t / τ)) (-(1 / τ)) t :=
    ((hasDerivAt_id t).div_const τ).neg
  have h3 := (h1.exp.const_mul (θi - (θ₀ + τ * D))).const_add (θ₀ + τ * D)
  have hf : alloPath θ₀ τ D θi =
      fun x => θ₀ + τ * D + (θi - (θ₀ + τ * D)) * Real.exp (-(x / τ)) := by
    funext x
    rfl
  rw [hf]
  refine h3.congr_deriv ?_
  beta_reduce
  field_simp
  ring

/-- EQ-ALLO-R1 is the same dynamics with D = γ_M^θ[1 − S_met] + γ_A^θ·A. -/
theorem alloReduced_hasDerivAt {θ₀ τ γM Sm γA A θi : ℝ} (hτ : τ ≠ 0) (t : ℝ) :
    HasDerivAt (alloPath θ₀ τ (γM * (1 - Sm) + γA * A) θi)
      (-(alloPath θ₀ τ (γM * (1 - Sm) + γA * A) θi t - θ₀) / τ + (γM * (1 - Sm) + γA * A)) t :=
  alloPath_hasDerivAt hτ t

/-! ## EQ-ANT-1 -/

/-- Deterministic anticipation: Ĉ(t) = C(t + T_ant). -/
noncomputable def anticipated (C : ℝ → ℝ) (Tant t : ℝ) : ℝ := C (t + Tant)

/-- T_ant = 0 recovers the reactive cost of EQ-ALLO-1. -/
theorem anticipated_zero (C : ℝ → ℝ) (t : ℝ) : anticipated C 0 t = C t := by
  simp [anticipated]

/-! ## EQ-COST-1, EQ-VAL-1 -/

noncomputable def costC (c1 c2 c3 S Bp a : ℝ) : ℝ := c1 * S + c2 * Bp + c3 * a

noncomputable def valueV (v1 v2 ze zi : ℝ) : ℝ := v1 * |ze| + v2 * |zi|

theorem valueV_nonneg {v1 v2 : ℝ} (h1 : 0 ≤ v1) (h2 : 0 ≤ v2) (ze zi : ℝ) :
    0 ≤ valueV v1 v2 ze zi := by
  unfold valueV
  positivity

/-- With c₂ ≥ 0 the previous ignition never lowers the cost. -/
theorem costC_monotone_ignition {c1 c2 c3 S a B₁ B₂ : ℝ} (hc : 0 ≤ c2) (h : B₁ ≤ B₂) :
    costC c1 c2 c3 S B₁ a ≤ costC c1 c2 c3 S B₂ a := by
  unfold costC
  nlinarith [mul_le_mul_of_nonneg_left h hc]

/-- Greater information value never raises the next threshold (η_θ ≥ 0). -/
theorem thresholdStep_antitone_value {θ θ₀ η C V₁ V₂ δ B dt τ : ℝ} (hη : 0 ≤ η) (h : V₁ ≤ V₂) :
    thresholdStep θ θ₀ η C V₂ δ B dt τ ≤ thresholdStep θ θ₀ η C V₁ δ B dt τ :=
  thresholdStep_monotone_drive hη (by linarith)

/-! ## EQ-PREC-ODE-1 -/

/-- dΠ_ℓ/dt = −Π_ℓ/τ_Π + α_Π|ε_ℓ| + C_down(Π_{ℓ+1} − Π_ℓ) + C_up·ψ(z_{ℓ−1}). -/
noncomputable def precOdeRate (p eps pup zdown τ α cd cu γ : ℝ) : ℝ :=
  -p / τ + α * |eps| + cd * (pup - p) + cu * psiSmall γ zdown

/-- The rate is strictly decreasing in Π_ℓ (τ_Π > 0, C_down ≥ 0): one equilibrium per input. -/
theorem precOdeRate_strictAnti {eps pup zdown τ α cd cu γ : ℝ} (hτ : 0 < τ) (hcd : 0 ≤ cd) :
    StrictAnti (fun p => precOdeRate p eps pup zdown τ α cd cu γ) := by
  intro a b hab
  have e : ∀ p : ℝ, -p / τ = -(p * τ⁻¹) := fun p => by ring
  have hi : 0 < τ⁻¹ := inv_pos.2 hτ
  simp only [precOdeRate, e]
  nlinarith [mul_lt_mul_of_pos_right hab hi, mul_le_mul_of_nonneg_left hab.le hcd]

/-- With α_Π = 0, equal neighbours and zero lower-level error, the ODE is pure decay. -/
theorem precOdeRate_pure_decay (p eps τ cd cu γ : ℝ) :
    precOdeRate p eps p 0 τ 0 cd cu γ = -p / τ := by
  simp [precOdeRate, psiSmall]

/-! ## OSF Table 1 reduced precision equation (F52; Amendment 2 note A2-E35)

The locked pre-registration writes dΠⁱ/dt = η_Π·(|εⁱ| − Πⁱ) + ρ_Π·(Πⁱ_opt − Πⁱ).
It is a named single-level variant of EQ-PREC-ODE-1 with an allostatic restoring
target: EQ-PREC-ODE-1 with the couplings off, α_Π = η_Π and 1/τ_Π = η_Π + ρ_Π,
plus the constant drive ρ_Π·Πⁱ_opt. -/

/-- The OSF Table 1 rate (η_Π, ρ_Π in s⁻¹; Πⁱ_opt the Table 23 restoring target). -/
noncomputable def osfPrecRate (p eps η ρ popt : ℝ) : ℝ := η * (|eps| - p) + ρ * (popt - p)

/-- Exact decomposition: the OSF rate is EQ-PREC-ODE-1 at one level (neighbour equal,
lower-level input 0) with α_Π = η_Π and τ_Π = 1/(η_Π + ρ_Π), plus ρ_Π·Πⁱ_opt. -/
theorem osfPrecRate_decompose {η ρ : ℝ} (h : 0 < η + ρ) (p eps popt cd cu γ : ℝ) :
    osfPrecRate p eps η ρ popt = precOdeRate p eps p 0 (1 / (η + ρ)) η cd cu γ + ρ * popt := by
  have hne : η + ρ ≠ 0 := h.ne'
  simp only [osfPrecRate, precOdeRate, psiSmall, mul_zero, Real.tanh_zero, sub_self, add_zero]
  field_simp
  ring

/-- The two forms agree at every Π and ε exactly when ρ_Π·Πⁱ_opt = 0. -/
theorem osfPrecRate_eq_precOdeRate_iff {η ρ popt : ℝ} (h : 0 < η + ρ) (cd cu γ : ℝ) :
    (∀ p eps : ℝ, osfPrecRate p eps η ρ popt = precOdeRate p eps p 0 (1 / (η + ρ)) η cd cu γ) ↔
      ρ * popt = 0 := by
  constructor
  · intro hall
    have h1 := osfPrecRate_decompose h 0 0 popt cd cu γ
    rw [hall 0 0] at h1
    linarith
  · intro h0 p eps
    rw [osfPrecRate_decompose h p eps popt cd cu γ, h0, add_zero]

/-- For η_Π + ρ_Π > 0 the OSF rate is strictly decreasing in Πⁱ: one equilibrium per input. -/
theorem osfPrecRate_strictAnti {eps η ρ popt : ℝ} (h : 0 < η + ρ) :
    StrictAnti (fun p => osfPrecRate p eps η ρ popt) := by
  intro a b hab
  have k := mul_lt_mul_of_pos_left hab h
  simp only [osfPrecRate]
  nlinarith [k]

/-- The equilibrium Πⁱ* = (η_Π·|εⁱ| + ρ_Π·Πⁱ_opt)/(η_Π + ρ_Π). -/
noncomputable def osfPrecEq (eps η ρ popt : ℝ) : ℝ := (η * |eps| + ρ * popt) / (η + ρ)

theorem osfPrecRate_equilibrium {eps η ρ popt p : ℝ} (h : 0 < η + ρ) :
    osfPrecRate p eps η ρ popt = 0 ↔ p = osfPrecEq eps η ρ popt := by
  unfold osfPrecRate osfPrecEq
  rw [eq_div_iff h.ne']
  constructor <;> intro hh <;> linear_combination -hh

/-- With η_Π, ρ_Π ≥ 0 the equilibrium lies between |εⁱ| and Πⁱ_opt (a weighted mean of the two). -/
theorem osfPrecEq_between {eps η ρ popt : ℝ} (hη : 0 ≤ η) (hρ : 0 ≤ ρ) (h : 0 < η + ρ) :
    min |eps| popt ≤ osfPrecEq eps η ρ popt ∧ osfPrecEq eps η ρ popt ≤ max |eps| popt := by
  unfold osfPrecEq
  constructor
  · rw [le_div_iff₀ h]
    nlinarith [mul_le_mul_of_nonneg_left (min_le_left |eps| popt) hη,
      mul_le_mul_of_nonneg_left (min_le_right |eps| popt) hρ]
  · rw [div_le_iff₀ h]
    nlinarith [mul_le_mul_of_nonneg_left (le_max_left |eps| popt) hη,
      mul_le_mul_of_nonneg_left (le_max_right |eps| popt) hρ]

/-! ## EQ-MS-1 (EQ-MS-3 shares the convex bounds msGlobal_le / msGlobal_ge) -/

/-- S_inst,ℓ = Π_rel,ℓ·|Ψ(z_ℓ)|_ex·Γ_ℓ. -/
noncomputable def msDrive (prel psiEx gate : ℝ) : ℝ := prel * psiEx * gate

/-- Magnitude, not direction, drives ignition: opposite-signed errors give the same level
    salience under the symmetric Ψ. -/
theorem msDrive_sign_symmetric (prel α γ m gate z : ℝ) :
    msDrive prel (|psi α α γ γ (-z)| - m) gate = msDrive prel (|psi α α γ γ z| - m) gate := by
  rw [psi_odd_of_symmetric, abs_neg]

/-- Γ = 1 recovers salience without synchrony gating. -/
theorem msDrive_gate_one (prel x : ℝ) : msDrive prel x 1 = prel * x := by
  simp [msDrive]

theorem msDrive_gate_monotone {prel x g₁ g₂ : ℝ} (hp : 0 ≤ prel) (hx : 0 ≤ x) (h : g₁ ≤ g₂) :
    msDrive prel x g₁ ≤ msDrive prel x g₂ := by
  unfold msDrive
  exact mul_le_mul_of_nonneg_left h (mul_nonneg hp hx)

/-! ## EQ-MS-3: per-level integration versus one leak on the aggregate (F36) -/

/-- One exact-exponential step of every level integrator, G_ℓ ← (1 − λ_ℓ)·G_ℓ + λ_ℓ·x_ℓ with
    λ_ℓ = 1 − e^{−dt/τ_ℓ} (Math Spec v1.2 Eq. 52; `leakStep` per level). -/
noncomputable def msLevelStep {n : ℕ} (lam G x : Fin n → ℝ) : Fin n → ℝ :=
  fun i => leakStep (G i) (x i) (lam i)

/-- The integrate-then-weight aggregate Σ_ℓ c_ℓ·G_ℓ with c_ℓ = w_ℓ·Π_rel,ℓ^eff·Γ_ℓ (EQ-MS-3,
    reservoir term omitted). -/
noncomputable def msAgg {n : ℕ} (c G : Fin n → ℝ) : ℝ := ∑ i, c i * G i

/-- With one rate for every level and gains held over the step, integrating per level and then
    weighting equals one leak on the weighted aggregate: the two forms of F36 coincide. -/
theorem msLevelStep_agg_of_common_rate {n : ℕ} (c G x lam : Fin n → ℝ) (l : ℝ)
    (h : ∀ i, lam i = l) :
    msAgg c (msLevelStep lam G x) = leakStep (msAgg c G) (msAgg c x) l := by
  unfold msAgg msLevelStep leakStep
  simp only [h]
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl (fun i _ => by ring)

/-- With two levels at different rates no single leak, at any rate, reproduces the per-level
    form: Dynamical Formulation Eq. 22 (one leak on S_global) and Math Spec Eqs. 52-53 are
    different models whenever τ_1 ≠ τ_2. -/
theorem msLevelStep_ne_singleLeak (lam : Fin 2 → ℝ) (h : lam 0 ≠ lam 1) :
    ∃ G x : Fin 2 → ℝ, ∀ l : ℝ,
      msAgg (fun _ => 1) (msLevelStep lam G x) ≠
        leakStep (msAgg (fun _ => 1) G) (msAgg (fun _ => 1) x) l := by
  refine ⟨fun _ => 0, ![1, -1], fun l hh => h ?_⟩
  simp only [msAgg, msLevelStep, leakStep, Fin.sum_univ_two, Matrix.cons_val_zero,
    Matrix.cons_val_one] at hh
  linarith

/-! ## EQ-MS-5: the level input, Ψ inside the integrated drive (F53, round 89) -/

/-- The level-ℓ integrator input a_ℓ (SSOT EQ-MS-5): |Ψ(z_ℓ)|_ex when the valence transform is on,
    |z_ℓ|_ex when it is off. -/
noncomputable def msLevelInput (psiOn : Bool) (αp αm γp γm mPsi m0 z : ℝ) : ℝ :=
  if psiOn then |psi αp αm γp γm z| - mPsi else |z| - m0

/-- With Ψ off the level input is the core excess magnitude |z|_ex. -/
theorem msLevelInput_off (αp αm γp γm mPsi m0 z : ℝ) :
    msLevelInput false αp αm γp γm mPsi m0 z = |z| - m0 := by
  simp [msLevelInput]

/-- With Ψ on the level input is the excess magnitude that EQ-MS-1 weights. -/
theorem msLevelInput_on (αp αm γp γm mPsi m0 z : ℝ) :
    msLevelInput true αp αm γp γm mPsi m0 z = |psi αp αm γp γm z| - mPsi := by
  simp [msLevelInput]

/-- An integrator fed its own value is at its stationary point, at every rate. -/
theorem msLevelStep_fixed {n : ℕ} (lam a : Fin n → ℝ) : msLevelStep lam a a = a := by
  funext i
  simp only [msLevelStep, leakStep]
  ring

/-- Stationary agreement (F53): with gains held constant and every level integrator at the
    stationary point of its input a, the integrate-then-weight read-out EQ-MS-3 equals the
    instantaneous aggregate EQ-MS-2 of the level drives EQ-MS-1 built from the same input. -/
theorem ms_stationary_agree {n : ℕ} (lam w prel gate a : Fin n → ℝ) :
    msAgg (fun i => w i * prel i * gate i) (msLevelStep lam a a) =
      ∑ i, w i * msDrive (prel i) (a i) (gate i) := by
  rw [msLevelStep_fixed]
  unfold msAgg msDrive
  exact Finset.sum_congr rfl (fun i _ => by ring)

/-- The agreement needs the same input: for one level with a nonzero weighted gain, the stationary
    read-out of an integrator fed b equals the level drive built from a only when b = a. This is why
    Ψ must enter the integrated drive whenever it enters the level salience. -/
theorem ms_stationary_agree_iff (lam w prel gate a b : ℝ) (hc : w * prel * gate ≠ 0) :
    msAgg (fun _ : Fin 1 => w * prel * gate)
        (msLevelStep (fun _ => lam) (fun _ => b) (fun _ => b)) =
      ∑ _i : Fin 1, w * msDrive prel a gate ↔ b = a := by
  rw [msLevelStep_fixed]
  simp only [msAgg, msDrive, Fin.sum_univ_one]
  constructor
  · intro h
    have h' : (w * prel * gate) * (b - a) = 0 := by linarith
    rcases mul_eq_zero.mp h' with h0 | h0
    · exact absurd h0 hc
    · linarith
  · intro h
    rw [h]
    ring

/-! ## EQ-RESET-2: the multi-scale reset acts on Level 1 (F53, round 89) -/

/-- On an ignition event in multi-scale mode only the Level-1 integrator (index 0) is scaled:
    G₁ ← ρ·G₁, G_ℓ unchanged for ℓ ≥ 2. -/
noncomputable def msResetL1 {n : ℕ} (ρ : ℝ) (G : Fin (n + 1) → ℝ) : Fin (n + 1) → ℝ :=
  fun i => if i = 0 then ρ * G i else G i

theorem msResetL1_higher {n : ℕ} (ρ : ℝ) (G : Fin (n + 1) → ℝ) (i : Fin (n + 1)) (hi : i ≠ 0) :
    msResetL1 ρ G i = G i := by
  simp [msResetL1, hi]

/-- After a Level-1 reset the read-out falls by (1 − ρ)·c₁·G₁ and by nothing else. -/
theorem msAgg_resetL1 {n : ℕ} (ρ : ℝ) (c G : Fin (n + 1) → ℝ) :
    msAgg c (msResetL1 ρ G) = msAgg c G - (1 - ρ) * (c 0 * G 0) := by
  unfold msAgg msResetL1
  rw [Fin.sum_univ_succ, Fin.sum_univ_succ]
  simp only [Fin.succ_ne_zero, ↓reduceIte]
  ring

/-- One multi-scale step with the Level-1 reset: reset on B = true, then every level integrates. -/
noncomputable def msStepL1 {n : ℕ} (B : Bool) (ρ : ℝ) (lam G x : Fin (n + 1) → ℝ) :
    Fin (n + 1) → ℝ :=
  msLevelStep lam (if B then msResetL1 ρ G else G) x

/-- The integrators of Levels ℓ ≥ 2 evolve as if no event occurred. -/
theorem msStepL1_higher_indep {n : ℕ} (ρ : ℝ) (lam G x : Fin (n + 1) → ℝ) (i : Fin (n + 1))
    (hi : i ≠ 0) : msStepL1 true ρ lam G x i = msStepL1 false ρ lam G x i := by
  simp [msStepL1, msLevelStep, msResetL1, hi]

/-- The rejected alternative: a reset of every level multiplies the whole state by ρ per event. -/
noncomputable def msResetAll {n : ℕ} (ρ : ℝ) (G : Fin n → ℝ) : Fin n → ℝ := fun i => ρ * G i

/-- k events leave ρ^k of every stratum, whatever its time constant. -/
theorem msResetAll_iterate {n : ℕ} (ρ : ℝ) (k : ℕ) (G : Fin n → ℝ) :
    (msResetAll ρ)^[k] G = fun i => ρ ^ k * G i := by
  induction k generalizing G with
  | zero => funext i; simp
  | succ k ih =>
    rw [Function.iterate_succ_apply, ih]
    funext i
    simp only [msResetAll]
    ring

/-! ## EQ-KUR-2 -/

/-- Within-level Kuramoto rate ω + (K/N)·Σ_j sin(φ_j − φ_i). -/
noncomputable def kurRate {n : ℕ} (φ : Fin n → ℝ) (ω K : ℝ) (i : Fin n) : ℝ :=
  ω + K / n * ∑ j, Real.sin (φ j - φ i)

/-- A synchronized level drifts at its natural frequency: the coupling term vanishes. -/
theorem kurRate_synchronized {n : ℕ} (c ω K : ℝ) (i : Fin n) :
    kurRate (fun _ => c) ω K i = ω := by
  simp [kurRate]

/-! ## EQ-RES-1, EQ-RES-2 -/

/-- EQ-RES-1 with the reservoir input z = [zᵉ, zⁱ_eff] (F54: u is reserved for urgency). -/
noncomputable def resStep {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (x : Fin n → ℝ) (i : Fin n) : ℝ :=
  Real.tanh (∑ j, W i j * x j + ∑ k, Win i k * z k)

/-- The tanh reservoir state is bounded in (−1, 1) componentwise for any weights and input. -/
theorem resStep_abs_lt {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (x : Fin n → ℝ) (i : Fin n) : |resStep W Win z x i| < 1 :=
  Real.abs_tanh_lt_one _

/-- S_res = [W_outᵀx]₊. -/
noncomputable def resReadout {n : ℕ} (w x : Fin n → ℝ) : ℝ := max 0 (∑ i, w i * x i)

/-- Rectification keeps the reservoir from subtracting from S. -/
theorem resReadout_nonneg {n : ℕ} (w x : Fin n → ℝ) : 0 ≤ resReadout w x := le_max_left _ _

/-! ## EQ-LAND-1, EQ-BR-1, EQ-BR-2, EQ-BR-3 -/

/-- E_L = k_B·T·ln 2. -/
noncomputable def landauerE (kB T : ℝ) : ℝ := kB * T * Real.log 2

theorem landauerE_pos {kB T : ℝ} (hk : 0 < kB) (hT : 0 < T) : 0 < landauerE kB T := by
  unfold landauerE
  have := Real.log_pos (by norm_num : (1 : ℝ) < 2)
  positivity

/-- The registry value 2.97 × 10⁻²¹ J at 310 K holds within its relative tolerance 0.005. -/
theorem landauer_310K_within_tolerance :
    |landauerE 1.380649e-23 310 - 2.97e-21| ≤ 0.005 * 2.97e-21 := by
  unfold landauerE
  have h1 := Real.log_two_gt_d9
  have h2 := Real.log_two_lt_d9
  rw [abs_le]
  constructor <;> nlinarith

/-- KC-LANDAUER-287: 2.87 × 10⁻²¹ J is the 300 K value, below 2.88 × 10⁻²¹ J. -/
theorem landauer_300K_below : landauerE 1.380649e-23 300 < 2.88e-21 := by
  unfold landauerE
  have h2 := Real.log_two_lt_d9
  nlinarith

/-- e_bit = E_event/N_b. -/
noncomputable def energyPerBit (E Nb : ℝ) : ℝ := E / Nb

/-- κ = e_bit/|ΔG_ATP|, a molecule count per bit. -/
noncomputable def kappaATP (ebit dG : ℝ) : ℝ := ebit / |dG|

theorem kappaATP_nonneg {ebit : ℝ} (h : 0 ≤ ebit) (dG : ℝ) : 0 ≤ kappaATP ebit dG :=
  div_nonneg h (abs_nonneg dG)

theorem kappa_of_energy (E Nb dG : ℝ) : kappaATP (energyPerBit E Nb) dG = E / (Nb * |dG|) := by
  unfold kappaATP energyPerBit
  rw [div_div]

/-- R_L = E_event/(N_erase·E_L). -/
noncomputable def erasureRatio (E N EL : ℝ) : ℝ := E / (N * EL)

/-- R_L ≥ 1 exactly when the event energy meets the Landauer bound for N_erase erasures. -/
theorem erasureRatio_ge_one_iff {E N EL : ℝ} (hN : 0 < N) (hL : 0 < EL) :
    1 ≤ erasureRatio E N EL ↔ N * EL ≤ E := by
  unfold erasureRatio
  exact one_le_div (mul_pos hN hL)

/-! ## A2-E52 (F63): the registered OSF §1.5 threshold equation and EQ-ALLO-C1

The registration fits dθ/dt = −(θ − θ₀)/τ_θ + c_θ·C − Δ_info·V_info + γ_NE^θ·NE (OSF §1.5, p. 5).
Amendment 2 note A2-E52 maps it to EQ-ALLO-C1: (a) the cost term is the per-event increment that
v1.2 splits into δ_reset·B(t) and η_θ·c₂·B(t−1); (b) Δ_info·V_info is η_θ·V; (c) the additive NE
rate and the multiplicative read-out θ_eff = θ·(1 + γ_NE·g_NE) agree only at stationarity. -/

/-- OSF §1.5 (p. 5), the registered threshold rate: dθ/dt = −(θ − θ₀)/τ_θ + c_θ·C − Δ_info·V_info
    + γ_NE^θ·NE. -/
noncomputable def osfThetaRate (θ θ₀ τ cθ C Δ Vi γθ NE : ℝ) : ℝ :=
  -(θ - θ₀) / τ + cθ * C - Δ * Vi + γθ * NE

/-- A2-E52 (a, b), between events with NE off: with c_θ·C = η_θ·c₂·B(t−1) (the registered cost of
    the just-completed ignition; c₁ = c₃ = 0) and Δ_info·V_info = η_θ·V, the registered rate is
    the deterministic EQ-ALLO-C1 rate −(θ − θ₀)/τ + η_θ[C − V], C = EQ-COST-1, V = EQ-VAL-1. -/
theorem osfThetaRate_eq_allo (θ θ₀ τ η c2 Bp S a v1 v2 ze zi γθ : ℝ) :
    osfThetaRate θ θ₀ τ (η * c2) Bp η (valueV v1 v2 ze zi) γθ 0 =
      -(θ - θ₀) / τ + η * (costC 0 c2 0 S Bp a - valueV v1 v2 ze zi) := by
  unfold osfThetaRate costC
  ring

/-- Between events with a constant registered drive, `alloPath` solves the registered §1.5 rate. -/
theorem osfPath_hasDerivAt {θ₀ τ cθ C Δ Vi γθ NE θi : ℝ} (hτ : τ ≠ 0) (t : ℝ) :
    HasDerivAt (alloPath θ₀ τ (cθ * C - Δ * Vi + γθ * NE) θi)
      (osfThetaRate (alloPath θ₀ τ (cθ * C - Δ * Vi + γθ * NE) θi t) θ₀ τ cθ C Δ Vi γθ NE) t := by
  have h := alloPath_hasDerivAt (θ₀ := θ₀) (D := cθ * C - Δ * Vi + γθ * NE) (θi := θi) hτ t
  refine h.congr_deriv ?_
  unfold osfThetaRate
  ring

/-- The registered rate vanishes exactly at θ* = θ₀ + τ_θ·(c_θ·C − Δ_info·V_info + γ_NE^θ·NE). -/
theorem osfThetaRate_eq_zero_iff {θ θ₀ τ cθ C Δ Vi γθ NE : ℝ} (hτ : τ ≠ 0) :
    osfThetaRate θ θ₀ τ cθ C Δ Vi γθ NE = 0 ↔ θ = θ₀ + τ * (cθ * C - Δ * Vi + γθ * NE) := by
  have e : osfThetaRate θ θ₀ τ cθ C Δ Vi γθ NE =
      (θ₀ + τ * (cθ * C - Δ * Vi + γθ * NE) - θ) / τ := by
    unfold osfThetaRate
    field_simp
    ring
  rw [e, div_eq_zero_iff, sub_eq_zero]
  constructor
  · rintro (h | h)
    · exact h.symm
    · exact absurd h hτ
  · intro h
    exact Or.inl h.symm

/-- For τ > 0 the threshold path under a constant drive converges to θ₀ + τ·D: the stationary
    threshold that A2-E52 (c) compares ("NE constant over many τ_θ"). -/
theorem alloPath_tendsto {θ₀ τ D θi : ℝ} (hτ : 0 < τ) :
    Filter.Tendsto (alloPath θ₀ τ D θi) Filter.atTop (nhds (θ₀ + τ * D)) := by
  have h1 : Filter.Tendsto (fun t : ℝ => t / τ) Filter.atTop Filter.atTop :=
    Filter.tendsto_id.atTop_div_const hτ
  have h2 : Filter.Tendsto (fun t : ℝ => Real.exp (-(t / τ))) Filter.atTop (nhds 0) :=
    Real.tendsto_exp_neg_atTop_nhds_zero.comp h1
  have h3 := (h2.const_mul (θi - (θ₀ + τ * D))).const_add (θ₀ + τ * D)
  have hf : alloPath θ₀ τ D θi =
      fun x => θ₀ + τ * D + (θi - (θ₀ + τ * D)) * Real.exp (-(x / τ)) := by
    funext x
    rfl
  rw [hf]
  simpa using h3

/-- A2-E52 (c): with NE held constant, the additive rate γ_NE^θ·NE moves the stationary threshold
    by exactly τ_θ·γ_NE^θ·NE. -/
theorem osf_ne_stationary_shift (θ₀ τ D γθ NE : ℝ) :
    (θ₀ + τ * (D + γθ * NE)) - (θ₀ + τ * D) = τ * (γθ * NE) := by
  ring

/-- A2-E52 (c): the registered stationary threshold equals the v1.2 read-out θ*·(1 + γ_NE·g_NE) of
    the NE-free stationary threshold θ* (EQ-NE-1 clamp applied, EQ-THEFF-1) exactly when
    τ_θ·γ_NE^θ·NE = θ*·γ_NE·g_NE. -/
theorem osf_ne_stationary_agree_iff (θ₀ τ D γθ NE γ g : ℝ) :
    θ₀ + τ * (D + γθ * NE) = (θ₀ + τ * D) * (1 + γ * neClamp γ g) ↔
      τ * (γθ * NE) = (θ₀ + τ * D) * (γ * neClamp γ g) := by
  constructor <;> intro h <;> linear_combination h

/-- Start at the NE-free stationary threshold θ* and switch on an additive rate k: the registered
    path stays short of θ* + τ·k by exactly τ·k·e^{−t/τ}. -/
theorem osf_ne_transient_gap (θ₀ τ D k t : ℝ) :
    (θ₀ + τ * D) + τ * k - alloPath θ₀ τ (D + k) (θ₀ + τ * D) t =
      τ * k * Real.exp (-(t / τ)) := by
  unfold alloPath
  ring

/-- A2-E52 (c), "the two forms are not equal": even when their stationary values agree, the
    registered threshold differs from the v1.2 read-out θ*·(1 + γ_NE·g_NE) at every time t
    whenever τ_θ·k ≠ 0; they agree only in the limit (`alloPath_tendsto`). -/
theorem osf_ne_transient_ne {θ₀ τ D k γ g : ℝ} (hk : τ * k ≠ 0)
    (hagree : τ * k = (θ₀ + τ * D) * (γ * neClamp γ g)) (t : ℝ) :
    alloPath θ₀ τ (D + k) (θ₀ + τ * D) t ≠ (θ₀ + τ * D) * (1 + γ * neClamp γ g) := by
  intro h
  have gap := osf_ne_transient_gap θ₀ τ D k t
  rw [h] at gap
  have hz : τ * k * Real.exp (-(t / τ)) = 0 := by linear_combination -gap + hagree
  rcases mul_eq_zero.1 hz with h0 | h0
  · exact hk h0
  · exact (Real.exp_pos _).ne' h0

/-- An ignition at step 0 enters the v1.2 core twice: δ_reset·B(0) in step 0 (EQ-RESET-1) and
    η_θ·c₂·B(0) in step 1, through the cost of the previous step's ignition (EQ-COST-1); two
    exact-decay steps with the floor inactive. -/
theorem allostatic_two_step_event (θ θ₀ η C₀ V₀ c1 c2 c3 S₁ a₁ V₁ δ dt τ : ℝ) :
    decayStep (allostaticStep (decayStep (allostaticStep θ η C₀ V₀ δ 1) θ₀ dt τ) η
        (costC c1 c2 c3 S₁ 1 a₁) V₁ δ 0) θ₀ dt τ =
      decayStep (decayStep (θ + η * (C₀ - V₀) + δ) θ₀ dt τ +
        η * (c1 * S₁ + c3 * a₁ - V₁) + η * c2) θ₀ dt τ := by
  unfold allostaticStep costC decayStep
  ring

/-- A2-E52 (a), one increment one step apart: with q = e^{−dt/τ} the two-step threshold is θ₀ +
    q²(θ − θ₀ + a₀) + q·a₁ + q·(q·δ + w), where a₀ and a₁ collect the event-independent terms and
    w = η_θ·c₂; the event acts only through q·δ + w. -/
theorem reset_cost_two_step (θ θ₀ a₀ a₁ δ w dt τ : ℝ) :
    decayStep (decayStep (θ + a₀ + δ) θ₀ dt τ + a₁ + w) θ₀ dt τ =
      θ₀ + Real.exp (-(dt / τ)) ^ 2 * (θ - θ₀ + a₀) + Real.exp (-(dt / τ)) * a₁ +
        Real.exp (-(dt / τ)) * (Real.exp (-(dt / τ)) * δ + w) := by
  unfold decayStep
  ring

/-- Two (δ_reset, η_θ·c₂) pairs with the same q·δ + w give the same threshold from step 2 on; they
    differ only at step 1, by q·(δ − δ′). The statistical non-identifiability is RD-C2-RESET
    (A2.5). -/
theorem reset_cost_two_step_eq {θ θ₀ a₀ a₁ δ δ' w w' dt τ : ℝ}
    (h : Real.exp (-(dt / τ)) * δ + w = Real.exp (-(dt / τ)) * δ' + w') :
    decayStep (decayStep (θ + a₀ + δ) θ₀ dt τ + a₁ + w) θ₀ dt τ =
      decayStep (decayStep (θ + a₀ + δ') θ₀ dt τ + a₁ + w') θ₀ dt τ := by
  rw [reset_cost_two_step, reset_cost_two_step, h]

/-- The registered form carries the same event as one increment c_θ in step 1 and nothing in step
    0 (Cₜ is a rate, OSF p. 6: with one event in the step, Δt·c_θ·Cₜ = c_θ per event). Its step-2
    threshold equals the v1.2 one exactly when c_θ = q·δ_reset + η_θ·c₂. -/
theorem osf_cost_matches_v12_iff {θ θ₀ a₀ a₁ δ w cθ dt τ : ℝ} :
    decayStep (decayStep (θ + a₀) θ₀ dt τ + a₁ + cθ) θ₀ dt τ =
        decayStep (decayStep (θ + a₀ + δ) θ₀ dt τ + a₁ + w) θ₀ dt τ ↔
      cθ = Real.exp (-(dt / τ)) * δ + w := by
  have hq : Real.exp (-(dt / τ)) ≠ 0 := (Real.exp_pos _).ne'
  have hl : decayStep (decayStep (θ + a₀) θ₀ dt τ + a₁ + cθ) θ₀ dt τ =
      θ₀ + Real.exp (-(dt / τ)) ^ 2 * (θ - θ₀ + a₀) + Real.exp (-(dt / τ)) * a₁ +
        Real.exp (-(dt / τ)) * cθ := by
    unfold decayStep
    ring
  rw [hl, reset_cost_two_step]
  constructor
  · intro h
    have h' : Real.exp (-(dt / τ)) * cθ =
        Real.exp (-(dt / τ)) * (Real.exp (-(dt / τ)) * δ + w) := by
      linear_combination h
    exact mul_left_cancel₀ hq h'
  · intro h
    rw [h]

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.predError_self' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.predError_self

/-- info: 'Apgi.predError_antisymm' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.predError_antisymm

/-- info: 'Apgi.standardize_at_mean' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.standardize_at_mean

/-- info: 'Apgi.standardize_odd' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.standardize_odd

/-- info: 'Apgi.standardize_monotone' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.standardize_monotone

/-- info: 'Apgi.emaAlpha_mem_Ioo' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.emaAlpha_mem_Ioo

/-- info: 'Apgi.emaMean_mem_Icc' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.emaMean_mem_Icc

/-- info: 'Apgi.emaVar_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.emaVar_nonneg

/-- info: 'Apgi.emaVar_at_mean' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.emaVar_at_mean

/-- info: 'Apgi.precRel_self' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.precRel_self

/-- info: 'Apgi.precRel_mem_Icc' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.precRel_mem_Icc

/-- info: 'Apgi.floor_le_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.floor_le_iff

/-- info: 'Apgi.floor_le_one_percent_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.floor_le_one_percent_iff

/-- info: 'Apgi.opV12_floor_le_one_percent' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.opV12_floor_le_one_percent

/-- info: 'Apgi.opV12_baseline_hazard_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.opV12_baseline_hazard_le

/-- info: 'Apgi.euler_step_mem_Icc_of_stepRule' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.euler_step_mem_Icc_of_stepRule

/-- info: 'Apgi.alloPath_hasDerivAt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.alloPath_hasDerivAt

/-- info: 'Apgi.alloReduced_hasDerivAt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.alloReduced_hasDerivAt

/-- info: 'Apgi.anticipated_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.anticipated_zero

/-- info: 'Apgi.valueV_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.valueV_nonneg

/-- info: 'Apgi.costC_monotone_ignition' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.costC_monotone_ignition

/-- info: 'Apgi.thresholdStep_antitone_value' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.thresholdStep_antitone_value

/-- info: 'Apgi.precOdeRate_strictAnti' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.precOdeRate_strictAnti

/-- info: 'Apgi.precOdeRate_pure_decay' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.precOdeRate_pure_decay

/-- info: 'Apgi.osfPrecRate_decompose' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osfPrecRate_decompose

/-- info: 'Apgi.osfPrecRate_eq_precOdeRate_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osfPrecRate_eq_precOdeRate_iff

/-- info: 'Apgi.osfPrecRate_strictAnti' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osfPrecRate_strictAnti

/-- info: 'Apgi.osfPrecRate_equilibrium' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osfPrecRate_equilibrium

/-- info: 'Apgi.osfPrecEq_between' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osfPrecEq_between

/-- info: 'Apgi.msDrive_sign_symmetric' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msDrive_sign_symmetric

/-- info: 'Apgi.msDrive_gate_one' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msDrive_gate_one

/-- info: 'Apgi.msDrive_gate_monotone' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msDrive_gate_monotone

/-- info: 'Apgi.kurRate_synchronized' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.kurRate_synchronized

/-- info: 'Apgi.resStep_abs_lt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_abs_lt

/-- info: 'Apgi.resReadout_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resReadout_nonneg

/-- info: 'Apgi.landauerE_pos' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.landauerE_pos

/-- info: 'Apgi.landauer_310K_within_tolerance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.landauer_310K_within_tolerance

/-- info: 'Apgi.landauer_300K_below' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.landauer_300K_below

/-- info: 'Apgi.kappaATP_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.kappaATP_nonneg

/-- info: 'Apgi.kappa_of_energy' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.kappa_of_energy

/-- info: 'Apgi.erasureRatio_ge_one_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.erasureRatio_ge_one_iff

/-- info: 'Apgi.msLevelStep_agg_of_common_rate' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msLevelStep_agg_of_common_rate

/-- info: 'Apgi.msLevelStep_ne_singleLeak' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msLevelStep_ne_singleLeak

/-- info: 'Apgi.msLevelInput_off' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msLevelInput_off

/-- info: 'Apgi.msLevelInput_on' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msLevelInput_on

/-- info: 'Apgi.msLevelStep_fixed' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msLevelStep_fixed

/-- info: 'Apgi.ms_stationary_agree' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.ms_stationary_agree

/-- info: 'Apgi.ms_stationary_agree_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.ms_stationary_agree_iff

/-- info: 'Apgi.msResetL1_higher' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msResetL1_higher

/-- info: 'Apgi.msAgg_resetL1' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msAgg_resetL1

/-- info: 'Apgi.msStepL1_higher_indep' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msStepL1_higher_indep

/-- info: 'Apgi.msResetAll_iterate' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msResetAll_iterate

/-- info: 'Apgi.osfThetaRate_eq_allo' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osfThetaRate_eq_allo

/-- info: 'Apgi.osfPath_hasDerivAt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osfPath_hasDerivAt

/-- info: 'Apgi.osfThetaRate_eq_zero_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osfThetaRate_eq_zero_iff

/-- info: 'Apgi.alloPath_tendsto' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.alloPath_tendsto

/-- info: 'Apgi.osf_ne_stationary_shift' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osf_ne_stationary_shift

/-- info: 'Apgi.osf_ne_stationary_agree_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osf_ne_stationary_agree_iff

/-- info: 'Apgi.osf_ne_transient_gap' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osf_ne_transient_gap

/-- info: 'Apgi.osf_ne_transient_ne' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osf_ne_transient_ne

/-- info: 'Apgi.allostatic_two_step_event' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.allostatic_two_step_event

/-- info: 'Apgi.reset_cost_two_step' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reset_cost_two_step

/-- info: 'Apgi.reset_cost_two_step_eq' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reset_cost_two_step_eq

/-- info: 'Apgi.osf_cost_matches_v12_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.osf_cost_matches_v12_iff
