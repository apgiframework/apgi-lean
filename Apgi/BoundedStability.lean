module

public import Apgi.Stability
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
public import Mathlib.Analysis.Calculus.MeanValue
public import Mathlib.Topology.MetricSpace.Contracting

/-!
# Conditional bounded-input stability of the computational core (CL-26 decomposition)

This module proves the parts of the stability question that the SSOT equations already
determine, and states every assumption the proofs use. It does **not** prove the §12.5
Lyapunov conjecture (CL-26): that needs a closed-loop equation the SSOT does not contain.

What is proved here:

* **A reusable recurrence** (`bounded_forcing_recurrence`): vₜ₊₁ ≤ q·vₜ + b with 0 ≤ q < 1
  gives vₜ ≤ qᵗ·v₀ + b·(1 − qᵗ)/(1 − q), hence a uniform bound max(v₀, b/(1 − q))
  (`bounded_forcing_le_max`) and the ε-form of lim sup vₜ ≤ b/(1 − q)
  (`bounded_forcing_eventually`). This is the discrete input-to-state template used below.
* **Reservoir (EQ-RES-1/2).** tanh is 1-Lipschitz (`abs_tanh_sub_le`); under the row-sum
  condition maxᵢ Σⱼ|Wᵢⱼ| ≤ q the step is q-Lipschitz in the sup norm (`resStep_lipschitz`), a
  Mathlib `ContractingWith` map when q < 1 (`resStep_contraction`), and two trajectories
  driven by the same input sequence approach each other as qᵗ (`resStep_initial_state_decay`,
  `resTraj_echo_state`). The rectified read-out satisfies 0 ≤ S_res ≤ Σᵢ|wᵢ|
  (`resReadout_bounded`). The row-sum condition is *sufficient* for the echo-state property of
  this map; it is stronger than spectral-radius criteria and is not checked here against any
  fitted W.
* **Multi-scale integrators (EQ-MS-3, EQ-RESET-2).** Each level preserves its admissible
  interval (`msLevelStep_preserves_bounds`); the Level-1 reset preserves the box when
  0 ≤ ρ ≤ 1 and the Level-1 interval contains 0 (`msReset_preserves_bounds`); all five
  integrators stay in their boxes along every input and event sequence
  (`msAllLevels_invariant`); the weighted read-out obeys |S_ms| ≤ Σ_ℓ|c_ℓ|·M_ℓ
  (`msAgg_bounded`).
* **Threshold and refractory state (EQ-ALLO-1, EQ-REF-1).** With bounded allostatic forcing
  |η(C − V) + δB| ≤ M and θ_floor ≤ θ₀, |θₜ₊₁ − θ₀| ≤ q|θₜ − θ₀| + qM with q = e^{−Δt/τ_θ}
  (`thresholdStep_bounded`), hence an explicit bound along every forcing sequence
  (`thresholdTraj_bounded`). The refractory term stays in [0, R] under binary events
  (`refractoryStep_bounded`, `refractoryTraj_le`).
* **Core and pipeline invariants.** A product of closed bounded intervals K for (S, θ, r) is
  preserved by `coreStep` for both event values (`coreStep_preserves_compact_invariant`,
  `coreBox_isCompact`), and the full 15-step pipeline keeps (S, θ, r), both predictions and
  all earlier `PipeInv` components in their bounds for every draw sequence, under bounded
  observations and a bounded reference mean (`pipeline_bounded_input_stability`); the
  threshold then satisfies the ultimate bound q·M/(1 − q) (`pipeline_theta_eventually`).

What is NOT proved (stays open, see CL-26): full nonlinear closed-loop stability, stochastic
stability with unbounded noise, and stability of the coupled L0–L4 hierarchy. Every theorem
here is conditional on the parameter, input and estimator bounds it states.
-/

@[expose] public section

namespace Apgi

open Filter Topology

/-! ## Step 1: the reusable bounded-forcing recurrence -/

/-- vₜ₊₁ ≤ q·vₜ + b with 0 ≤ q < 1 gives vₜ ≤ qᵗ·v₀ + b·(1 − qᵗ)/(1 − q) for every t. -/
theorem bounded_forcing_recurrence {v : ℕ → ℝ} {q b : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1)
    (h : ∀ t, v (t + 1) ≤ q * v t + b) (t : ℕ) :
    v t ≤ q ^ t * v 0 + b * (1 - q ^ t) / (1 - q) := by
  induction t with
  | zero => simp
  | succ t ih =>
    have h1 : (1 - q) ≠ 0 := by linarith
    have h2 := mul_le_mul_of_nonneg_left ih hq0
    have e : q * (q ^ t * v 0 + b * (1 - q ^ t) / (1 - q)) + b =
        q ^ (t + 1) * v 0 + b * (1 - q ^ (t + 1)) / (1 - q) := by
      field_simp
      ring
    linarith [h t]

/-- The closed form is a convex combination of v₀ and b/(1 − q), so vₜ ≤ max(v₀, b/(1 − q)). -/
theorem bounded_forcing_le_max {v : ℕ → ℝ} {q b : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1)
    (h : ∀ t, v (t + 1) ≤ q * v t + b) (t : ℕ) : v t ≤ max (v 0) (b / (1 - q)) := by
  have hc := bounded_forcing_recurrence hq0 hq1 h t
  have hw0 : 0 ≤ q ^ t := pow_nonneg hq0 t
  have hw1 : q ^ t ≤ 1 := pow_le_one₀ hq0 hq1.le
  have h1 : (1 - q) ≠ 0 := by linarith
  have e : q ^ t * v 0 + b * (1 - q ^ t) / (1 - q) =
      q ^ t * v 0 + (1 - q ^ t) * (b / (1 - q)) := by
    field_simp
  rw [e] at hc
  have ha := mul_le_mul_of_nonneg_left (le_max_left (v 0) (b / (1 - q))) hw0
  have hb := mul_le_mul_of_nonneg_left (le_max_right (v 0) (b / (1 - q))) (sub_nonneg.2 hw1)
  nlinarith

/-- The ε-form of lim sup vₜ ≤ b/(1 − q): for every ε > 0, eventually vₜ ≤ b/(1 − q) + ε.
    (Stated this way because v need not be bounded below, which `Filter.limsup` on ℝ needs.) -/
theorem bounded_forcing_eventually {v : ℕ → ℝ} {q b : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1)
    (h : ∀ t, v (t + 1) ≤ q * v t + b) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ t in atTop, v t ≤ b / (1 - q) + ε := by
  have h1 : (1 - q) ≠ 0 := by linarith
  have ht : Tendsto (fun t : ℕ => q ^ t * (v 0 - b / (1 - q))) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hq0 hq1).mul_const (v 0 - b / (1 - q))
  filter_upwards [ht.eventually_lt_const hε] with t hlt
  have hc := bounded_forcing_recurrence hq0 hq1 h t
  have e : q ^ t * v 0 + b * (1 - q ^ t) / (1 - q) =
      b / (1 - q) + q ^ t * (v 0 - b / (1 - q)) := by
    field_simp
    ring
  linarith

/-! ## Liquid-state reservoir (EQ-RES-1, EQ-RES-2) -/

/-- d/dx tanh x = 1/cosh² x (from the quotient rule for sinh/cosh). -/
theorem tanh_hasDerivAt (x : ℝ) : HasDerivAt Real.tanh (1 / Real.cosh x ^ 2) x := by
  have hc : Real.cosh x ≠ 0 := (Real.cosh_pos x).ne'
  have h := (Real.hasDerivAt_sinh x).div (Real.hasDerivAt_cosh x) hc
  have e : (Real.sinh / Real.cosh) = Real.tanh := by
    funext y
    rw [Pi.div_apply, Real.tanh_eq_sinh_div_cosh]
  rw [e] at h
  convert h using 1
  have := Real.cosh_sq_sub_sinh_sq x
  field_simp
  nlinarith [this]

/-- tanh is 1-Lipschitz: |tanh a − tanh b| ≤ |a − b| (its derivative 1/cosh² lies in (0, 1]). -/
theorem abs_tanh_sub_le (a b : ℝ) : |Real.tanh a - Real.tanh b| ≤ |a - b| := by
  have h := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le (f := Real.tanh)
    (f' := fun x => 1 / Real.cosh x ^ 2) (C := 1) (s := Set.univ)
    (fun x _ => (tanh_hasDerivAt x).hasDerivWithinAt)
    (fun x _ => by
      rw [Real.norm_eq_abs, abs_of_pos (by positivity), div_le_one (by positivity)]
      nlinarith [Real.one_le_cosh x])
    convex_univ (Set.mem_univ b) (Set.mem_univ a)
  simpa [Real.norm_eq_abs] using h

/-- Lipschitz bound of the reservoir step in the sup norm: if every row of W has
    Σⱼ|Wᵢⱼ| ≤ q (i.e. maxᵢ Σⱼ|Wᵢⱼ| ≤ q), then for the same input z,
    ‖x⁺ − y⁺‖_∞ ≤ q·‖x − y‖_∞. The input weights and the input cancel. -/
theorem resStep_lipschitz {n m : ℕ} {W : Fin n → Fin n → ℝ} {q : ℝ} (hq : 0 ≤ q)
    (hW : ∀ i, ∑ j, |W i j| ≤ q) (Win : Fin n → Fin m → ℝ) (z : Fin m → ℝ)
    (x y : Fin n → ℝ) : ‖resStep W Win z x - resStep W Win z y‖ ≤ q * ‖x - y‖ := by
  refine (pi_norm_le_iff_of_nonneg (mul_nonneg hq (norm_nonneg _))).2 (fun i => ?_)
  rw [Pi.sub_apply, Real.norm_eq_abs]
  unfold resStep
  refine le_trans (abs_tanh_sub_le _ _) ?_
  have e : (∑ j, W i j * x j + ∑ k, Win i k * z k) - (∑ j, W i j * y j + ∑ k, Win i k * z k) =
      ∑ j, W i j * (x j - y j) := by
    rw [add_sub_add_right_eq_sub, ← Finset.sum_sub_distrib]
    simp [mul_sub]
  rw [e]
  have hxy : ∀ j, |x j - y j| ≤ ‖x - y‖ := fun j => by
    have := norm_le_pi_norm (x - y) j
    rwa [Pi.sub_apply, Real.norm_eq_abs] at this
  calc |∑ j, W i j * (x j - y j)| ≤ ∑ j, |W i j * (x j - y j)| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j, |W i j| * ‖x - y‖ := Finset.sum_le_sum (fun j _ => by
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (hxy j) (abs_nonneg _))
    _ = (∑ j, |W i j|) * ‖x - y‖ := by rw [Finset.sum_mul]
    _ ≤ q * ‖x - y‖ := mul_le_mul_of_nonneg_right (hW i) (norm_nonneg _)

/-- With q < 1 the reservoir step is a contraction of (ℝⁿ, ‖·‖_∞) for every fixed input
    (Mathlib's `ContractingWith`). -/
theorem resStep_contraction {n m : ℕ} {W : Fin n → Fin n → ℝ} {q : ℝ} (hq0 : 0 ≤ q)
    (hq1 : q < 1) (hW : ∀ i, ∑ j, |W i j| ≤ q) (Win : Fin n → Fin m → ℝ) (z : Fin m → ℝ) :
    ContractingWith ⟨q, hq0⟩ (resStep W Win z) := by
  refine ⟨?_, LipschitzWith.of_dist_le_mul fun x y => ?_⟩
  · exact hq1
  · rw [dist_eq_norm, dist_eq_norm]
    exact resStep_lipschitz hq0 hW Win z x y

/-- Under a constant input the contracting reservoir has exactly one fixed point
    (Banach, via `ContractingWith.fixedPoint`). -/
theorem resStep_unique_fixedPoint {n m : ℕ} {W : Fin n → Fin n → ℝ} {q : ℝ} (hq0 : 0 ≤ q)
    (hq1 : q < 1) (hW : ∀ i, ∑ j, |W i j| ≤ q) (Win : Fin n → Fin m → ℝ) (z : Fin m → ℝ) :
    ∃! x, resStep W Win z x = x :=
  let hc := resStep_contraction hq0 hq1 hW Win z
  ⟨ContractingWith.fixedPoint _ hc, ContractingWith.fixedPoint_isFixedPt hc,
    fun _ hy => ContractingWith.fixedPoint_unique hc hy⟩

/-- A reservoir trajectory under an input sequence z₀, z₁, … from the initial state x₀. -/
noncomputable def resTraj {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : ℕ → Fin m → ℝ) (x₀ : Fin n → ℝ) : ℕ → Fin n → ℝ
  | 0 => x₀
  | t + 1 => resStep W Win (z t) (resTraj W Win z x₀ t)

/-- Exponential forgetting of the initial state: two trajectories driven by the same input
    sequence satisfy ‖xₜ − yₜ‖_∞ ≤ qᵗ·‖x₀ − y₀‖_∞. -/
theorem resStep_initial_state_decay {n m : ℕ} {W : Fin n → Fin n → ℝ} {q : ℝ} (hq : 0 ≤ q)
    (hW : ∀ i, ∑ j, |W i j| ≤ q) (Win : Fin n → Fin m → ℝ) (z : ℕ → Fin m → ℝ)
    (x₀ y₀ : Fin n → ℝ) (t : ℕ) :
    ‖resTraj W Win z x₀ t - resTraj W Win z y₀ t‖ ≤ q ^ t * ‖x₀ - y₀‖ := by
  induction t with
  | zero => simp [resTraj]
  | succ t ih =>
    calc ‖resTraj W Win z x₀ (t + 1) - resTraj W Win z y₀ (t + 1)‖
        ≤ q * ‖resTraj W Win z x₀ t - resTraj W Win z y₀ t‖ :=
          resStep_lipschitz hq hW Win (z t) _ _
      _ ≤ q * (q ^ t * ‖x₀ - y₀‖) := mul_le_mul_of_nonneg_left ih hq
      _ = q ^ (t + 1) * ‖x₀ - y₀‖ := by ring

/-- Echo-state property of the formalized reservoir under the sufficient condition q < 1:
    the distance between any two trajectories with the same input tends to 0. -/
theorem resTraj_echo_state {n m : ℕ} {W : Fin n → Fin n → ℝ} {q : ℝ} (hq0 : 0 ≤ q)
    (hq1 : q < 1) (hW : ∀ i, ∑ j, |W i j| ≤ q) (Win : Fin n → Fin m → ℝ)
    (z : ℕ → Fin m → ℝ) (x₀ y₀ : Fin n → ℝ) :
    Tendsto (fun t => ‖resTraj W Win z x₀ t - resTraj W Win z y₀ t‖) atTop (𝓝 0) := by
  have h : Tendsto (fun t : ℕ => q ^ t * ‖x₀ - y₀‖) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hq0 hq1).mul_const ‖x₀ - y₀‖
  exact squeeze_zero (fun _ => norm_nonneg _)
    (resStep_initial_state_decay hq0 hW Win z x₀ y₀) h

/-- EQ-RES-2: for a state in [−1, 1]ⁿ the rectified read-out satisfies 0 ≤ S_res ≤ Σᵢ|wᵢ|. -/
theorem resReadout_bounded {n : ℕ} (w x : Fin n → ℝ) (hx : ∀ i, |x i| ≤ 1) :
    0 ≤ resReadout w x ∧ resReadout w x ≤ ∑ i, |w i| := by
  refine ⟨resReadout_nonneg w x, max_le (Finset.sum_nonneg fun i _ => abs_nonneg _) ?_⟩
  calc ∑ i, w i * x i ≤ ∑ i, |w i * x i| := Finset.sum_le_sum fun i _ => le_abs_self _
    _ ≤ ∑ i, |w i| := Finset.sum_le_sum fun i _ => by
        rw [abs_mul]
        exact mul_le_of_le_one_right (abs_nonneg _) (hx i)

/-- After any reservoir step the read-out bound holds unconditionally (tanh keeps |xᵢ| < 1). -/
theorem resReadout_step_bounded {n m : ℕ} (w : Fin n → ℝ) (W : Fin n → Fin n → ℝ)
    (Win : Fin n → Fin m → ℝ) (z : Fin m → ℝ) (x : Fin n → ℝ) :
    0 ≤ resReadout w (resStep W Win z x) ∧ resReadout w (resStep W Win z x) ≤ ∑ i, |w i| :=
  resReadout_bounded w _ fun i => (resStep_abs_lt W Win z x i).le

/-! ## Multi-scale L0–L4 integrators (EQ-MS-3, EQ-RESET-2) -/

/-- Every level state lies in its admissible interval [a_ℓ, b_ℓ]. -/
def MsBox {n : ℕ} (a b G : Fin n → ℝ) : Prop := ∀ i, G i ∈ Set.Icc (a i) (b i)

/-- One level preserves its interval: 0 ≤ λ_ℓ ≤ 1 and G_ℓ, u_ℓ ∈ [a_ℓ, b_ℓ] give
    (1 − λ_ℓ)G_ℓ + λ_ℓu_ℓ ∈ [a_ℓ, b_ℓ] (a convex combination). -/
theorem msLevelStep_preserves_bounds {n : ℕ} {lam G x a b : Fin n → ℝ} (i : Fin n)
    (hl : lam i ∈ Set.Icc (0 : ℝ) 1) (hG : G i ∈ Set.Icc (a i) (b i))
    (hx : x i ∈ Set.Icc (a i) (b i)) : msLevelStep lam G x i ∈ Set.Icc (a i) (b i) := by
  have e : msLevelStep lam G x i = G i + lam i * (x i - G i) := by
    simp only [msLevelStep, leakStep]
    ring
  rw [e]
  exact convex_update_mem_Icc hG hx hl.1 hl.2

/-- The Level-1 reset G₁ ← ρG₁ preserves the box when 0 ≤ ρ ≤ 1 and a₁ ≤ 0 ≤ b₁; the other
    levels are untouched. -/
theorem msReset_preserves_bounds {n : ℕ} {ρ : ℝ} {a b G : Fin (n + 1) → ℝ}
    (hρ : ρ ∈ Set.Icc (0 : ℝ) 1) (h0 : (0 : ℝ) ∈ Set.Icc (a 0) (b 0)) (hG : MsBox a b G) :
    MsBox a b (msResetL1 ρ G) := by
  intro i
  by_cases hi : i = 0
  · subst hi
    have e : msResetL1 ρ G 0 = 0 + ρ * (G 0 - 0) := by simp [msResetL1]
    rw [e]
    exact convex_update_mem_Icc h0 (hG 0) hρ.1 hρ.2
  · rw [msResetL1_higher ρ G i hi]
    exact hG i

/-- One multi-scale step (optional Level-1 reset, then every level integrates) preserves the
    box for both event values. -/
theorem msStepL1_preserves_bounds {n : ℕ} {B : Bool} {ρ : ℝ} {lam G x a b : Fin (n + 1) → ℝ}
    (hρ : ρ ∈ Set.Icc (0 : ℝ) 1) (h0 : (0 : ℝ) ∈ Set.Icc (a 0) (b 0))
    (hl : ∀ i, lam i ∈ Set.Icc (0 : ℝ) 1) (hG : MsBox a b G) (hx : MsBox a b x) :
    MsBox a b (msStepL1 B ρ lam G x) := by
  have hR : MsBox a b (if B then msResetL1 ρ G else G) := by
    cases B
    · exact hG
    · exact msReset_preserves_bounds hρ h0 hG
  intro i
  exact msLevelStep_preserves_bounds i (hl i) (hR i) (hx i)

/-- A multi-scale trajectory under level inputs x and an event sequence B. -/
noncomputable def msTraj {n : ℕ} (B : ℕ → Bool) (ρ : ℝ) (lam : Fin (n + 1) → ℝ)
    (x : ℕ → Fin (n + 1) → ℝ) (G₀ : Fin (n + 1) → ℝ) : ℕ → Fin (n + 1) → ℝ
  | 0 => G₀
  | t + 1 => msStepL1 (B t) ρ lam (msTraj B ρ lam x G₀ t) (x t)

/-- Any number of levels: the box is invariant along every admissible input and event sequence. -/
theorem msTraj_invariant {n : ℕ} {B : ℕ → Bool} {ρ : ℝ} {lam a b : Fin (n + 1) → ℝ}
    {x : ℕ → Fin (n + 1) → ℝ} {G₀ : Fin (n + 1) → ℝ} (hρ : ρ ∈ Set.Icc (0 : ℝ) 1)
    (h0 : (0 : ℝ) ∈ Set.Icc (a 0) (b 0)) (hl : ∀ i, lam i ∈ Set.Icc (0 : ℝ) 1)
    (hG₀ : MsBox a b G₀) (hx : ∀ t, MsBox a b (x t)) : ∀ t, MsBox a b (msTraj B ρ lam x G₀ t)
  | 0 => hG₀
  | t + 1 => msStepL1_preserves_bounds hρ h0 hl (msTraj_invariant hρ h0 hl hG₀ hx t) (hx t)

/-- Five integrators (indices 0–4, one per stratum of the L0–L4 model; index 0 is the one the
    ignition reset acts on, as in `msResetL1`) jointly stay in their respective intervals along
    every admissible input and ignition sequence. `msTraj_invariant` holds for any level count. -/
theorem msAllLevels_invariant {B : ℕ → Bool} {ρ : ℝ} {lam a b : Fin 5 → ℝ}
    {x : ℕ → Fin 5 → ℝ} {G₀ : Fin 5 → ℝ} (hρ : ρ ∈ Set.Icc (0 : ℝ) 1)
    (h0 : (0 : ℝ) ∈ Set.Icc (a 0) (b 0)) (hl : ∀ i, lam i ∈ Set.Icc (0 : ℝ) 1)
    (hG₀ : MsBox a b G₀) (hx : ∀ t, MsBox a b (x t)) (t : ℕ) (i : Fin 5) :
    msTraj B ρ lam x G₀ t i ∈ Set.Icc (a i) (b i) :=
  msTraj_invariant hρ h0 hl hG₀ hx t i

/-- |S_ms| = |Σ_ℓ c_ℓ G_ℓ| ≤ Σ_ℓ |c_ℓ|·M_ℓ whenever |G_ℓ| ≤ M_ℓ. -/
theorem msAgg_bounded {n : ℕ} (c G M : Fin n → ℝ) (hG : ∀ i, |G i| ≤ M i) :
    |msAgg c G| ≤ ∑ i, |c i| * M i := by
  unfold msAgg
  calc |∑ i, c i * G i| ≤ ∑ i, |c i * G i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, |c i| * M i := Finset.sum_le_sum fun i _ => by
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (hG i) (abs_nonneg _)

/-- On a box the level bound is M_ℓ = max(|a_ℓ|, |b_ℓ|). -/
theorem msAgg_box_bounded {n : ℕ} {a b G : Fin n → ℝ} (c : Fin n → ℝ) (hG : MsBox a b G) :
    |msAgg c G| ≤ ∑ i, |c i| * max |a i| |b i| :=
  msAgg_bounded c G _ fun i => abs_le_max_abs_abs (hG i).1 (hG i).2

/-! ## Step 3: threshold boundedness (EQ-ALLO-1) -/

/-- With |η(C − V) + δB| ≤ M and θ_floor ≤ θ₀:
    |θₜ₊₁ − θ₀| ≤ q|θₜ − θ₀| + qM, q = e^{−Δt/τ_θ}. The floor can only move θ toward θ₀. -/
theorem thresholdStep_bounded {θ θ₀ η C V δ B dt τ M : ℝ} (hfl : θ_floor ≤ θ₀)
    (hM : |η * (C - V) + δ * B| ≤ M) :
    |thresholdStep θ θ₀ η C V δ B dt τ - θ₀| ≤
      Real.exp (-(dt / τ)) * |θ - θ₀| + Real.exp (-(dt / τ)) * M := by
  have hq : 0 < Real.exp (-(dt / τ)) := Real.exp_pos _
  have hy : |decayStep (allostaticStep θ η C V δ B) θ₀ dt τ - θ₀| ≤
      Real.exp (-(dt / τ)) * |θ - θ₀| + Real.exp (-(dt / τ)) * M := by
    have e : decayStep (allostaticStep θ η C V δ B) θ₀ dt τ - θ₀ =
        Real.exp (-(dt / τ)) * ((θ - θ₀) + (η * (C - V) + δ * B)) := by
      unfold decayStep allostaticStep
      ring
    rw [e, abs_mul, abs_of_pos hq, ← mul_add]
    exact mul_le_mul_of_nonneg_left (le_trans (abs_add_le _ _) (add_le_add le_rfl hM)) hq.le
  unfold thresholdStep
  rcases le_total θ_floor (decayStep (allostaticStep θ η C V δ B) θ₀ dt τ) with h | h
  · rw [max_eq_right h]
    exact hy
  · rw [max_eq_left h]
    refine le_trans ?_ hy
    rw [abs_of_nonpos (by linarith), abs_of_nonpos (by linarith)]
    linarith

/-- A threshold trajectory under cost, value and event sequences C, V, B. -/
noncomputable def thetaTraj (θ₀ η δ dt τ : ℝ) (C V B : ℕ → ℝ) (θi : ℝ) : ℕ → ℝ
  | 0 => θi
  | t + 1 => thresholdStep (thetaTraj θ₀ η δ dt τ C V B θi t) θ₀ η (C t) (V t) δ (B t) dt τ

/-- e^{−Δt/τ} < 1 for Δt, τ > 0. -/
theorem decayFactor_lt_one {dt τ : ℝ} (hdt : 0 < dt) (hτ : 0 < τ) : Real.exp (-(dt / τ)) < 1 :=
  by
    rw [← Real.exp_zero]
    exact Real.exp_lt_exp.2 (by linarith [div_pos hdt hτ])

/-- Under bounded allostatic forcing the threshold stays within
    q^t|θ₀' − θ₀| + qM(1 − q^t)/(1 − q) of θ₀, and so within max(|θ₀' − θ₀|, qM/(1 − q)). -/
theorem thresholdTraj_bounded {θ₀ η δ dt τ M θi : ℝ} {C V B : ℕ → ℝ} (hdt : 0 < dt)
    (hτ : 0 < τ) (hfl : θ_floor ≤ θ₀) (hM : ∀ t, |η * (C t - V t) + δ * B t| ≤ M) (t : ℕ) :
    |thetaTraj θ₀ η δ dt τ C V B θi t - θ₀| ≤
        Real.exp (-(dt / τ)) ^ t * |θi - θ₀| +
          Real.exp (-(dt / τ)) * M * (1 - Real.exp (-(dt / τ)) ^ t) / (1 - Real.exp (-(dt / τ))) ∧
      |thetaTraj θ₀ η δ dt τ C V B θi t - θ₀| ≤
        max |θi - θ₀| (Real.exp (-(dt / τ)) * M / (1 - Real.exp (-(dt / τ)))) := by
  have hq0 := (Real.exp_pos (-(dt / τ))).le
  have hq1 := decayFactor_lt_one hdt hτ
  have hrec : ∀ k, |thetaTraj θ₀ η δ dt τ C V B θi (k + 1) - θ₀| ≤
      Real.exp (-(dt / τ)) * |thetaTraj θ₀ η δ dt τ C V B θi k - θ₀| +
        Real.exp (-(dt / τ)) * M := fun k => thresholdStep_bounded hfl (hM k)
  exact ⟨bounded_forcing_recurrence (v := fun k => |thetaTraj θ₀ η δ dt τ C V B θi k - θ₀|)
      hq0 hq1 hrec t,
    bounded_forcing_le_max (v := fun k => |thetaTraj θ₀ η δ dt τ C V B θi k - θ₀|)
      hq0 hq1 hrec t⟩

/-! ## Refractory state (EQ-REF-1) -/

/-- r ← r·e^{−Δt/τ_ref} + δ_ref·B (the `r` field of `coreStep`). -/
noncomputable def refractoryStep (r dt τref δref B : ℝ) : ℝ :=
  r * Real.exp (-(dt / τref)) + δref * B

theorem coreStep_r_eq (p : CoreParams) (s : CoreState) (Sinst C V B : ℝ) :
    (coreStep p s Sinst C V B).r = refractoryStep s.r p.dt p.τref p.δref B := rfl

/-- Under binary events, δ_ref ≥ 0 and δ_ref ≤ (1 − e^{−Δt/τ_ref})·R, the interval [0, R]
    is invariant. -/
theorem refractoryStep_bounded {r dt τref δref B R : ℝ} (hr : r ∈ Set.Icc 0 R)
    (hδ : 0 ≤ δref) (hB : B = 0 ∨ B = 1) (hR : δref ≤ (1 - Real.exp (-(dt / τref))) * R) :
    refractoryStep r dt τref δref B ∈ Set.Icc 0 R := by
  have hq := Real.exp_pos (-(dt / τref))
  have h1 := mul_le_mul_of_nonneg_right hr.2 hq.le
  have h2 := mul_nonneg hr.1 hq.le
  unfold refractoryStep
  rcases hB with h | h <;> subst h <;> constructor <;> nlinarith

/-- A refractory trajectory under an event sequence B. -/
noncomputable def refractoryTraj (dt τref δref : ℝ) (B : ℕ → ℝ) (r₀ : ℝ) : ℕ → ℝ
  | 0 => r₀
  | t + 1 => refractoryStep (refractoryTraj dt τref δref B r₀ t) dt τref δref (B t)

/-- Under binary events r stays nonnegative and at most max(r₀, δ_ref/(1 − e^{−Δt/τ_ref})). -/
theorem refractoryTraj_le {dt τref δref r₀ : ℝ} {B : ℕ → ℝ} (hdt : 0 < dt) (hτ : 0 < τref)
    (hδ : 0 ≤ δref) (hr₀ : 0 ≤ r₀) (hB : ∀ t, B t = 0 ∨ B t = 1) (t : ℕ) :
    0 ≤ refractoryTraj dt τref δref B r₀ t ∧
      refractoryTraj dt τref δref B r₀ t ≤ max r₀ (δref / (1 - Real.exp (-(dt / τref)))) := by
  have hq := Real.exp_pos (-(dt / τref))
  have hnn : ∀ k, 0 ≤ refractoryTraj dt τref δref B r₀ k := by
    intro k
    induction k with
    | zero => exact hr₀
    | succ k ih =>
      change 0 ≤ refractoryStep _ dt τref δref (B k)
      unfold refractoryStep
      rcases hB k with h | h <;> rw [h] <;> nlinarith [mul_nonneg ih hq.le]
  refine ⟨hnn t, bounded_forcing_le_max (v := refractoryTraj dt τref δref B r₀) hq.le
    (decayFactor_lt_one hdt hτ) (fun k => ?_) t⟩
  change refractoryStep _ dt τref δref (B k) ≤ _
  unfold refractoryStep
  rcases hB k with h | h <;> rw [h] <;> nlinarith [mul_comm (refractoryTraj dt τref δref B r₀ k)
    (Real.exp (-(dt / τref)))]

/-! ## Step 4: a compact invariant for the core step -/

/-- The radii of the core box K = [L, U] × [θ₀ − R_θ, θ₀ + R_θ] × [0, R_r]. -/
structure CoreBox where
  L : ℝ
  U : ℝ
  Rθ : ℝ
  Rr : ℝ

/-- The core state lies in K (and above the threshold floor). -/
structure CoreInv (p : CoreParams) (K : CoreBox) (s : CoreState) : Prop where
  S : s.S ∈ Set.Icc K.L K.U
  θ : |s.θ - p.θ₀| ≤ K.Rθ
  θfloor : θ_floor ≤ s.θ
  r : s.r ∈ Set.Icc 0 K.Rr

/-- The parameter conditions under which K is invariant for forcing bound M. -/
structure CoreBoxAdmissible (p : CoreParams) (K : CoreBox) (M : ℝ) : Prop where
  L_nonpos : K.L ≤ 0
  U_nonneg : 0 ≤ K.U
  ρ_mem : p.ρ ∈ Set.Icc (0 : ℝ) 1
  lam_mem : p.lam ∈ Set.Icc (0 : ℝ) 1
  floor_le : θ_floor ≤ p.θ₀
  θ_budget : Real.exp (-(p.dt / p.τθ)) * M ≤ (1 - Real.exp (-(p.dt / p.τθ))) * K.Rθ
  δref_nonneg : 0 ≤ p.δref
  r_budget : p.δref ≤ (1 - Real.exp (-(p.dt / p.τref))) * K.Rr

/-- K as a subset of ℝ³ is compact (a product of closed bounded intervals). -/
noncomputable def coreBoxSet (θ₀ : ℝ) (K : CoreBox) : Set (ℝ × ℝ × ℝ) :=
  Set.Icc K.L K.U ×ˢ (Set.Icc (θ₀ - K.Rθ) (θ₀ + K.Rθ) ×ˢ Set.Icc 0 K.Rr)

theorem coreBox_isCompact (θ₀ : ℝ) (K : CoreBox) : IsCompact (coreBoxSet θ₀ K) :=
  isCompact_Icc.prod (isCompact_Icc.prod isCompact_Icc)

theorem coreInv_mem_box {p : CoreParams} {K : CoreBox} {s : CoreState} (h : CoreInv p K s) :
    (s.S, s.θ, s.r) ∈ coreBoxSet p.θ₀ K :=
  ⟨h.S, ⟨by linarith [(abs_le.1 h.θ).1], by linarith [(abs_le.1 h.θ).2]⟩, h.r⟩

/-- Retention then leak keep S in [L, U] when L ≤ 0 ≤ U and S_inst ∈ [L, U]. -/
theorem retain_leak_mem_Icc {L U S Sinst ρ lam B : ℝ} (hL : L ≤ 0) (hU : 0 ≤ U)
    (hS : S ∈ Set.Icc L U) (hu : Sinst ∈ Set.Icc L U) (hρ : ρ ∈ Set.Icc (0 : ℝ) 1)
    (hl : lam ∈ Set.Icc (0 : ℝ) 1) :
    leakStep (if B = 1 then ρ * S else S) Sinst lam ∈ Set.Icc L U := by
  have hS' : (if B = 1 then ρ * S else S) ∈ Set.Icc L U := by
    split_ifs
    · have e : ρ * S = 0 + ρ * (S - 0) := by ring
      rw [e]
      exact convex_update_mem_Icc ⟨hL, hU⟩ hS hρ.1 hρ.2
    · exact hS
  have e : leakStep (if B = 1 then ρ * S else S) Sinst lam =
      (if B = 1 then ρ * S else S) + lam * (Sinst - (if B = 1 then ρ * S else S)) := by
    unfold leakStep
    ring
  rw [e]
  exact convex_update_mem_Icc hS' hu hl.1 hl.2

/-- The core step maps K into K for both event values, given S_inst ∈ [L, U] and bounded
    allostatic forcing. This covers the deterministic transition (B = 0) and the ignition
    reset (B = 1). -/
theorem coreStep_preserves_compact_invariant {p : CoreParams} {K : CoreBox} {M : ℝ}
    (hK : CoreBoxAdmissible p K M) {s : CoreState} (hs : CoreInv p K s) {Sinst C V B : ℝ}
    (hSinst : Sinst ∈ Set.Icc K.L K.U) (hB : B = 0 ∨ B = 1)
    (hF : |p.η * (C - V) + p.δ * B| ≤ M) : CoreInv p K (coreStep p s Sinst C V B) := by
  refine ⟨?_, ?_, thresholdStep_floor _ _ _ _ _ _ _ _ _, ?_⟩
  · exact retain_leak_mem_Icc hK.L_nonpos hK.U_nonneg hs.S hSinst hK.ρ_mem hK.lam_mem
  · change |thresholdStep s.θ p.θ₀ p.η C V p.δ B p.dt p.τθ - p.θ₀| ≤ K.Rθ
    have h := thresholdStep_bounded (θ := s.θ) (dt := p.dt) (τ := p.τθ) hK.floor_le hF
    have hq := Real.exp_pos (-(p.dt / p.τθ))
    have := mul_le_mul_of_nonneg_left hs.θ hq.le
    linarith [hK.θ_budget]
  · rw [coreStep_r_eq]
    exact refractoryStep_bounded hs.r hK.δref_nonneg hB hK.r_budget

/-! ## Step 4: bounded-input stability of the full pipeline -/

/-- Observation intervals and reference-mean bounds for both channels. -/
structure InputBounds where
  ae : ℝ
  be : ℝ
  ai : ℝ
  bi : ℝ
  μe : ℝ
  μi : ℝ

/-- The bound on |zᵉ| implied by the input bounds. -/
noncomputable def InputBounds.Ze (p : PipeParams) (I : InputBounds) : ℝ :=
  (I.be - I.ae + I.μe) / p.epsStab

/-- The bound on |zⁱ_eff| implied by the input bounds. -/
noncomputable def InputBounds.Zi (p : PipeParams) (I : InputBounds) : ℝ :=
  (I.bi - I.ai + I.μi) / p.epsStab + |p.βDA|

/-- The allostatic forcing bound |η(C − V) + δB| ≤ M implied by S ∈ [L, U] and the inputs. -/
noncomputable def forcingBound (p : PipeParams) (K : CoreBox) (I : InputBounds) : ℝ :=
  |p.core.η| * (|p.c1| * max |K.L| |K.U| + |p.c2| + |p.v1| * I.Ze p + |p.v2| * I.Zi p) +
    |p.core.δ|

/-- The parameter, input and estimator conditions of the bounded-input stability theorem. -/
structure PipeStableAdmissible (p : PipeParams) (K : CoreBox) (I : InputBounds) : Prop where
  pipe : PipeAdmissible p
  core : CoreBoxAdmissible p.core K (forcingBound p K I)
  L_le : K.L ≤ driveLower p
  epsStab_pos : 0 < p.epsStab
  ηe_nonneg : 0 ≤ p.ηe
  ηe_le : p.ηe * p.piMax ≤ 1
  ηi_nonneg : 0 ≤ p.ηi
  ηi_le : p.ηi * p.piMax ≤ 1
  drive_le : p.piMax / p.pibarE * I.Ze p + p.piMax / p.pibarI * I.Zi p ≤ K.U

/-- The pipeline state lies in the compact core box, both predictions in their observation
    intervals, and every `PipeInv` component holds. -/
structure PipeStableInv {W : Type*} (p : PipeParams) (K : CoreBox) (I : InputBounds)
    (s : PipeState W) : Prop where
  base : PipeInv K.L s
  core : CoreInv p.core K s.core
  xhatE : s.e.xhat ∈ Set.Icc I.ae I.be
  xhatI : s.i.xhat ∈ Set.Icc I.ai I.bi

/-- EQ-PRED-1: x̂ ← x̂ + η·Π·(x − x̂) stays in [a, b] when x, x̂ ∈ [a, b], 0 ≤ Π ≤ Π_max and
    0 ≤ η, η·Π_max ≤ 1 (a convex combination with gain ηΠ). -/
theorem predictionStep_mem_Icc {a b xhat x η pr piMax : ℝ} (hxh : xhat ∈ Set.Icc a b)
    (hx : x ∈ Set.Icc a b) (hη : 0 ≤ η) (hpr0 : 0 ≤ pr) (hpr : pr ≤ piMax)
    (hηmax : η * piMax ≤ 1) : xhat + η * pr * predError x xhat ∈ Set.Icc a b := by
  have h1 : η * pr ≤ 1 := le_trans (mul_le_mul_of_nonneg_left hpr hη) hηmax
  exact convex_update_mem_Icc hxh hx (mul_nonneg hη hpr0) h1

/-- |x − x̂ − μ| ≤ (b − a) + M_μ when x, x̂ ∈ [a, b] and |μ| ≤ M_μ. -/
theorem predError_sub_mean_le {a b x xhat μ Mμ : ℝ} (hx : x ∈ Set.Icc a b)
    (hxh : xhat ∈ Set.Icc a b) (hμ : |μ| ≤ Mμ) : |predError x xhat - μ| ≤ b - a + Mμ := by
  unfold predError
  have h : |x - xhat| ≤ b - a := abs_sub_le_iff.2 ⟨by linarith [hx.2, hxh.1], by
    linarith [hx.1, hxh.2]⟩
  linarith [abs_sub (x - xhat) μ]

/-- At a state of the invariant with bounded inputs: S_inst ∈ [L, U] and
    |η(C − V) + δB| ≤ forcingBound. -/
theorem pipeLog_bounded {W : Type*} (R : RefEstimator W) {p : PipeParams} {K : CoreBox}
    {I : InputBounds} (hA : PipeStableAdmissible p K I) (hsd : R.SdNonneg) {s : PipeState W}
    (hs : PipeStableInv p K I s) {xe xi u : ℝ} (hxe : xe ∈ Set.Icc I.ae I.be)
    (hxi : xi ∈ Set.Icc I.ai I.bi) (hμe : |R.mean s.e.ref| ≤ I.μe)
    (hμi : |R.mean s.i.ref| ≤ I.μi) :
    (pipeLog R p s xe xi u).Sinst ∈ Set.Icc K.L K.U ∧
      |p.core.η * ((pipeLog R p s xe xi u).C - (pipeLog R p s xe xi u).V) +
        p.core.δ * (pipeLog R p s xe xi u).B| ≤ forcingBound p K I := by
  have hp := hA.pipe
  have hes := hA.epsStab_pos
  have hεe := predError_sub_mean_le hxe hs.xhatE hμe
  have hεi := predError_sub_mean_le hxi hs.xhatI hμi
  have hze : |(pipeLog R p s xe xi u).ze| ≤ I.Ze p :=
    le_trans (standardize_abs_le (hsd _) hes) (div_le_div_of_nonneg_right hεe hes.le)
  have hzi0 : |(pipeLog R p s xe xi u).zi| ≤ (I.bi - I.ai + I.μi) / p.epsStab :=
    le_trans (standardize_abs_le (hsd _) hes) (div_le_div_of_nonneg_right hεi hes.le)
  have hzi : |(pipeLog R p s xe xi u).ziEff| ≤ I.Zi p := by
    have h : (pipeLog R p s xe xi u).ziEff = (pipeLog R p s xe xi u).zi + p.βDA := rfl
    rw [h]
    exact le_trans (abs_add_le _ _) (add_le_add hzi0 le_rfl)
  have hmax : 0 ≤ p.piMax := le_trans hp.piMin_nonneg hp.piMin_le
  have hE : 0 ≤ p.piMax / p.pibarE := div_nonneg hmax hp.pibarE_pos.le
  have hI : 0 ≤ p.piMax / p.pibarI := div_nonneg hmax hp.pibarI_pos.le
  refine ⟨⟨le_trans hA.L_le (pipeLog_Sinst_ge R hp s xe xi u), ?_⟩, ?_⟩
  · refine le_trans (pipeLog_Sinst_le R hp hsd hes s xe xi u) (le_trans ?_ hA.drive_le)
    apply add_le_add
    · exact mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right hεe hes.le) hE
    · exact mul_le_mul_of_nonneg_left
        (add_le_add (div_le_div_of_nonneg_right hεi hes.le) le_rfl) hI
  · have hS : |s.core.S| ≤ max |K.L| |K.U| := abs_le_max_abs_abs hs.core.S.1 hs.core.S.2
    have hBp : |s.Bprev| ≤ 1 := by rcases hs.base.Bprev with h | h <;> simp [h]
    have hB : |(pipeLog R p s xe xi u).B| ≤ 1 := by
      rcases pipeLog_B_cases R p s xe xi u with h | h <;> simp [h]
    have hC : |(pipeLog R p s xe xi u).C| ≤ |p.c1| * max |K.L| |K.U| + |p.c2| := by
      change |costC p.c1 p.c2 0 s.core.S s.Bprev 0| ≤ _
      unfold costC
      calc |p.c1 * s.core.S + p.c2 * s.Bprev + 0 * 0| ≤ |p.c1 * s.core.S| + |p.c2 * s.Bprev| := by
            simpa using abs_add_le (p.c1 * s.core.S) (p.c2 * s.Bprev)
        _ ≤ |p.c1| * max |K.L| |K.U| + |p.c2| := by
            rw [abs_mul, abs_mul]
            exact add_le_add (mul_le_mul_of_nonneg_left hS (abs_nonneg _))
              (mul_le_of_le_one_right (abs_nonneg _) hBp)
    have hV : |(pipeLog R p s xe xi u).V| ≤ |p.v1| * I.Ze p + |p.v2| * I.Zi p := by
      change |valueV p.v1 p.v2 (pipeLog R p s xe xi u).ze (pipeLog R p s xe xi u).ziEff| ≤ _
      unfold valueV
      refine le_trans (abs_add_le _ _) (add_le_add ?_ ?_) <;> rw [abs_mul, abs_abs]
      · exact mul_le_mul_of_nonneg_left hze (abs_nonneg _)
      · exact mul_le_mul_of_nonneg_left hzi (abs_nonneg _)
    unfold forcingBound
    calc |p.core.η * ((pipeLog R p s xe xi u).C - (pipeLog R p s xe xi u).V) +
          p.core.δ * (pipeLog R p s xe xi u).B|
        ≤ |p.core.η| * (|(pipeLog R p s xe xi u).C| + |(pipeLog R p s xe xi u).V|) +
            |p.core.δ| * 1 := by
          refine le_trans (abs_add_le _ _) (add_le_add ?_ ?_) <;> rw [abs_mul]
          · exact mul_le_mul_of_nonneg_left (abs_sub _ _) (abs_nonneg _)
          · exact mul_le_mul_of_nonneg_left hB (abs_nonneg _)
      _ ≤ _ := by
          rw [mul_one]
          refine add_le_add (mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)) le_rfl
          linarith

/-- One pipeline step preserves the bounded-input invariant, for every draw. -/
theorem pipeStep_preserves_stableInv {W : Type*} (R : RefEstimator W) {p : PipeParams}
    {K : CoreBox} {I : InputBounds} (hA : PipeStableAdmissible p K I) (hsd : R.SdNonneg)
    {s : PipeState W} (hs : PipeStableInv p K I s) {xe xi : ℝ} (u : ℝ)
    (hxe : xe ∈ Set.Icc I.ae I.be) (hxi : xi ∈ Set.Icc I.ai I.bi)
    (hμe : |R.mean s.e.ref| ≤ I.μe) (hμi : |R.mean s.i.ref| ≤ I.μi) :
    PipeStableInv p K I (pipeStep R p s xe xi u) := by
  obtain ⟨hSinst, hF⟩ := pipeLog_bounded R hA hsd hs (u := u) hxe hxi hμe hμi
  obtain ⟨hpE, hpI, _, _⟩ := pipeLog_prec_mem_Icc R hA.pipe.piMin_le s xe xi u
  refine ⟨pipeInv_step R hA.pipe hA.L_le hs.base xe xi u, ?_, ?_, ?_⟩
  · rw [pipeStep_core]
    exact coreStep_preserves_compact_invariant hA.core hs.core hSinst
      (pipeLog_B_cases R p s xe xi u) hF
  · exact predictionStep_mem_Icc hs.xhatE hxe hA.ηe_nonneg
      (le_trans hA.pipe.piMin_nonneg hpE.1) hpE.2 hA.ηe_le
  · exact predictionStep_mem_Icc hs.xhatI hxi hA.ηi_nonneg
      (le_trans hA.pipe.piMin_nonneg hpI.1) hpI.2 hA.ηi_le

/-- **Conditional bounded-input stability.** X₀ ∈ K and uₜ ∈ U ⇒ Xₜ ∈ K for every t and every
    draw sequence (both event values at every step): S ∈ [L, U], |θ − θ₀| ≤ R_θ, θ ≥ θ_floor,
    r ∈ [0, R_r], both predictions in their observation intervals, Σ ≥ 0, B_prev ∈ {0, 1}.
    Assumptions: `PipeStableAdmissible` (parameters), bounded observations, and a reference
    mean bounded along the trajectory (the estimator is abstract in Lean). -/
theorem pipeline_bounded_input_stability {W : Type*} (R : RefEstimator W) {p : PipeParams}
    {K : CoreBox} {I : InputBounds} (hA : PipeStableAdmissible p K I) (hsd : R.SdNonneg)
    {s₀ : PipeState W} (h₀ : PipeStableInv p K I s₀) (xe xi u : ℕ → ℝ)
    (hxe : ∀ n, xe n ∈ Set.Icc I.ae I.be) (hxi : ∀ n, xi n ∈ Set.Icc I.ai I.bi)
    (hμe : ∀ n, |R.mean (traj R p s₀ xe xi u n).e.ref| ≤ I.μe)
    (hμi : ∀ n, |R.mean (traj R p s₀ xe xi u n).i.ref| ≤ I.μi) :
    ∀ n, PipeStableInv p K I (traj R p s₀ xe xi u n)
  | 0 => h₀
  | n + 1 => pipeStep_preserves_stableInv R hA hsd
      (pipeline_bounded_input_stability R hA hsd h₀ xe xi u hxe hxi hμe hμi n) (u n)
      (hxe n) (hxi n) (hμe n) (hμi n)

/-- Ultimate bound on the threshold along the pipeline: under the same assumptions, with
    Δt, τ_θ > 0, eventually |θₜ − θ₀| ≤ qM/(1 − q) + ε for every ε > 0
    (q = e^{−Δt/τ_θ}, M = forcingBound), whatever the initial threshold radius R_θ. -/
theorem pipeline_theta_eventually {W : Type*} (R : RefEstimator W) {p : PipeParams}
    {K : CoreBox} {I : InputBounds} (hA : PipeStableAdmissible p K I) (hsd : R.SdNonneg)
    (hdt : 0 < p.core.dt) (hτ : 0 < p.core.τθ)
    {s₀ : PipeState W} (h₀ : PipeStableInv p K I s₀) (xe xi u : ℕ → ℝ)
    (hxe : ∀ n, xe n ∈ Set.Icc I.ae I.be) (hxi : ∀ n, xi n ∈ Set.Icc I.ai I.bi)
    (hμe : ∀ n, |R.mean (traj R p s₀ xe xi u n).e.ref| ≤ I.μe)
    (hμi : ∀ n, |R.mean (traj R p s₀ xe xi u n).i.ref| ≤ I.μi) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n in atTop, |(traj R p s₀ xe xi u n).core.θ - p.core.θ₀| ≤
      Real.exp (-(p.core.dt / p.core.τθ)) * forcingBound p K I /
        (1 - Real.exp (-(p.core.dt / p.core.τθ))) + ε := by
  have hinv := pipeline_bounded_input_stability R hA hsd h₀ xe xi u hxe hxi hμe hμi
  refine bounded_forcing_eventually (v := fun n => |(traj R p s₀ xe xi u n).core.θ - p.core.θ₀|)
    (Real.exp_pos _).le (decayFactor_lt_one hdt hτ) (fun n => ?_) hε
  have hF := (pipeLog_bounded R hA hsd (hinv n) (u := u n) (hxe n) (hxi n) (hμe n) (hμi n)).2
  change |(pipeStep R p (traj R p s₀ xe xi u n) (xe n) (xi n) (u n)).core.θ - p.core.θ₀| ≤ _
  rw [pipeStep_core]
  exact thresholdStep_bounded hA.core.floor_le hF

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.bounded_forcing_recurrence' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.bounded_forcing_recurrence

/-- info: 'Apgi.bounded_forcing_le_max' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.bounded_forcing_le_max

/-- info: 'Apgi.bounded_forcing_eventually' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.bounded_forcing_eventually

/-- info: 'Apgi.tanh_hasDerivAt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.tanh_hasDerivAt

/-- info: 'Apgi.abs_tanh_sub_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.abs_tanh_sub_le

/-- info: 'Apgi.resStep_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_lipschitz

/-- info: 'Apgi.resStep_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_contraction

/-- info: 'Apgi.resStep_unique_fixedPoint' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_unique_fixedPoint

/-- info: 'Apgi.resStep_initial_state_decay' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_initial_state_decay

/-- info: 'Apgi.resTraj_echo_state' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resTraj_echo_state

/-- info: 'Apgi.resReadout_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resReadout_bounded

/-- info: 'Apgi.resReadout_step_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resReadout_step_bounded

/-- info: 'Apgi.msLevelStep_preserves_bounds' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msLevelStep_preserves_bounds

/-- info: 'Apgi.msReset_preserves_bounds' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msReset_preserves_bounds

/-- info: 'Apgi.msStepL1_preserves_bounds' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msStepL1_preserves_bounds

/-- info: 'Apgi.msTraj_invariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msTraj_invariant

/-- info: 'Apgi.msAllLevels_invariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msAllLevels_invariant

/-- info: 'Apgi.msAgg_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msAgg_bounded

/-- info: 'Apgi.msAgg_box_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.msAgg_box_bounded

/-- info: 'Apgi.thresholdStep_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.thresholdStep_bounded

/-- info: 'Apgi.decayFactor_lt_one' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.decayFactor_lt_one

/-- info: 'Apgi.thresholdTraj_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.thresholdTraj_bounded

/-- info: 'Apgi.coreStep_r_eq' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.coreStep_r_eq

/-- info: 'Apgi.refractoryStep_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refractoryStep_bounded

/-- info: 'Apgi.refractoryTraj_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refractoryTraj_le

/-- info: 'Apgi.coreBox_isCompact' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.coreBox_isCompact

/-- info: 'Apgi.coreInv_mem_box' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.coreInv_mem_box

/-- info: 'Apgi.retain_leak_mem_Icc' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.retain_leak_mem_Icc

/-- info: 'Apgi.coreStep_preserves_compact_invariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.coreStep_preserves_compact_invariant

/-- info: 'Apgi.predictionStep_mem_Icc' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.predictionStep_mem_Icc

/-- info: 'Apgi.predError_sub_mean_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.predError_sub_mean_le

/-- info: 'Apgi.pipeLog_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeLog_bounded

/-- info: 'Apgi.pipeStep_preserves_stableInv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeStep_preserves_stableInv

/-- info: 'Apgi.pipeline_bounded_input_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_bounded_input_stability

/-- info: 'Apgi.pipeline_theta_eventually' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_theta_eventually
