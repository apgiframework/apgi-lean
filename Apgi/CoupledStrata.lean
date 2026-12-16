module

public import Apgi.SmallGain
public import Apgi.Strata

/-!
# Coupled strata L0–L4 (CL-55)

The SSOT specifies each stratum's integrator (EQ-MS-3), the Level-1 reset (EQ-RESET-2) and a
bounded hierarchical relaxation target (EQ-MS-4), but no closed coupled L0–L4 law. This module
proves what follows for one explicit coupling and marks the rest as proposed.

**Boundary semantics.** Integrators exist on all five strata; thresholds and ignition only on
L1–L4. The threshold index `Fin 4` maps onto exactly the levels of the ignition model
(`strataBoundary_wellDefined`), so no threshold or ignition state is ever attached to L0.

**Bottom-up cascade.** Level 0 integrates the external input; level ℓ ≥ 1 integrates the scaled
output cₗ·G_{ℓ−1} of the level below (`coupledStrataStep`). Compatible boxes are invariant
(`coupledStrataStep_preserves_bounds`), also under asynchronous updates in which any subset of
levels updates at each epoch (`strata_async_invariant`). The difference dynamics have a
non-negative lower-bidiagonal gain matrix (`strata_gain_matrix_nonneg`); geometric weights
K^ℓ certify it with q = max_ℓ(1 − λ_ℓ + λ_ℓ|c_ℓ|/K) (`strata_small_gain_certificate`), and such
K, q < 1 always exist when every λ_ℓ > 0 (`strata_cascade_certificate_exists`), so two cascades
under the same input converge geometrically (`strata_epoch_contraction`). Top-down precision
coupling (EQ-LOOP-1) adds entries above the diagonal; it is *not* covered: a certificate for it
would be an additional hypothesis.

**Proposed hierarchical threshold (EQ-MS-6, Proposed).** θ_ℓ relaxes toward the EQ-MS-4
target θ₀,ℓ(t) ∈ [θ₀,ℓ/2, 3θ₀,ℓ/2] with the existing exact decay and floor:
θ_ℓ' = max(θ_floor, θ₀,ℓ(t) + q_ℓ(θ_ℓ − θ₀,ℓ(t)) + q_ℓF_ℓ). With |F_ℓ| ≤ M_ℓ it stays within
θ₀,ℓ/2 + q_ℓM_ℓ/(1 − q_ℓ) of θ₀,ℓ (`hierarchical_threshold_bounded`). This law is a proposed
extension, not an SSOT equation. `coupled_L0_L4_stability` assembles the five integrators and
four thresholds into one invariant.
-/

@[expose] public section

namespace Apgi

open Set

/-! ## Boundary semantics -/

/-- The four levels that carry thresholds and ignition: L1–L4. -/
def ignLevel : Fin 4 → Level
  | 0 => .L1
  | 1 => .L2
  | 2 => .L3
  | 3 => .L4

/-- **strataBoundary_wellDefined.** The threshold index is injective, every indexed level is in
    the ignition model, and every level of the ignition model is indexed; L0 never is. -/
theorem strataBoundary_wellDefined :
    Function.Injective ignLevel ∧ (∀ k, (ignLevel k).inIgnitionModel) ∧
      (∀ ℓ : Level, ℓ.inIgnitionModel → ∃ k, ignLevel k = ℓ) ∧ ∀ k, ignLevel k ≠ .L0 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro a b h
    fin_cases a <;> fin_cases b <;> simp_all [ignLevel]
  · intro k
    fin_cases k <;> simp [ignLevel, Level.inIgnitionModel, Level.idx]
  · intro ℓ h
    cases ℓ
    · exact absurd h L0_outside_ignition_model
    · exact ⟨0, rfl⟩
    · exact ⟨1, rfl⟩
    · exact ⟨2, rfl⟩
    · exact ⟨3, rfl⟩
  · intro k
    fin_cases k <;> simp [ignLevel]

/-! ## The bottom-up cascade -/

/-- The level below i (meaningful for i ≠ 0). -/
def finBelow {n : ℕ} (i : Fin n) : Fin n := ⟨i.val - 1, lt_of_le_of_lt (Nat.sub_le _ _) i.isLt⟩

/-- The input of level i: the external input at level 0, cᵢ·G_{i−1} above. -/
noncomputable def strataInput {n : ℕ} (c : Fin n → ℝ) (x₀ : ℝ) (G : Fin n → ℝ) (i : Fin n) :
    ℝ :=
  if i.val = 0 then x₀ else c i * G (finBelow i)

/-- One synchronous step of the coupled integrators (EQ-MS-3 leak with coupled inputs). -/
noncomputable def coupledStrataStep {n : ℕ} (lam c : Fin n → ℝ) (x₀ : ℝ) (G : Fin n → ℝ) :
    Fin n → ℝ :=
  fun i => (1 - lam i) * G i + lam i * strataInput c x₀ G i

/-- Box compatibility: the external input fits level 0, and cᵢ maps the box of level i − 1 into
    the box of level i. -/
structure StrataCompat {n : ℕ} (c a b : Fin n → ℝ) (x₀ : ℝ) : Prop where
  input : ∀ i : Fin n, i.val = 0 → x₀ ∈ Icc (a i) (b i)
  coupling : ∀ i : Fin n, i.val ≠ 0 → ∀ y ∈ Icc (a (finBelow i)) (b (finBelow i)),
    c i * y ∈ Icc (a i) (b i)

theorem strataInput_mem {n : ℕ} {c a b G : Fin n → ℝ} {x₀ : ℝ} (hc : StrataCompat c a b x₀)
    (hG : MsBox a b G) (i : Fin n) : strataInput c x₀ G i ∈ Icc (a i) (b i) := by
  unfold strataInput
  split_ifs with h
  · exact hc.input i h
  · exact hc.coupling i h _ (hG (finBelow i))

/-- **coupledStrataStep_preserves_bounds.** Compatible boxes are invariant. -/
theorem coupledStrataStep_preserves_bounds {n : ℕ} {lam c a b G : Fin n → ℝ} {x₀ : ℝ}
    (hl : ∀ i, lam i ∈ Icc (0 : ℝ) 1) (hc : StrataCompat c a b x₀) (hG : MsBox a b G) :
    MsBox a b (coupledStrataStep lam c x₀ G) := by
  intro i
  have e : coupledStrataStep lam c x₀ G i = G i + lam i * (strataInput c x₀ G i - G i) := by
    unfold coupledStrataStep
    ring
  rw [e]
  exact convex_update_mem_Icc (hG i) (strataInput_mem hc hG i) (hl i).1 (hl i).2

/-- Symmetric boxes [−Mᵢ, Mᵢ] are compatible when |x₀| ≤ M₀ and |cᵢ|·M_{i−1} ≤ Mᵢ. -/
theorem strataCompat_symmetric {n : ℕ} {c M : Fin n → ℝ} {x₀ : ℝ}
    (h0 : ∀ i : Fin n, i.val = 0 → |x₀| ≤ M i)
    (hM : ∀ i : Fin n, i.val ≠ 0 → |c i| * M (finBelow i) ≤ M i) :
    StrataCompat c (fun i => -M i) M x₀ := by
  refine ⟨fun i hi => abs_le.1 (h0 i hi), fun i hi y hy => ?_⟩
  have hy' : |y| ≤ M (finBelow i) := abs_le.2 hy
  have : |c i * y| ≤ M i := by
    rw [abs_mul]
    exact le_trans (mul_le_mul_of_nonneg_left hy' (abs_nonneg _)) (hM i hi)
  exact abs_le.1 this

/-- **strata_async_invariant.** Asynchronous epochs: at step t only the levels with
    upd t i = true update. Compatible boxes are invariant for every update schedule. -/
noncomputable def asyncStrataTraj {n : ℕ} (lam c : Fin n → ℝ) (x₀ : ℕ → ℝ)
    (upd : ℕ → Fin n → Bool) (G₀ : Fin n → ℝ) : ℕ → Fin n → ℝ
  | 0 => G₀
  | t + 1 => fun i =>
      if upd t i then coupledStrataStep lam c (x₀ t) (asyncStrataTraj lam c x₀ upd G₀ t) i
      else asyncStrataTraj lam c x₀ upd G₀ t i

theorem strata_async_invariant {n : ℕ} {lam c a b G₀ : Fin n → ℝ} {x₀ : ℕ → ℝ}
    (upd : ℕ → Fin n → Bool) (hl : ∀ i, lam i ∈ Icc (0 : ℝ) 1)
    (hc : ∀ t, StrataCompat c a b (x₀ t)) (hG₀ : MsBox a b G₀) (t : ℕ) :
    MsBox a b (asyncStrataTraj lam c x₀ upd G₀ t) := by
  induction t with
  | zero => exact hG₀
  | succ t ih =>
      intro i
      change (if upd t i then coupledStrataStep lam c (x₀ t) _ i else _) ∈ _
      split_ifs
      · exact coupledStrataStep_preserves_bounds hl (hc t) ih i
      · exact ih i

/-! ## Gain matrix and small-gain certificate of the cascade -/

/-- The difference gain matrix: 1 − λᵢ on the diagonal, λᵢ|cᵢ| at (i, i − 1). -/
noncomputable def strataGain {n : ℕ} (lam c : Fin n → ℝ) : Fin n → Fin n → ℝ :=
  fun i j => (if j = i then 1 - lam i else 0) +
    (if i.val ≠ 0 ∧ j = (finBelow i) then lam i * |c i| else 0)

/-- **strata_gain_matrix_nonneg.** -/
theorem strata_gain_matrix_nonneg {n : ℕ} {lam : Fin n → ℝ} (hl : ∀ i, lam i ∈ Icc (0 : ℝ) 1)
    (c : Fin n → ℝ) (i j : Fin n) : 0 ≤ strataGain lam c i j := by
  unfold strataGain
  have h1 : 0 ≤ 1 - lam i := by linarith [(hl i).2]
  have h2 : 0 ≤ lam i * |c i| := mul_nonneg (hl i).1 (abs_nonneg _)
  split_ifs <;> linarith

/-- Σⱼ Aᵢⱼ·dⱼ = (1 − λᵢ)dᵢ + [i ≠ 0]·λᵢ|cᵢ|·d_{i−1}. -/
theorem strataGain_sum {n : ℕ} (lam c d : Fin n → ℝ) (i : Fin n) :
    ∑ j, strataGain lam c i j * d j =
      (1 - lam i) * d i + (if i.val ≠ 0 then lam i * |c i| * d (finBelow i) else 0) := by
  unfold strataGain
  simp only [add_mul, Finset.sum_add_distrib, ite_mul, zero_mul]
  rw [Finset.sum_ite_eq' Finset.univ i, ite_eq_left_of_eq_true _ _ (eq_true (Finset.mem_univ _))]
  by_cases h : i.val = 0
  · simp [h]
  · simp only [h, ne_eq, not_false_eq_true, true_and, Finset.sum_ite_eq', Finset.mem_univ,
      ite_true]

/-- The cascade obeys the componentwise gain inequality. -/
theorem coupledStrataStep_gain_inequality {n : ℕ} {lam : Fin n → ℝ}
    (hl : ∀ i, lam i ∈ Icc (0 : ℝ) 1) (c : Fin n → ℝ) (x₀ : ℝ) (G H : Fin n → ℝ) (i : Fin n) :
    |coupledStrataStep lam c x₀ G i - coupledStrataStep lam c x₀ H i| ≤
      ∑ j, strataGain lam c i j * |G j - H j| := by
  rw [strataGain_sum]
  have h1 : 0 ≤ 1 - lam i := by linarith [(hl i).2]
  unfold coupledStrataStep strataInput
  by_cases h : i.val = 0
  · simp only [h, ite_true]
    rw [show (1 - lam i) * G i + lam i * x₀ - ((1 - lam i) * H i + lam i * x₀) =
      (1 - lam i) * (G i - H i) by ring, abs_mul, abs_of_nonneg h1]
    simp
  · simp only [h, ite_false, ne_eq, not_false_eq_true, ite_true]
    rw [show (1 - lam i) * G i + lam i * (c i * G (finBelow i)) -
        ((1 - lam i) * H i + lam i * (c i * H (finBelow i))) =
        (1 - lam i) * (G i - H i) + lam i * c i * (G (finBelow i) - H (finBelow i)) by ring]
    refine le_trans (abs_add_le _ _) (le_of_eq ?_)
    rw [abs_mul, abs_of_nonneg h1, abs_mul, abs_mul, abs_of_nonneg (hl i).1]

/-- **strata_small_gain_certificate.** Weights K^ℓ (K > 0) certify the cascade with any q such
    that 1 − λ_ℓ + λ_ℓ|c_ℓ|/K ≤ q on every level. -/
theorem strata_small_gain_certificate {n : ℕ} {lam c : Fin n → ℝ} {K q : ℝ} (hK : 0 < K)
    (hl : ∀ i, lam i ∈ Icc (0 : ℝ) 1) (hq : ∀ i, 1 - lam i + lam i * |c i| / K ≤ q) :
    GainCert (strataGain lam c) (fun i => K ^ i.val) q := by
  refine ⟨strata_gain_matrix_nonneg hl c, fun i => pow_pos hK _, fun i => ?_⟩
  rw [strataGain_sum]
  have hli := (hl i).1
  have hcK : 0 ≤ lam i * |c i| / K := div_nonneg (mul_nonneg hli (abs_nonneg _)) hK.le
  have hKi : 0 < K ^ i.val := pow_pos hK _
  by_cases h : i.val = 0
  · simp only [h, ne_eq, not_true_eq_false, ite_false, add_zero, pow_zero]
    nlinarith [hq i]
  · simp only [h, ne_eq, not_false_eq_true, ite_true]
    have hb : (finBelow i).val + 1 = i.val := by simp [finBelow]; omega
    have e : K ^ i.val = K ^ (finBelow i).val * K := by rw [← hb, pow_succ]
    have hKb : 0 < K ^ (finBelow i).val := pow_pos hK _
    have e2 : lam i * |c i| * K ^ (finBelow i).val = lam i * |c i| / K * K ^ i.val := by
      rw [e]
      field_simp
    rw [e2]
    nlinarith [mul_le_mul_of_nonneg_right (hq i) hKi.le]

/-- For every λ_ℓ ∈ [λ_min, 1] with λ_min > 0 and |c_ℓ| ≤ c_max there are K > 0 and
    q = 1 − λ_min/2 < 1 certifying the cascade. -/
theorem strata_cascade_certificate_exists {n : ℕ} {lam c : Fin n → ℝ} {lmin cmax : ℝ}
    (hlmin : 0 < lmin) (hl : ∀ i, lam i ∈ Icc lmin 1) (hc : ∀ i, |c i| ≤ cmax) :
    ∃ K : ℝ, 0 < K ∧ GainCert (strataGain lam c) (fun i => K ^ i.val) (1 - lmin / 2) ∧
      1 - lmin / 2 < 1 := by
  have hcmax : 0 ≤ cmax ∨ n = 0 := by
    rcases Nat.eq_zero_or_pos n with h | h
    · exact Or.inr h
    · exact Or.inl (le_trans (abs_nonneg _) (hc ⟨0, h⟩))
  set K := 2 * (|cmax| + 1) with hKdef
  have hK : 0 < K := by positivity
  have hl01 : ∀ i, lam i ∈ Icc (0 : ℝ) 1 := fun i => ⟨le_trans hlmin.le (hl i).1, (hl i).2⟩
  refine ⟨K, hK, strata_small_gain_certificate hK hl01 fun i => ?_, by linarith⟩
  have hci : |c i| / K ≤ 1 / 2 := by
    rw [div_le_iff₀ hK]
    have := hc i
    have : cmax ≤ |cmax| := le_abs_self _
    linarith
  have hli := hl i
  have : lam i * |c i| / K ≤ lam i / 2 := by
    rw [mul_div_assoc]
    nlinarith [hli.1, hlmin]
  linarith [hli.1]

/-- **strata_epoch_contraction.** Two cascades under the same input sequence approach each
    other as qᵗ in the weighted max norm, for any certificate with 0 ≤ q. -/
theorem strata_epoch_contraction {n : ℕ} {lam c : Fin n → ℝ} {K q : ℝ}
    (hl : ∀ i, lam i ∈ Icc (0 : ℝ) 1) (hcert : GainCert (strataGain lam c) (fun i => K ^ i.val) q)
    (hq : 0 ≤ q) (x₀ : ℕ → ℝ) (G H : ℕ → Fin n → ℝ)
    (hG : ∀ t, G (t + 1) = coupledStrataStep lam c (x₀ t) (G t))
    (hH : ∀ t, H (t + 1) = coupledStrataStep lam c (x₀ t) (H t)) (t : ℕ) :
    wnorm (fun i => K ^ i.val) (G t - H t) ≤ q ^ t * wnorm (fun i => K ^ i.val) (G 0 - H 0) :=
  small_gain_exponential_decay hcert hq (fun t i => by
    rw [hG, hH]
    exact coupledStrataStep_gain_inequality hl c (x₀ t) (G t) (H t) i) t

/-! ## Proposed hierarchical threshold dynamics (EQ-MS-6) -/

/-- EQ-MS-6 (Proposed): relax toward the EQ-MS-4 target with exact decay factor q and floor. -/
noncomputable def hierThetaStep (θ₀ κ q θ ρ φ F : ℝ) : ℝ :=
  max θ_floor (msTarget θ₀ κ ρ φ + q * (θ - msTarget θ₀ κ ρ φ) + q * F)

/-- One step: |θ' − θ₀| ≤ q|θ − θ₀| + (1 − q)θ₀/2 + q|F|, for θ_floor ≤ θ₀, θ₀ ≥ 0,
    0 ≤ q ≤ 1. -/
theorem hierThetaStep_bound {θ₀ κ q θ ρ φ F : ℝ} (hθ₀ : 0 ≤ θ₀) (hfl : θ_floor ≤ θ₀)
    (hq0 : 0 ≤ q) (hq1 : q ≤ 1) :
    |hierThetaStep θ₀ κ q θ ρ φ F - θ₀| ≤ q * |θ - θ₀| + ((1 - q) * (θ₀ / 2) + q * |F|) := by
  set T := msTarget θ₀ κ ρ φ
  have hT := msTarget_band hθ₀ κ ρ φ
  have hTd : |T - θ₀| ≤ θ₀ / 2 := abs_le.2 ⟨by linarith [hT.1], by linarith [hT.2]⟩
  have hlin : |T + q * (θ - T) + q * F - θ₀| ≤ q * |θ - θ₀| + ((1 - q) * (θ₀ / 2) + q * |F|) := by
    have e : T + q * (θ - T) + q * F - θ₀ = q * (θ - θ₀) + (1 - q) * (T - θ₀) + q * F := by ring
    rw [e]
    refine le_trans (abs_add_le _ _) ?_
    refine le_trans (add_le_add (abs_add_le _ _) le_rfl) ?_
    rw [abs_mul, abs_mul, abs_mul, abs_of_nonneg hq0, abs_of_nonneg (by linarith : 0 ≤ 1 - q)]
    nlinarith [mul_le_mul_of_nonneg_left hTd (by linarith : (0 : ℝ) ≤ 1 - q)]
  unfold hierThetaStep
  rcases le_total θ_floor (T + q * (θ - T) + q * F) with h | h
  · rw [max_eq_right h]
    exact hlin
  · rw [max_eq_left h]
    refine le_trans ?_ hlin
    rw [abs_of_nonpos (by linarith), abs_of_nonpos (by linarith)]
    linarith

/-- A hierarchical threshold trajectory under precision ratios ρ, phases φ and forcing F. -/
noncomputable def hierThetaTraj (θ₀ κ q : ℝ) (ρ φ F : ℕ → ℝ) (θi : ℝ) : ℕ → ℝ
  | 0 => θi
  | t + 1 => hierThetaStep θ₀ κ q (hierThetaTraj θ₀ κ q ρ φ F θi t) (ρ t) (φ t) (F t)

/-- **hierarchical_threshold_bounded.** With 0 ≤ q < 1, θ_floor ≤ θ₀, |F| ≤ M and
    |θ(0) − θ₀| ≤ R where R = θ₀/2 + qM/(1 − q): |θ(t) − θ₀| ≤ R for every t, for every
    sequence of precision ratios and phases (the EQ-MS-4 clip makes the target bounded). -/
theorem hierarchical_threshold_bounded {θ₀ κ q M θi : ℝ} {ρ φ F : ℕ → ℝ} (hθ₀ : 0 ≤ θ₀)
    (hfl : θ_floor ≤ θ₀) (hq0 : 0 ≤ q) (hq1 : q < 1) (hM : ∀ t, |F t| ≤ M)
    (h₀ : |θi - θ₀| ≤ θ₀ / 2 + q * M / (1 - q)) (t : ℕ) :
    |hierThetaTraj θ₀ κ q ρ φ F θi t - θ₀| ≤ θ₀ / 2 + q * M / (1 - q) := by
  have h1q : 0 < 1 - q := by linarith
  have hb : ∀ t, |hierThetaTraj θ₀ κ q ρ φ F θi (t + 1) - θ₀| ≤
      q * |hierThetaTraj θ₀ κ q ρ φ F θi t - θ₀| + ((1 - q) * (θ₀ / 2) + q * M) := fun t =>
    le_trans (hierThetaStep_bound hθ₀ hfl hq0 hq1.le)
      (add_le_add le_rfl (add_le_add le_rfl (mul_le_mul_of_nonneg_left (hM t) hq0)))
  have hmax := bounded_forcing_le_max (v := fun t => |hierThetaTraj θ₀ κ q ρ φ F θi t - θ₀|)
    hq0 hq1 hb t
  have e : ((1 - q) * (θ₀ / 2) + q * M) / (1 - q) = θ₀ / 2 + q * M / (1 - q) := by
    field_simp
  rw [e] at hmax
  exact le_trans hmax (max_le h₀ le_rfl)

/-- **coupled_L0_L4_stability.** Five coupled integrators (L0–L4, bottom-up cascade with
    asynchronous updates) and four hierarchical thresholds (L1–L4 only) stay in one invariant
    set for every input in the level-0 box, every update schedule, every precision-ratio and
    phase sequence and every forcing bounded by M_ℓ. -/
theorem coupled_L0_L4_stability {lam c a b G₀ : Fin 5 → ℝ} {x₀ : ℕ → ℝ}
    (upd : ℕ → Fin 5 → Bool) (hl : ∀ i, lam i ∈ Icc (0 : ℝ) 1)
    (hc : ∀ t, StrataCompat c a b (x₀ t)) (hG₀ : MsBox a b G₀)
    {θ₀ κ q M θi : Fin 4 → ℝ} {ρ φ F : Fin 4 → ℕ → ℝ} (hθ₀ : ∀ k, 0 ≤ θ₀ k)
    (hfl : ∀ k, θ_floor ≤ θ₀ k) (hq0 : ∀ k, 0 ≤ q k) (hq1 : ∀ k, q k < 1)
    (hM : ∀ k t, |F k t| ≤ M k) (hθi : ∀ k, |θi k - θ₀ k| ≤ θ₀ k / 2 + q k * M k / (1 - q k))
    (t : ℕ) :
    MsBox a b (asyncStrataTraj lam c x₀ upd G₀ t) ∧
      ∀ k, |hierThetaTraj (θ₀ k) (κ k) (q k) (ρ k) (φ k) (F k) (θi k) t - θ₀ k| ≤
        θ₀ k / 2 + q k * M k / (1 - q k) :=
  ⟨strata_async_invariant upd hl hc hG₀ t, fun k =>
    hierarchical_threshold_bounded (hθ₀ k) (hfl k) (hq0 k) (hq1 k) (hM k) (hθi k) t⟩

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.strataBoundary_wellDefined' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strataBoundary_wellDefined

/-- info: 'Apgi.strataInput_mem' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strataInput_mem

/-- info: 'Apgi.coupledStrataStep_preserves_bounds' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.coupledStrataStep_preserves_bounds

/-- info: 'Apgi.strataCompat_symmetric' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strataCompat_symmetric

/-- info: 'Apgi.strata_async_invariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strata_async_invariant

/-- info: 'Apgi.strata_gain_matrix_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strata_gain_matrix_nonneg

/-- info: 'Apgi.strataGain_sum' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strataGain_sum

/-- info: 'Apgi.coupledStrataStep_gain_inequality' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.coupledStrataStep_gain_inequality

/-- info: 'Apgi.strata_small_gain_certificate' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strata_small_gain_certificate

/-- info: 'Apgi.strata_cascade_certificate_exists' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strata_cascade_certificate_exists

/-- info: 'Apgi.strata_epoch_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.strata_epoch_contraction

/-- info: 'Apgi.hierThetaStep_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.hierThetaStep_bound

/-- info: 'Apgi.hierarchical_threshold_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.hierarchical_threshold_bounded

/-- info: 'Apgi.coupled_L0_L4_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.coupled_L0_L4_stability
