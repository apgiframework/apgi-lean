module

public import Apgi.StochasticStability
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Analysis.InnerProductSpace.Projection.Basic

/-!
# Reservoir certificates, fading memory and memory capacity (EQ-RES-1/2)

`BoundedStability` proves the echo-state property under the row-sum condition
maxᵢ Σⱼ|Wᵢⱼ| < 1, which the registered dense reservoir (N_res = 1000, ρ_res ∈ [0.7, 0.95])
does not meet. This module adds the alternative sufficient certificates, in order of strength,
and the fading-memory and capacity facts. A spectral radius ρ(W) < 1 is **not** used as a
proof of the echo-state property anywhere: it is necessary for the linearisation at 0, not
sufficient for the tanh network.

**Certificates.** (1) Row sum (`resStep_lipschitz`, earlier). (2) Weighted row sum: a positive
vector d with Σⱼ|Wᵢⱼ|dⱼ ≤ q·dᵢ (a `GainCert` for |W|) makes the step a q-contraction in ‖·‖_d
(`resStep_weighted_contraction`). (3)–(4) Euclidean: if ‖DWD⁻¹‖₂ ≤ s for a positive diagonal
D (D = I gives ‖W‖₂ ≤ s), the step contracts the D-weighted Euclidean norm by s
(`resStep_weighted_l2_contraction`). (5) Multi-step: the step difference is exactly
Δ(W(x − y)) for a diagonal Δ with entries in [0, 1] (`resStep_diff_diag`, by the mean value
theorem); so k steps are a product of k such factors (`resTraj_diff_chain`) and a bound on
every product ‖Δ_k W ⋯ Δ₁ W‖ — the interleaved Jacobians, not ‖W^k‖ — certifies a k-step
contraction (`reservoir_multistep_contraction`, `reservoir_multistep_echo_state`).

**Fading memory.** The step is Lipschitz in the input (`resStep_input_lipschitz`) and in
additive noise (`resStep_noise_lipschitz`); under a contraction certificate, input
perturbations bounded by Δ keep trajectories within max(‖x₀ − y₀‖, pΔ/(1 − q))
(`reservoir_input_perturbation_bound`), inputs that agree from time s on make the states agree
up to 2qᵏ after s + k steps (`reservoir_fading_memory`), and the read-out is Lipschitz
(`reservoir_readout_lipschitz`). `reservoir_configuration_certified` collects these.

**Memory capacity.** With orthonormal target signals eₖ (delayed inputs, orthonormal in the
sample or L² inner product for i.i.d. inputs) and K the span of the N reservoir state signals,
the k-th capacity is Cₖ = ‖P_K eₖ‖², the R² of the optimal linear read-out. Then
Σₖ Cₖ ≤ dim K ≤ N (`memory_capacity_bound`, Bessel's inequality) — the total-capacity bound
of Jaeger (2002) and Dambre et al. (2012).
-/

@[expose] public section

namespace Apgi

open Set

/-! ## Input, noise and read-out Lipschitz bounds -/

/-- **resStep_input_lipschitz.** With Σₖ|Win_ik| ≤ p for every i:
    ‖x⁺(z) − x⁺(z')‖_∞ ≤ p‖z − z'‖_∞ at the same state. -/
theorem resStep_input_lipschitz {n m : ℕ} (W : Fin n → Fin n → ℝ) {Win : Fin n → Fin m → ℝ}
    {p : ℝ} (hp : 0 ≤ p) (hWin : ∀ i, ∑ k, |Win i k| ≤ p) (z z' : Fin m → ℝ)
    (x : Fin n → ℝ) : ‖resStep W Win z x - resStep W Win z' x‖ ≤ p * ‖z - z'‖ := by
  refine (pi_norm_le_iff_of_nonneg (mul_nonneg hp (norm_nonneg _))).2 (fun i => ?_)
  rw [Pi.sub_apply, Real.norm_eq_abs]
  unfold resStep
  refine le_trans (abs_tanh_sub_le _ _) ?_
  have e : (∑ j, W i j * x j + ∑ k, Win i k * z k) - (∑ j, W i j * x j + ∑ k, Win i k * z' k) =
      ∑ k, Win i k * (z k - z' k) := by
    rw [add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib]
    simp [mul_sub]
  rw [e]
  have hzz : ∀ k, |z k - z' k| ≤ ‖z - z'‖ := fun k => by
    have := norm_le_pi_norm (z - z') k
    rwa [Pi.sub_apply, Real.norm_eq_abs] at this
  calc |∑ k, Win i k * (z k - z' k)| ≤ ∑ k, |Win i k * (z k - z' k)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ k, |Win i k| * ‖z - z'‖ := Finset.sum_le_sum fun k _ => by
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (hzz k) (abs_nonneg _)
    _ = (∑ k, |Win i k|) * ‖z - z'‖ := by rw [Finset.sum_mul]
    _ ≤ p * ‖z - z'‖ := mul_le_mul_of_nonneg_right (hWin i) (norm_nonneg _)

/-- **resStep_noise_lipschitz.** Additive noise inside tanh moves the state by at most the
    noise difference: ‖x⁺(ξ) − x⁺(ξ')‖_∞ ≤ ‖ξ − ξ'‖_∞. -/
theorem resStep_noise_lipschitz {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (ξ ξ' x : Fin n → ℝ) :
    ‖noisyResStep W Win z ξ x - noisyResStep W Win z ξ' x‖ ≤ ‖ξ - ξ'‖ := by
  refine (pi_norm_le_iff_of_nonneg (norm_nonneg _)).2 (fun i => ?_)
  rw [Pi.sub_apply, Real.norm_eq_abs]
  unfold noisyResStep
  refine le_trans (abs_tanh_sub_le _ _) ?_
  rw [add_sub_add_left_eq_sub]
  have := norm_le_pi_norm (ξ - ξ') i
  rwa [Pi.sub_apply, Real.norm_eq_abs] at this

/-- Joint bound: ‖x⁺(z, x) − x⁺(z', y)‖ ≤ q‖x − y‖ + p‖z − z'‖. -/
theorem resStep_joint_lipschitz {n m : ℕ} {W : Fin n → Fin n → ℝ} {Win : Fin n → Fin m → ℝ}
    {q p : ℝ} (hq : 0 ≤ q) (hW : ∀ i, ∑ j, |W i j| ≤ q) (hp : 0 ≤ p)
    (hWin : ∀ i, ∑ k, |Win i k| ≤ p) (z z' : Fin m → ℝ) (x y : Fin n → ℝ) :
    ‖resStep W Win z x - resStep W Win z' y‖ ≤ q * ‖x - y‖ + p * ‖z - z'‖ := by
  have h1 := resStep_lipschitz hq hW Win z x y
  have h2 := resStep_input_lipschitz W hp hWin z z' y
  calc ‖resStep W Win z x - resStep W Win z' y‖
      = ‖(resStep W Win z x - resStep W Win z y) + (resStep W Win z y - resStep W Win z' y)‖ := by
        congr 1
        abel
    _ ≤ _ := le_trans (norm_add_le _ _) (add_le_add h1 h2)

/-- **reservoir_readout_lipschitz.** |S_res(x) − S_res(y)| ≤ (Σᵢ|wᵢ|)·‖x − y‖_∞. -/
theorem reservoir_readout_lipschitz {n : ℕ} (w x y : Fin n → ℝ) :
    |resReadout w x - resReadout w y| ≤ (∑ i, |w i|) * ‖x - y‖ := by
  unfold resReadout
  rw [max_comm (0 : ℝ), max_comm (0 : ℝ)]
  refine le_trans (abs_max_sub_max_le_abs _ _ _) ?_
  rw [← Finset.sum_sub_distrib]
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
  rw [Finset.sum_mul]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [← mul_sub, abs_mul]
  refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
  have := norm_le_pi_norm (x - y) i
  rwa [Pi.sub_apply, Real.norm_eq_abs] at this

/-! ## Fading memory under the row-sum certificate -/

/-- **reservoir_input_perturbation_bound.** Under the row-sum certificate (q < 1) and the input
    bound p, inputs within Δ of each other keep the trajectories within
    max(‖x₀ − y₀‖, pΔ/(1 − q)) at every step. -/
theorem reservoir_input_perturbation_bound {n m : ℕ} {W : Fin n → Fin n → ℝ}
    {Win : Fin n → Fin m → ℝ} {q p Δ : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1)
    (hW : ∀ i, ∑ j, |W i j| ≤ q) (hp : 0 ≤ p) (hWin : ∀ i, ∑ k, |Win i k| ≤ p)
    {z z' : ℕ → Fin m → ℝ} (hz : ∀ t, ‖z t - z' t‖ ≤ Δ) (x₀ y₀ : Fin n → ℝ) (t : ℕ) :
    ‖resTraj W Win z x₀ t - resTraj W Win z' y₀ t‖ ≤ max ‖x₀ - y₀‖ (p * Δ / (1 - q)) := by
  have h := bounded_forcing_le_max (v := fun t => ‖resTraj W Win z x₀ t - resTraj W Win z' y₀ t‖)
    (b := p * Δ) hq0 hq1 (fun t => le_trans (resStep_joint_lipschitz hq0 hW hp hWin _ _ _ _)
      (add_le_add le_rfl (mul_le_mul_of_nonneg_left (hz t) hp))) t
  simpa [resTraj] using h

/-- **reservoir_fading_memory.** If the inputs agree from time s on, the states agree up to
    qᵏ·‖x_s − y_s‖ after s + k steps, and up to 2qᵏ when s ≥ 1 (both states then lie in
    [−1, 1]ⁿ): the past before s is forgotten geometrically. -/
theorem reservoir_fading_memory {n m : ℕ} {W : Fin n → Fin n → ℝ} {Win : Fin n → Fin m → ℝ}
    {q : ℝ} (hq0 : 0 ≤ q) (hW : ∀ i, ∑ j, |W i j| ≤ q) {z z' : ℕ → Fin m → ℝ} {s : ℕ}
    (hz : ∀ t, s ≤ t → z t = z' t) (x₀ y₀ : Fin n → ℝ) (k : ℕ) :
    ‖resTraj W Win z x₀ (s + k) - resTraj W Win z' y₀ (s + k)‖ ≤
        q ^ k * ‖resTraj W Win z x₀ s - resTraj W Win z' y₀ s‖ ∧
      (1 ≤ s → ‖resTraj W Win z x₀ (s + k) - resTraj W Win z' y₀ (s + k)‖ ≤ 2 * q ^ k) := by
  have hmain : ∀ k, ‖resTraj W Win z x₀ (s + k) - resTraj W Win z' y₀ (s + k)‖ ≤
      q ^ k * ‖resTraj W Win z x₀ s - resTraj W Win z' y₀ s‖ := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
        change ‖resStep W Win (z (s + k)) (resTraj W Win z x₀ (s + k)) -
          resStep W Win (z' (s + k)) (resTraj W Win z' y₀ (s + k))‖ ≤ _
        rw [hz (s + k) (by omega)]
        calc _ ≤ q * ‖resTraj W Win z x₀ (s + k) - resTraj W Win z' y₀ (s + k)‖ :=
              resStep_lipschitz hq0 hW Win _ _ _
          _ ≤ q * (q ^ k * ‖resTraj W Win z x₀ s - resTraj W Win z' y₀ s‖) :=
              mul_le_mul_of_nonneg_left ih hq0
          _ = _ := by ring
  refine ⟨hmain k, fun hs => le_trans (hmain k) ?_⟩
  obtain ⟨r, rfl⟩ : ∃ r, s = r + 1 := ⟨s - 1, by omega⟩
  have hb : ‖resTraj W Win z x₀ (r + 1) - resTraj W Win z' y₀ (r + 1)‖ ≤ 2 := by
    refine (pi_norm_le_iff_of_nonneg (by norm_num)).2 fun i => ?_
    rw [Pi.sub_apply, Real.norm_eq_abs]
    have h1 := resStep_abs_lt W Win (z r) (resTraj W Win z x₀ r) i
    have h2 := resStep_abs_lt W Win (z' r) (resTraj W Win z' y₀ r) i
    change |resStep W Win (z r) _ i - resStep W Win (z' r) _ i| ≤ 2
    linarith [abs_sub (resStep W Win (z r) (resTraj W Win z x₀ r) i)
      (resStep W Win (z' r) (resTraj W Win z' y₀ r) i)]
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_right hb (pow_nonneg hq0 k)

/-! ## Weighted certificates -/

/-- The componentwise bound |Δx⁺ᵢ| ≤ Σⱼ|Wᵢⱼ||Δxⱼ| (tanh is 1-Lipschitz). -/
theorem resStep_component_bound {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (x y : Fin n → ℝ) (i : Fin n) :
    |resStep W Win z x i - resStep W Win z y i| ≤ ∑ j, |W i j| * |x j - y j| := by
  unfold resStep
  refine le_trans (abs_tanh_sub_le _ _) ?_
  rw [add_sub_add_right_eq_sub, ← Finset.sum_sub_distrib]
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) (le_of_eq ?_)
  exact Finset.sum_congr rfl fun j _ => by rw [← mul_sub, abs_mul]

/-- **resStep_weighted_contraction** (certificate 2). A gain certificate for |W| with weights d
    and q makes the step a q-contraction in the weighted max norm ‖·‖_d. -/
theorem resStep_weighted_contraction {n m : ℕ} {W : Fin n → Fin n → ℝ} {d : Fin n → ℝ} {q : ℝ}
    (hc : GainCert (fun i j => |W i j|) d q) (hq : 0 ≤ q) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (x y : Fin n → ℝ) :
    wnorm d (resStep W Win z x - resStep W Win z y) ≤ q * wnorm d (x - y) :=
  small_gain_step hc hq fun i => by simpa using resStep_component_bound W Win z x y i

/-- **resStep_weighted_l2_contraction** (certificates 3–4). If ‖DWD⁻¹‖₂ ≤ s for the positive
    diagonal D = diag(d), stated as Σᵢ dᵢ²(Σⱼ Wᵢⱼvⱼ)² ≤ s²Σᵢ dᵢ²vᵢ² for every v, then
    Σᵢ dᵢ²(Δx⁺ᵢ)² ≤ s²Σᵢ dᵢ²(Δxᵢ)². D = I is the spectral-norm certificate ‖W‖₂ ≤ s. -/
theorem resStep_weighted_l2_contraction {n m : ℕ} {W : Fin n → Fin n → ℝ} {d : Fin n → ℝ}
    {s : ℝ} (hW2 : ∀ v : Fin n → ℝ,
      ∑ i, d i ^ 2 * (∑ j, W i j * v j) ^ 2 ≤ s ^ 2 * ∑ i, d i ^ 2 * v i ^ 2)
    (Win : Fin n → Fin m → ℝ) (z : Fin m → ℝ) (x y : Fin n → ℝ) :
    ∑ i, d i ^ 2 * (resStep W Win z x i - resStep W Win z y i) ^ 2 ≤
      s ^ 2 * ∑ i, d i ^ 2 * (x i - y i) ^ 2 := by
  refine le_trans (Finset.sum_le_sum fun i _ => ?_) (hW2 (x - y))
  refine mul_le_mul_of_nonneg_left ?_ (sq_nonneg _)
  have h : |resStep W Win z x i - resStep W Win z y i| ≤ |∑ j, W i j * (x - y) j| := by
    unfold resStep
    refine le_trans (abs_tanh_sub_le _ _) (le_of_eq ?_)
    congr 1
    rw [add_sub_add_right_eq_sub, ← Finset.sum_sub_distrib]
    simp [mul_sub]
  rw [← sq_abs, ← sq_abs (∑ j, W i j * (x - y) j)]
  exact pow_le_pow_left₀ (abs_nonneg _) h 2

/-! ## Multi-step certificate (interleaved Jacobians) -/

/-- tanh a − tanh b = δ(a − b) for some δ ∈ [0, 1] (mean value theorem; tanh' = 1/cosh²). -/
theorem tanh_sub_eq_mul (a b : ℝ) :
    ∃ δ ∈ Icc (0 : ℝ) 1, Real.tanh a - Real.tanh b = δ * (a - b) := by
  have key : ∀ {u v : ℝ}, u < v →
      ∃ δ ∈ Icc (0 : ℝ) 1, Real.tanh v - Real.tanh u = δ * (v - u) := by
    intro u v huv
    obtain ⟨c, -, hc⟩ := exists_hasDerivAt_eq_slope Real.tanh (fun x => 1 / Real.cosh x ^ 2) huv
      (fun x _ => (tanh_hasDerivAt x).continuousAt.continuousWithinAt)
      (fun x _ => tanh_hasDerivAt x)
    refine ⟨1 / Real.cosh c ^ 2, ⟨by positivity, ?_⟩, ?_⟩
    · rw [div_le_one (by positivity)]
      nlinarith [Real.one_le_cosh c]
    · rw [hc]
      field_simp [(sub_pos.2 huv).ne']
  rcases lt_trichotomy a b with h | h | h
  · obtain ⟨δ, hδ, e⟩ := key h
    exact ⟨δ, hδ, by linarith⟩
  · exact ⟨0, ⟨le_rfl, zero_le_one⟩, by simp [h]⟩
  · exact key h

/-- One linear factor Δ·W with diagonal Δ = diag(δ). -/
noncomputable def diagStep {n : ℕ} (W : Fin n → Fin n → ℝ) (δ v : Fin n → ℝ) : Fin n → ℝ :=
  fun i => δ i * ∑ j, W i j * v j

/-- The product Δ_k W ⋯ Δ₁ W applied to v (the head of the list is applied last). -/
noncomputable def diagChain {n : ℕ} (W : Fin n → Fin n → ℝ) : List (Fin n → ℝ) → (Fin n → ℝ) →
    Fin n → ℝ
  | [], v => v
  | δ :: ds, v => diagStep W δ (diagChain W ds v)

/-- Every entry of every factor lies in [0, 1]. -/
def UnitDiag {n : ℕ} (ds : List (Fin n → ℝ)) : Prop := ∀ δ ∈ ds, ∀ i, δ i ∈ Icc (0 : ℝ) 1

/-- **resStep_diff_diag.** The step difference is exactly Δ·W(x − y) for a diagonal Δ with
    entries in [0, 1] (the same input cancels). -/
theorem resStep_diff_diag {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (x y : Fin n → ℝ) :
    ∃ δ : Fin n → ℝ, (∀ i, δ i ∈ Icc (0 : ℝ) 1) ∧
      resStep W Win z x - resStep W Win z y = diagStep W δ (x - y) := by
  have h : ∀ i, ∃ δ ∈ Icc (0 : ℝ) 1, resStep W Win z x i - resStep W Win z y i =
      δ * ∑ j, W i j * (x - y) j := by
    intro i
    obtain ⟨δ, hδ, e⟩ := tanh_sub_eq_mul (∑ j, W i j * x j + ∑ k, Win i k * z k)
      (∑ j, W i j * y j + ∑ k, Win i k * z k)
    refine ⟨δ, hδ, ?_⟩
    unfold resStep
    rw [e, add_sub_add_right_eq_sub, ← Finset.sum_sub_distrib]
    simp [mul_sub]
  choose δ hδ he using h
  exact ⟨δ, hδ, funext fun i => by rw [Pi.sub_apply, he i]; rfl⟩

/-- **resTraj_diff_chain.** k steps of two trajectories under the same input differ by a chain
    of k factors Δ·W with Δ ∈ [0, 1]ⁿ. -/
theorem resTraj_diff_chain {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : ℕ → Fin m → ℝ) (x₀ y₀ : Fin n → ℝ) (t k : ℕ) :
    ∃ ds : List (Fin n → ℝ), ds.length = k ∧ UnitDiag ds ∧
      resTraj W Win z x₀ (t + k) - resTraj W Win z y₀ (t + k) =
        diagChain W ds (resTraj W Win z x₀ t - resTraj W Win z y₀ t) := by
  induction k with
  | zero => exact ⟨[], rfl, by simp [UnitDiag], rfl⟩
  | succ k ih =>
      obtain ⟨ds, hl, hu, he⟩ := ih
      obtain ⟨δ, hδ, hstep⟩ := resStep_diff_diag W Win (z (t + k))
        (resTraj W Win z x₀ (t + k)) (resTraj W Win z y₀ (t + k))
      refine ⟨δ :: ds, by simp [hl], fun δ' h => ?_, ?_⟩
      · rcases List.mem_cons.1 h with rfl | h
        · exact hδ
        · exact hu δ' h
      · change resStep W Win (z (t + k)) (resTraj W Win z x₀ (t + k)) -
          resStep W Win (z (t + k)) (resTraj W Win z y₀ (t + k)) = _
        rw [hstep, he]
        rfl

/-- A k-step certificate: every chain of k factors Δ·W with Δ ∈ [0, 1]ⁿ has
    ‖chain(v)‖_∞ ≤ ρ‖v‖_∞. -/
def MultiStepCert {n : ℕ} (W : Fin n → Fin n → ℝ) (k : ℕ) (ρ : ℝ) : Prop :=
  ∀ ds : List (Fin n → ℝ), ds.length = k → UnitDiag ds → ∀ v, ‖diagChain W ds v‖ ≤ ρ * ‖v‖

/-- **reservoir_multistep_contraction.** A k-step certificate gives
    ‖x_{t+k} − y_{t+k}‖ ≤ ρ‖x_t − y_t‖. -/
theorem reservoir_multistep_contraction {n m : ℕ} {W : Fin n → Fin n → ℝ} {k : ℕ} {ρ : ℝ}
    (hc : MultiStepCert W k ρ) (Win : Fin n → Fin m → ℝ) (z : ℕ → Fin m → ℝ)
    (x₀ y₀ : Fin n → ℝ) (t : ℕ) :
    ‖resTraj W Win z x₀ (t + k) - resTraj W Win z y₀ (t + k)‖ ≤
      ρ * ‖resTraj W Win z x₀ t - resTraj W Win z y₀ t‖ := by
  obtain ⟨ds, hl, hu, he⟩ := resTraj_diff_chain W Win z x₀ y₀ t k
  rw [he]
  exact hc ds hl hu _

/-- **reservoir_multistep_echo_state.** ‖x_{jk} − y_{jk}‖ ≤ ρʲ‖x₀ − y₀‖ for 0 ≤ ρ. -/
theorem reservoir_multistep_echo_state {n m : ℕ} {W : Fin n → Fin n → ℝ} {k : ℕ} {ρ : ℝ}
    (hc : MultiStepCert W k ρ) (hρ : 0 ≤ ρ) (Win : Fin n → Fin m → ℝ) (z : ℕ → Fin m → ℝ)
    (x₀ y₀ : Fin n → ℝ) (j : ℕ) :
    ‖resTraj W Win z x₀ (j * k) - resTraj W Win z y₀ (j * k)‖ ≤ ρ ^ j * ‖x₀ - y₀‖ := by
  induction j with
  | zero => simp [resTraj]
  | succ j ih =>
      have h := reservoir_multistep_contraction hc Win z x₀ y₀ (j * k)
      rw [show (j + 1) * k = j * k + k by ring]
      calc _ ≤ ρ * ‖resTraj W Win z x₀ (j * k) - resTraj W Win z y₀ (j * k)‖ := h
        _ ≤ ρ * (ρ ^ j * ‖x₀ - y₀‖) := mul_le_mul_of_nonneg_left ih hρ
        _ = ρ ^ (j + 1) * ‖x₀ - y₀‖ := by ring

/-- The row-sum certificate is a k-step certificate with ρ = qᵏ (consistency). -/
theorem rowSum_multiStepCert {n : ℕ} {W : Fin n → Fin n → ℝ} {q : ℝ} (hq : 0 ≤ q)
    (hW : ∀ i, ∑ j, |W i j| ≤ q) (k : ℕ) : MultiStepCert W k (q ^ k) := by
  intro ds hl hu v
  induction ds generalizing k with
  | nil => simp only [List.length_nil] at hl; subst hl; simp [diagChain]
  | cons δ ds ih =>
      simp only [List.length_cons] at hl
      have hδ := hu δ (List.mem_cons_self ..)
      have hrest := ih (k - 1) (by omega) (fun δ' h => hu δ' (List.mem_cons_of_mem _ h))
      change ‖diagStep W δ (diagChain W ds v)‖ ≤ _
      refine (pi_norm_le_iff_of_nonneg (mul_nonneg (pow_nonneg hq _) (norm_nonneg _))).2
        fun i => ?_
      rw [Real.norm_eq_abs]
      unfold diagStep
      have hw : ∀ j, |diagChain W ds v j| ≤ ‖diagChain W ds v‖ := fun j => by
        have := norm_le_pi_norm (diagChain W ds v) j
        rwa [Real.norm_eq_abs] at this
      have hs : |∑ j, W i j * diagChain W ds v j| ≤ q * ‖diagChain W ds v‖ := by
        refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
        calc ∑ j, |W i j * diagChain W ds v j| ≤ ∑ j, |W i j| * ‖diagChain W ds v‖ :=
              Finset.sum_le_sum fun j _ => by
                rw [abs_mul]; exact mul_le_mul_of_nonneg_left (hw j) (abs_nonneg _)
          _ = (∑ j, |W i j|) * ‖diagChain W ds v‖ := by rw [Finset.sum_mul]
          _ ≤ q * ‖diagChain W ds v‖ := mul_le_mul_of_nonneg_right (hW i) (norm_nonneg _)
      rw [abs_mul, abs_of_nonneg (hδ i).1]
      calc δ i * |∑ j, W i j * diagChain W ds v j| ≤ 1 * (q * ‖diagChain W ds v‖) :=
            mul_le_mul (hδ i).2 hs (abs_nonneg _) zero_le_one
        _ ≤ q * (q ^ (k - 1) * ‖v‖) := by
            rw [one_mul]; exact mul_le_mul_of_nonneg_left hrest hq
        _ = q ^ k * ‖v‖ := by
            rw [← mul_assoc, ← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ k)]

/-! ## The bundled certificate -/

/-- **reservoir_configuration_certified.** Under the row-sum certificate q < 1 and the input
    bound p: echo-state property (qᵗ forgetting), bounded-perturbation response, fading memory
    and a Lipschitz read-out. A configuration that does not meet any of the certificates
    (such as the registered dense reservoir) gets none of these from this theorem. -/
theorem reservoir_configuration_certified {n m : ℕ} {W : Fin n → Fin n → ℝ}
    {Win : Fin n → Fin m → ℝ} {q p : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1)
    (hW : ∀ i, ∑ j, |W i j| ≤ q) (hp : 0 ≤ p) (hWin : ∀ i, ∑ k, |Win i k| ≤ p) :
    (∀ z x₀ y₀ t, ‖resTraj W Win z x₀ t - resTraj W Win z y₀ t‖ ≤ q ^ t * ‖x₀ - y₀‖) ∧
      (∀ (z z' : ℕ → Fin m → ℝ) (Δ : ℝ), (∀ t, ‖z t - z' t‖ ≤ Δ) → ∀ x₀ y₀ t,
        ‖resTraj W Win z x₀ t - resTraj W Win z' y₀ t‖ ≤ max ‖x₀ - y₀‖ (p * Δ / (1 - q))) ∧
      (∀ (z z' : ℕ → Fin m → ℝ) (s : ℕ), (∀ t, s ≤ t → z t = z' t) → 1 ≤ s → ∀ x₀ y₀ k,
        ‖resTraj W Win z x₀ (s + k) - resTraj W Win z' y₀ (s + k)‖ ≤ 2 * q ^ k) ∧
      ∀ w x y : Fin n → ℝ, |resReadout w x - resReadout w y| ≤ (∑ i, |w i|) * ‖x - y‖ :=
  ⟨fun z x₀ y₀ t => resStep_initial_state_decay hq0 hW Win z x₀ y₀ t,
    fun _ _ _ hz x₀ y₀ t => reservoir_input_perturbation_bound hq0 hq1 hW hp hWin hz x₀ y₀ t,
    fun _ _ _ hz hs x₀ y₀ k => (reservoir_fading_memory hq0 hW hz x₀ y₀ k).2 hs,
    reservoir_readout_lipschitz⟩

/-! ## Memory capacity -/

section Capacity

open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The k-th memory capacity: the squared norm of the projection of the (unit) target eₖ onto
    the read-out space K, i.e. the R² of the optimal linear read-out. -/
noncomputable def memCap (K : Submodule ℝ E) [K.HasOrthogonalProjection] {ι : Type*}
    (e : ι → E) (k : ι) : ℝ :=
  ‖K.orthogonalProjectionOnto (e k)‖ ^ 2

/-- **memory_capacity_bound.** For orthonormal targets and a finite-dimensional read-out space,
    Σₖ Cₖ ≤ dim K (Bessel's inequality applied to an orthonormal basis of K). -/
theorem memory_capacity_bound (K : Submodule ℝ E) [FiniteDimensional ℝ K] {ι : Type*}
    {e : ι → E} (he : Orthonormal ℝ e) (s : Finset ι) :
    ∑ k ∈ s, memCap K e k ≤ Module.finrank ℝ K := by
  set b := stdOrthonormalBasis ℝ K
  have hk : ∀ k, memCap K e k = ∑ j, ⟪(b j : E), e k⟫ ^ 2 := by
    intro k
    unfold memCap
    rw [← b.sum_sq_norm_inner_right]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Submodule.inner_orthogonalProjectionOnto_eq_of_mem_left, Real.norm_eq_abs, sq_abs]
  have hb : ∀ j, ∑ k ∈ s, ⟪(b j : E), e k⟫ ^ 2 ≤ 1 := by
    intro j
    have h := he.sum_inner_products_le (x := (b j : E)) (s := s)
    have hn : ‖(b j : E)‖ = 1 := by
      exact (Submodule.norm_coe (b j)).trans (b.orthonormal.1 j)
    rw [hn, one_pow] at h
    refine le_trans (le_of_eq ?_) h
    exact Finset.sum_congr rfl fun k _ => by rw [Real.norm_eq_abs, sq_abs, real_inner_comm]
  calc ∑ k ∈ s, memCap K e k = ∑ j, ∑ k ∈ s, ⟪(b j : E), e k⟫ ^ 2 := by
        simp_rw [hk]
        exact Finset.sum_comm
    _ ≤ ∑ _j : Fin (Module.finrank ℝ K), (1 : ℝ) := Finset.sum_le_sum fun j _ => hb j
    _ = Module.finrank ℝ K := by simp

/-- With K spanned by the N reservoir state signals r₁, …, r_N: Σₖ Cₖ ≤ N. -/
theorem memory_capacity_le_card {N : ℕ} (K : Submodule ℝ E) [FiniteDimensional ℝ K]
    (r : Fin N → E) (hK : K = Submodule.span ℝ (Set.range r)) {ι : Type*} {e : ι → E}
    (he : Orthonormal ℝ e) (s : Finset ι) : ∑ k ∈ s, memCap K e k ≤ N := by
  refine le_trans (memory_capacity_bound K he s) ?_
  have h := finrank_range_le_card (R := ℝ) r
  rw [Fintype.card_fin] at h
  subst hK
  exact_mod_cast h

end Capacity

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.resStep_input_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_input_lipschitz

/-- info: 'Apgi.resStep_noise_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_noise_lipschitz

/-- info: 'Apgi.resStep_joint_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_joint_lipschitz

/-- info: 'Apgi.reservoir_readout_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reservoir_readout_lipschitz

/-- info: 'Apgi.reservoir_input_perturbation_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reservoir_input_perturbation_bound

/-- info: 'Apgi.reservoir_fading_memory' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reservoir_fading_memory

/-- info: 'Apgi.resStep_component_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_component_bound

/-- info: 'Apgi.resStep_weighted_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_weighted_contraction

/-- info: 'Apgi.resStep_weighted_l2_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_weighted_l2_contraction

/-- info: 'Apgi.tanh_sub_eq_mul' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.tanh_sub_eq_mul

/-- info: 'Apgi.resStep_diff_diag' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resStep_diff_diag

/-- info: 'Apgi.resTraj_diff_chain' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.resTraj_diff_chain

/-- info: 'Apgi.reservoir_multistep_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reservoir_multistep_contraction

/-- info: 'Apgi.reservoir_multistep_echo_state' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reservoir_multistep_echo_state

/-- info: 'Apgi.rowSum_multiStepCert' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.rowSum_multiStepCert

/-- info: 'Apgi.reservoir_configuration_certified' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reservoir_configuration_certified

/-- info: 'Apgi.memory_capacity_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.memory_capacity_bound

/-- info: 'Apgi.memory_capacity_le_card' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.memory_capacity_le_card
