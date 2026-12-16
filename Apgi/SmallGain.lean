module

public import Apgi.Certificates
public import Mathlib.MeasureTheory.Integral.Lebesgue.Basic

/-!
# Small-gain machinery and hybrid ignition (CL-53)

CL-53 asks for a closed-loop stability statement for coupled APGI components. The SSOT does
not contain the closed-loop equation, so this module separates what is *machinery* (proved for
every system meeting stated hypotheses) from what is a *proposed extension* (one candidate
feedback law, EQ-FB-1, registered as Proposed).

**Small-gain machinery.** For positive weights w the weighted max norm ‖x‖_w = maxᵢ |xᵢ|/wᵢ
(`wnorm`) is characterised by `weighted_max_norm`. A non-negative gain matrix A with
A·w ≤ q·w componentwise (`GainCert`) certifies that Σⱼ Aᵢⱼ|dⱼ| ≤ qV·wᵢ whenever |dⱼ| ≤ V·wⱼ
(`gain_matrix_certificate`). Any system whose components obey
|xᵢ(t+1) − yᵢ(t+1)| ≤ Σⱼ Aᵢⱼ|xⱼ(t) − yⱼ(t)| contracts in ‖·‖_w by q
(`small_gain_contraction`, `small_gain_exponential_decay`), and one obeying
|xᵢ(t+1)| ≤ Σⱼ Aᵢⱼ|xⱼ(t)| + b·wᵢ stays in the ball max(‖x(0)‖_w, b/(1 − q))
(`small_gain_bounded_input`). These are the discrete small-gain theorems; they say nothing
about APGI until a gain matrix is supplied.

**Proposed feedback (EQ-FB-1).** x̂ᵢ' = (1 − gᵢ − hᵢ)x̂ᵢ + gᵢxᵢ + hᵢ·Σⱼ Pᵢⱼx̂ⱼ with observation
gains gᵢ = ηᵢΠᵢ, broadcast gains hᵢ = βᵢBᵢ, gᵢ, hᵢ ≥ 0, gᵢ + hᵢ ≤ 1 and P row-stochastic.
It is a convex combination, so it preserves any interval holding the observations and the
predictions (`feedback_interval_preserving`), and its gain matrix
Aᵢⱼ = (1 − gᵢ − hᵢ)[i = j] + hᵢPᵢⱼ has row sums 1 − gᵢ, hence `GainCert A 1 (1 − g_min)`
(`apgi_feedback_gain_certificate`): the broadcast coupling does not destroy contraction as long
as every channel keeps a positive observation gain (`apgi_feedback_contraction`). This is a
proposed extension, not a derivation from the SSOT, and it is not the §12.5 Lyapunov rate.

**Hybrid ignition.** The two event branches of the core step differ by at most
(1 − λ)(1 − ρ)|S| in S, e^{−Δt/τ_θ}|δ| in θ and δ_ref in r (`ignition_modes_difference_bound`).
The logistic propensity is |k|/4-Lipschitz and the hazard r·Δt-Lipschitz
(`hazard_probability_lipschitz`). Driving two copies with the same uniform draw, the events
disagree on a set of probability exactly |p(X) − p(Y)| (`coupled_ignition_mismatch_probability`),
so the expected one-step distance is at most L·d + J·|p(X) − p(Y)|
(`expected_transition_contraction`) and at most (L + J·L_p)·d (`hybrid_feedback_stability`).
An expected contraction follows only when L + J·L_p < 1. With a steep propensity (large k) or a
large reset jump J this fails, and the bistability of ignite / not-ignite is preserved: no
global convergence is claimed.
-/

@[expose] public section

namespace Apgi

open MeasureTheory Set

/-! ## 1. The weighted max norm -/

/-- ‖x‖_w = maxᵢ |xᵢ|/wᵢ (0 for n = 0). -/
noncomputable def wnorm {n : ℕ} (w x : Fin n → ℝ) : ℝ := ⨆ i, |x i| / w i

theorem wnorm_nonneg {n : ℕ} {w : Fin n → ℝ} (hw : ∀ i, 0 < w i) (x : Fin n → ℝ) :
    0 ≤ wnorm w x :=
  Real.iSup_nonneg fun i => div_nonneg (abs_nonneg _) (hw i).le

/-- **weighted_max_norm.** |xᵢ| ≤ ‖x‖_w·wᵢ for every i, and ‖x‖_w is the least V ≥ 0 with
    this property. -/
theorem weighted_max_norm {n : ℕ} {w : Fin n → ℝ} (hw : ∀ i, 0 < w i) (x : Fin n → ℝ) :
    (∀ i, |x i| ≤ wnorm w x * w i) ∧
      ∀ V, 0 ≤ V → (∀ i, |x i| ≤ V * w i) → wnorm w x ≤ V := by
  refine ⟨fun i => ?_, fun V hV h => Real.iSup_le (fun i => ?_) hV⟩
  · have := le_ciSup (Set.finite_range fun i => |x i| / w i).bddAbove i
    rwa [div_le_iff₀ (hw i)] at this
  · rw [div_le_iff₀ (hw i)]
    exact h i

/-! ## 2. Gain-matrix certificates and the small-gain theorems -/

/-- A non-negative gain matrix A, positive weights w and A·w ≤ q·w componentwise. -/
def GainCert {n : ℕ} (A : Fin n → Fin n → ℝ) (w : Fin n → ℝ) (q : ℝ) : Prop :=
  (∀ i j, 0 ≤ A i j) ∧ (∀ i, 0 < w i) ∧ ∀ i, ∑ j, A i j * w j ≤ q * w i

/-- **gain_matrix_certificate.** |dⱼ| ≤ V·wⱼ for every j gives Σⱼ Aᵢⱼ|dⱼ| ≤ qV·wᵢ. -/
theorem gain_matrix_certificate {n : ℕ} {A : Fin n → Fin n → ℝ} {w : Fin n → ℝ} {q V : ℝ}
    (hc : GainCert A w q) (hV : 0 ≤ V) {d : Fin n → ℝ} (hd : ∀ j, |d j| ≤ V * w j) (i : Fin n) :
    ∑ j, A i j * |d j| ≤ q * V * w i := by
  calc ∑ j, A i j * |d j| ≤ ∑ j, A i j * (V * w j) :=
        Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hd j) (hc.1 i j)
    _ = V * ∑ j, A i j * w j := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun j _ => by ring
    _ ≤ V * (q * w i) := mul_le_mul_of_nonneg_left (hc.2.2 i) hV
    _ = q * V * w i := by ring

/-- One step of the componentwise gain inequality contracts the weighted norm by q. -/
theorem small_gain_step {n : ℕ} {A : Fin n → Fin n → ℝ} {w : Fin n → ℝ} {q : ℝ}
    (hc : GainCert A w q) (hq : 0 ≤ q) {d d' : Fin n → ℝ}
    (h : ∀ i, |d' i| ≤ ∑ j, A i j * |d j|) : wnorm w d' ≤ q * wnorm w d := by
  have hw := hc.2.1
  have hV := wnorm_nonneg hw d
  refine (weighted_max_norm hw d').2 _ (mul_nonneg hq hV) fun i => ?_
  exact le_trans (h i) (gain_matrix_certificate hc hV (weighted_max_norm hw d).1 i)

/-- **small_gain_contraction.** A map F with |F(x)ᵢ − F(y)ᵢ| ≤ Σⱼ Aᵢⱼ|xⱼ − yⱼ| and a gain
    certificate with q < 1 is a q-contraction in ‖·‖_w. -/
theorem small_gain_contraction {n : ℕ} {A : Fin n → Fin n → ℝ} {w : Fin n → ℝ} {q : ℝ}
    (hc : GainCert A w q) (hq : 0 ≤ q) {F : (Fin n → ℝ) → Fin n → ℝ}
    (hF : ∀ x y i, |F x i - F y i| ≤ ∑ j, A i j * |x j - y j|) (x y : Fin n → ℝ) :
    wnorm w (F x - F y) ≤ q * wnorm w (x - y) :=
  small_gain_step hc hq fun i => by simpa using hF x y i

/-- **small_gain_exponential_decay.** Two trajectories obeying the gain inequality step by step
    approach each other as qᵗ in ‖·‖_w. -/
theorem small_gain_exponential_decay {n : ℕ} {A : Fin n → Fin n → ℝ} {w : Fin n → ℝ} {q : ℝ}
    (hc : GainCert A w q) (hq : 0 ≤ q) {x y : ℕ → Fin n → ℝ}
    (h : ∀ t i, |x (t + 1) i - y (t + 1) i| ≤ ∑ j, A i j * |x t j - y t j|) (t : ℕ) :
    wnorm w (x t - y t) ≤ q ^ t * wnorm w (x 0 - y 0) := by
  induction t with
  | zero => simp
  | succ t ih =>
      have hs := small_gain_step hc hq (d := x t - y t) (d' := x (t + 1) - y (t + 1))
        (fun i => by simpa using h t i)
      calc wnorm w (x (t + 1) - y (t + 1)) ≤ q * wnorm w (x t - y t) := hs
        _ ≤ q * (q ^ t * wnorm w (x 0 - y 0)) := mul_le_mul_of_nonneg_left ih hq
        _ = q ^ (t + 1) * wnorm w (x 0 - y 0) := by ring

/-- **small_gain_bounded_input.** |xᵢ(t+1)| ≤ Σⱼ Aᵢⱼ|xⱼ(t)| + b·wᵢ with q < 1 and b ≥ 0 keeps
    ‖x(t)‖_w ≤ max(‖x(0)‖_w, b/(1 − q)) for every t. -/
theorem small_gain_bounded_input {n : ℕ} {A : Fin n → Fin n → ℝ} {w : Fin n → ℝ} {q b : ℝ}
    (hc : GainCert A w q) (hq0 : 0 ≤ q) (hq1 : q < 1) (hb : 0 ≤ b) {x : ℕ → Fin n → ℝ}
    (h : ∀ t i, |x (t + 1) i| ≤ ∑ j, A i j * |x t j| + b * w i) (t : ℕ) :
    wnorm w (x t) ≤ max (wnorm w (x 0)) (b / (1 - q)) := by
  have hw := hc.2.1
  refine bounded_forcing_le_max (v := fun t => wnorm w (x t)) hq0 hq1 (fun t => ?_) t
  have hV := wnorm_nonneg hw (x t)
  refine (weighted_max_norm hw (x (t + 1))).2 _ (by positivity) fun i => ?_
  have := gain_matrix_certificate hc hV (weighted_max_norm hw (x t)).1 i
  calc |x (t + 1) i| ≤ ∑ j, A i j * |x t j| + b * w i := h t i
    _ ≤ q * wnorm w (x t) * w i + b * w i := by linarith
    _ = (q * wnorm w (x t) + b) * w i := by ring

/-! ## 3. Proposed feedback law EQ-FB-1 -/

/-- EQ-FB-1 (Proposed): x̂ᵢ' = (1 − gᵢ − hᵢ)x̂ᵢ + gᵢxᵢ + hᵢ Σⱼ Pᵢⱼx̂ⱼ. -/
noncomputable def fbStep {n : ℕ} (g h : Fin n → ℝ) (P : Fin n → Fin n → ℝ) (x xhat : Fin n → ℝ) :
    Fin n → ℝ :=
  fun i => (1 - g i - h i) * xhat i + g i * x i + h i * ∑ j, P i j * xhat j

/-- Hypotheses of EQ-FB-1: gᵢ, hᵢ ≥ 0, gᵢ + hᵢ ≤ 1, P non-negative and row-stochastic. -/
structure FbAdmissible {n : ℕ} (g h : Fin n → ℝ) (P : Fin n → Fin n → ℝ) : Prop where
  g_nonneg : ∀ i, 0 ≤ g i
  h_nonneg : ∀ i, 0 ≤ h i
  gh_le : ∀ i, g i + h i ≤ 1
  P_nonneg : ∀ i j, 0 ≤ P i j
  P_row : ∀ i, ∑ j, P i j = 1

theorem stochastic_mem_Icc {n : ℕ} {P : Fin n → Fin n → ℝ} (hP0 : ∀ i j, 0 ≤ P i j)
    (hP1 : ∀ i, ∑ j, P i j = 1) {a b : ℝ} {y : Fin n → ℝ} (hy : ∀ j, y j ∈ Icc a b) (i : Fin n) :
    ∑ j, P i j * y j ∈ Icc a b := by
  constructor
  · calc a = ∑ j, P i j * a := by rw [← Finset.sum_mul, hP1 i, one_mul]
      _ ≤ ∑ j, P i j * y j :=
          Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hy j).1 (hP0 i j)
  · calc ∑ j, P i j * y j ≤ ∑ j, P i j * b :=
          Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hy j).2 (hP0 i j)
      _ = b := by rw [← Finset.sum_mul, hP1 i, one_mul]

/-- **feedback_interval_preserving.** EQ-FB-1 is a convex combination: observations and
    predictions in [a, b] give predictions in [a, b]. -/
theorem feedback_interval_preserving {n : ℕ} {g h : Fin n → ℝ} {P : Fin n → Fin n → ℝ}
    (hA : FbAdmissible g h P) {a b : ℝ} {x xhat : Fin n → ℝ} (hx : ∀ i, x i ∈ Icc a b)
    (hxh : ∀ i, xhat i ∈ Icc a b) (i : Fin n) : fbStep g h P x xhat i ∈ Icc a b := by
  have hm := stochastic_mem_Icc hA.P_nonneg hA.P_row hxh i
  have hk : 0 ≤ 1 - g i - h i := by linarith [hA.gh_le i]
  have hg := hA.g_nonneg i
  have hh := hA.h_nonneg i
  unfold fbStep
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left (hxh i).1 hk, mul_le_mul_of_nonneg_left (hx i).1 hg,
      mul_le_mul_of_nonneg_left hm.1 hh]
  · nlinarith [mul_le_mul_of_nonneg_left (hxh i).2 hk, mul_le_mul_of_nonneg_left (hx i).2 hg,
      mul_le_mul_of_nonneg_left hm.2 hh]

/-- The gain matrix of EQ-FB-1: Aᵢⱼ = (1 − gᵢ − hᵢ)[i = j] + hᵢPᵢⱼ. -/
noncomputable def fbGain {n : ℕ} (g h : Fin n → ℝ) (P : Fin n → Fin n → ℝ) :
    Fin n → Fin n → ℝ :=
  fun i j => (if i = j then 1 - g i - h i else 0) + h i * P i j

/-- The difference of two EQ-FB-1 steps with the same observations obeys the gain inequality. -/
theorem fbStep_gain_inequality {n : ℕ} {g h : Fin n → ℝ} {P : Fin n → Fin n → ℝ}
    (hA : FbAdmissible g h P) (x xhat yhat : Fin n → ℝ) (i : Fin n) :
    |fbStep g h P x xhat i - fbStep g h P x yhat i| ≤
      ∑ j, fbGain g h P i j * |xhat j - yhat j| := by
  have hk : 0 ≤ 1 - g i - h i := by linarith [hA.gh_le i]
  have e : fbStep g h P x xhat i - fbStep g h P x yhat i =
      (1 - g i - h i) * (xhat i - yhat i) + h i * ∑ j, P i j * (xhat j - yhat j) := by
    have hd : ∑ j, P i j * xhat j - ∑ j, P i j * yhat j = ∑ j, P i j * (xhat j - yhat j) := by
      rw [← Finset.sum_sub_distrib]
      simp [mul_sub]
    unfold fbStep
    rw [← hd]
    ring
  have hs : ∑ j, fbGain g h P i j * |xhat j - yhat j| =
      (1 - g i - h i) * |xhat i - yhat i| + h i * ∑ j, P i j * |xhat j - yhat j| := by
    unfold fbGain
    simp only [add_mul, Finset.sum_add_distrib, ite_mul, zero_mul, Finset.sum_ite_eq,
      Finset.mem_univ, ite_true, mul_assoc, Finset.mul_sum]
  rw [e, hs]
  refine le_trans (abs_add_le _ _) (add_le_add ?_ ?_)
  · rw [abs_mul, abs_of_nonneg hk]
  · rw [abs_mul, abs_of_nonneg (hA.h_nonneg i)]
    refine mul_le_mul_of_nonneg_left ?_ (hA.h_nonneg i)
    refine le_trans (Finset.abs_sum_le_sum_abs _ _) (le_of_eq ?_)
    exact Finset.sum_congr rfl fun j _ => by rw [abs_mul, abs_of_nonneg (hA.P_nonneg i j)]

/-- **apgi_feedback_gain_certificate.** With gᵢ ≥ g_min for every i, the EQ-FB-1 gain matrix
    has a certificate with unit weights and q = 1 − g_min. -/
theorem apgi_feedback_gain_certificate {n : ℕ} {g h : Fin n → ℝ} {P : Fin n → Fin n → ℝ}
    (hA : FbAdmissible g h P) {gmin : ℝ} (hmin : ∀ i, gmin ≤ g i) :
    GainCert (fbGain g h P) (fun _ => 1) (1 - gmin) := by
  refine ⟨fun i j => ?_, fun _ => one_pos, fun i => ?_⟩
  · unfold fbGain
    have hk : 0 ≤ 1 - g i - h i := by linarith [hA.gh_le i]
    have := mul_nonneg (hA.h_nonneg i) (hA.P_nonneg i j)
    split_ifs <;> linarith
  · have hs : ∑ j, fbGain g h P i j * 1 = 1 - g i := by
      unfold fbGain
      simp only [mul_one, Finset.sum_add_distrib, Finset.sum_ite_eq, Finset.mem_univ, ite_true,
        ← Finset.mul_sum, hA.P_row i]
      ring
    rw [hs, mul_one]
    linarith [hmin i]

/-- **apgi_feedback_contraction.** Two EQ-FB-1 prediction trajectories under the same
    observations and gains approach each other as (1 − g_min)ᵗ in the max norm, for
    0 ≤ g_min ≤ 1. Contraction (g_min > 0) needs every channel to keep a positive observation
    gain; the broadcast term alone does not contract. -/
theorem apgi_feedback_contraction {n : ℕ} {g h : Fin n → ℝ} {P : Fin n → Fin n → ℝ}
    (hA : FbAdmissible g h P) {gmin : ℝ} (hmin : ∀ i, gmin ≤ g i) (hg1 : gmin ≤ 1)
    (x : ℕ → Fin n → ℝ) (a b : ℕ → Fin n → ℝ)
    (ha : ∀ t, a (t + 1) = fbStep g h P (x t) (a t))
    (hb : ∀ t, b (t + 1) = fbStep g h P (x t) (b t)) (t : ℕ) :
    wnorm (fun _ => 1) (a t - b t) ≤ (1 - gmin) ^ t * wnorm (fun _ => 1) (a 0 - b 0) :=
  small_gain_exponential_decay (apgi_feedback_gain_certificate hA hmin) (by linarith)
    (fun t i => by rw [ha, hb]; exact fbStep_gain_inequality hA (x t) (a t) (b t) i) t

/-! ## 4. Hybrid ignition -/

/-- **ignition_modes_difference_bound.** The two event branches of the core step at the same
    state and inputs differ by (1 − λ)(1 − ρ)|S| in S, at most e^{−Δt/τ_θ}|δ| in θ, and by
    exactly δ_ref in r. -/
theorem ignition_modes_difference_bound {p : CoreParams} (hρ : p.ρ ∈ Icc (0 : ℝ) 1)
    (hl : p.lam ∈ Icc (0 : ℝ) 1) (s : CoreState) (Sinst C V : ℝ) :
    |(coreStep p s Sinst C V 1).S - (coreStep p s Sinst C V 0).S| =
        (1 - p.lam) * (1 - p.ρ) * |s.S| ∧
      |(coreStep p s Sinst C V 1).θ - (coreStep p s Sinst C V 0).θ| ≤
        Real.exp (-(p.dt / p.τθ)) * |p.δ| ∧
      (coreStep p s Sinst C V 1).r - (coreStep p s Sinst C V 0).r = p.δref := by
  refine ⟨?_, ?_, ?_⟩
  · have e : (coreStep p s Sinst C V 1).S - (coreStep p s Sinst C V 0).S =
        -((1 - p.lam) * (1 - p.ρ) * s.S) := by
      norm_num [coreStep, leakStep]
      ring
    rw [e, abs_neg, abs_mul, abs_of_nonneg (mul_nonneg (by linarith [hl.2])
      (by linarith [hρ.2]))]
  · change |thresholdStep s.θ p.θ₀ p.η C V p.δ 1 p.dt p.τθ -
      thresholdStep s.θ p.θ₀ p.η C V p.δ 0 p.dt p.τθ| ≤ _
    unfold thresholdStep
    rw [max_comm θ_floor, max_comm θ_floor]
    refine le_trans (abs_max_sub_max_le_abs _ _ _) (le_of_eq ?_)
    have e : decayStep (allostaticStep s.θ p.η C V p.δ 1) p.θ₀ p.dt p.τθ -
        decayStep (allostaticStep s.θ p.η C V p.δ 0) p.θ₀ p.dt p.τθ =
        Real.exp (-(p.dt / p.τθ)) * p.δ := by
      unfold decayStep allostaticStep
      ring
    rw [e, abs_mul, abs_of_pos (Real.exp_pos _)]
  · simp only [coreStep]
    ring

/-- The logistic function σ(x) = 1/(1 + e^{−x}). -/
noncomputable def logistic (x : ℝ) : ℝ := 1 / (1 + Real.exp (-x))

theorem logistic_hasDerivAt (x : ℝ) :
    HasDerivAt logistic (Real.exp (-x) / (1 + Real.exp (-x)) ^ 2) x := by
  have hpos : 0 < 1 + Real.exp (-x) := by positivity
  have h1 : HasDerivAt (fun y => 1 + Real.exp (-y)) (-Real.exp (-x)) x := by
    have := ((hasDerivAt_neg x).exp).const_add 1
    simpa using this
  have h2 := h1.inv hpos.ne'
  have e : logistic = fun y => (1 + Real.exp (-y))⁻¹ := by
    funext y
    simp [logistic]
  rw [e]
  convert h2 using 1
  ring

/-- The logistic function is 1/4-Lipschitz (σ' = e^{−x}/(1 + e^{−x})² ≤ 1/4). -/
theorem abs_logistic_sub_le (a b : ℝ) : |logistic a - logistic b| ≤ |a - b| / 4 := by
  have h := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le (f := logistic)
    (f' := fun x => Real.exp (-x) / (1 + Real.exp (-x)) ^ 2) (C := 1 / 4) (s := Set.univ)
    (fun x _ => (logistic_hasDerivAt x).hasDerivWithinAt)
    (fun x _ => by
      have he : 0 < Real.exp (-x) := Real.exp_pos _
      rw [Real.norm_eq_abs, abs_of_pos (by positivity), div_le_iff₀ (by positivity)]
      nlinarith [sq_nonneg (1 - Real.exp (-x))])
    convex_univ (Set.mem_univ b) (Set.mem_univ a)
  simp only [Real.norm_eq_abs] at h
  linarith

theorem ignitionProb_eq_logistic (k S θ : ℝ) : ignitionProb k S θ = logistic (k * (S - θ)) := by
  simp [ignitionProb, logistic, neg_mul]

/-- The propensity is (|k|/4)-Lipschitz in S at fixed θ. -/
theorem ignitionProb_lipschitz (k θ S₁ S₂ : ℝ) :
    |ignitionProb k S₁ θ - ignitionProb k S₂ θ| ≤ |k| / 4 * |S₁ - S₂| := by
  rw [ignitionProb_eq_logistic, ignitionProb_eq_logistic]
  refine le_trans (abs_logistic_sub_le _ _) (le_of_eq ?_)
  rw [show k * (S₁ - θ) - k * (S₂ - θ) = k * (S₁ - S₂) by ring, abs_mul]
  ring

/-- e^{−x} is 1-Lipschitz on [0, ∞). -/
theorem abs_exp_neg_sub_le {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    |Real.exp (-a) - Real.exp (-b)| ≤ |a - b| := by
  have h := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := fun x => Real.exp (-x)) (f' := fun x => -Real.exp (-x)) (C := 1) (s := Ici 0)
    (fun x _ => by simpa using ((hasDerivAt_neg x).exp).hasDerivWithinAt)
    (fun x hx => by
      rw [Real.norm_eq_abs, abs_neg, abs_of_pos (Real.exp_pos _)]
      exact Real.exp_le_one_iff.2 (by linarith [show (0 : ℝ) ≤ x from hx]))
    (convex_Ici 0) hb ha
  simpa [Real.norm_eq_abs] using h

/-- **hazard_probability_lipschitz.** For r, Δt ≥ 0 the hazard 1 − e^{−r·B·Δt} is
    (r·Δt)-Lipschitz on B ≥ 0, and the composite propensity → hazard map is
    (r·Δt·|k|/4)-Lipschitz in S. -/
theorem hazard_probability_lipschitz {r dt : ℝ} (hr : 0 ≤ r) (hdt : 0 ≤ dt) :
    (∀ {B₁ B₂ : ℝ}, 0 ≤ B₁ → 0 ≤ B₂ →
      |hazardProb r B₁ dt - hazardProb r B₂ dt| ≤ r * dt * |B₁ - B₂|) ∧
    ∀ k θ S₁ S₂ : ℝ, |hazardProb r (ignitionProb k S₁ θ) dt - hazardProb r (ignitionProb k S₂ θ) dt|
      ≤ r * dt * (|k| / 4) * |S₁ - S₂| := by
  have hrd : 0 ≤ r * dt := mul_nonneg hr hdt
  have hB : ∀ {B₁ B₂ : ℝ}, 0 ≤ B₁ → 0 ≤ B₂ →
      |hazardProb r B₁ dt - hazardProb r B₂ dt| ≤ r * dt * |B₁ - B₂| := by
    intro B₁ B₂ h₁ h₂
    unfold hazardProb
    have h := abs_exp_neg_sub_le (a := r * B₁ * dt) (b := r * B₂ * dt) (by positivity)
      (by positivity)
    rw [show r * B₁ * dt - r * B₂ * dt = r * dt * (B₁ - B₂) by ring, abs_mul,
      abs_of_nonneg hrd] at h
    rw [show 1 - Real.exp (-(r * B₁ * dt)) - (1 - Real.exp (-(r * B₂ * dt))) =
      -(Real.exp (-(r * B₁ * dt)) - Real.exp (-(r * B₂ * dt))) by ring, abs_neg]
    exact h
  refine ⟨hB, fun k θ S₁ S₂ => ?_⟩
  have hp : ∀ S, 0 ≤ ignitionProb k S θ := fun S => by
    unfold ignitionProb
    positivity
  refine le_trans (hB (hp S₁) (hp S₂)) ?_
  rw [mul_assoc (r * dt)]
  exact mul_le_mul_of_nonneg_left (ignitionProb_lipschitz k θ S₁ S₂) hrd

/-- The event of a uniform draw u against propensity p. -/
noncomputable def drawEvent (p u : ℝ) : ℝ := if u < p then 1 else 0

theorem drawEvent_mismatch_iff (p₁ p₂ u : ℝ) :
    drawEvent p₁ u ≠ drawEvent p₂ u ↔ u ∈ Ico (min p₁ p₂) (max p₁ p₂) := by
  unfold drawEvent
  rw [mem_Ico, min_le_iff, lt_max_iff]
  by_cases h1 : u < p₁ <;> by_cases h2 : u < p₂
  · simp [h1, h2, not_le.2 h1, not_le.2 h2]
  · simp [h1, h2, not_le.2 h1, not_lt.1 h2]
  · simp [h1, h2, not_lt.1 h1, not_le.2 h2]
  · simp [h1, h2, not_lt.1 h1, not_lt.1 h2]

/-- **coupled_ignition_mismatch_probability.** Two copies driven by the same uniform draw on
    [0, 1] disagree in their event on a set of probability exactly |p(X) − p(Y)|. -/
theorem coupled_ignition_mismatch_probability {p₁ p₂ : ℝ} (h₁ : p₁ ∈ Icc (0 : ℝ) 1)
    (h₂ : p₂ ∈ Icc (0 : ℝ) 1) :
    volume ({u : ℝ | drawEvent p₁ u ≠ drawEvent p₂ u} ∩ Icc 0 1) = ENNReal.ofReal |p₁ - p₂| := by
  have hset : {u : ℝ | drawEvent p₁ u ≠ drawEvent p₂ u} ∩ Icc 0 1 =
      Ico (min p₁ p₂) (max p₁ p₂) := by
    ext u
    simp only [mem_inter_iff, mem_ofPred_eq, drawEvent_mismatch_iff]
    constructor
    · exact fun h => h.1
    · intro h
      refine ⟨h, ?_, ?_⟩
      · exact le_trans (le_min h₁.1 h₂.1) h.1
      · exact le_trans h.2.le (max_le h₁.2 h₂.2)
  rw [hset, Real.volume_Ico, max_sub_min_eq_abs, abs_sub_comm]

/-- The hybrid map: mode F₁ if the draw falls below the propensity p, else mode F₀. -/
noncomputable def hybridStep {X : Type*} (F₀ F₁ : X → X) (p : X → ℝ) (x : X) (u : ℝ) : X :=
  if u < p x then F₁ x else F₀ x

/-- **expected_transition_contraction.** If both modes are L-Lipschitz and the jump between
    modes is at most J, the expected distance after one coupled step (shared uniform draw on
    [0, 1]) is at most L·d(x, y) + J·|p(x) − p(y)|. -/
theorem expected_transition_contraction {X : Type*} [PseudoMetricSpace X] {F₀ F₁ : X → X}
    {p : X → ℝ} {L J : ℝ} (hL : 0 ≤ L) (hJ : 0 ≤ J)
    (hF₀ : ∀ x y, dist (F₀ x) (F₀ y) ≤ L * dist x y)
    (hF₁ : ∀ x y, dist (F₁ x) (F₁ y) ≤ L * dist x y)
    (hjump : ∀ x, dist (F₁ x) (F₀ x) ≤ J) (x y : X) :
    ∫⁻ u in Icc (0 : ℝ) 1, ENNReal.ofReal (dist (hybridStep F₀ F₁ p x u) (hybridStep F₀ F₁ p y u))
      ≤ ENNReal.ofReal (L * dist x y + J * |p x - p y|) := by
  set m := min (p x) (p y)
  set M := max (p x) (p y)
  have hpt : ∀ u, ENNReal.ofReal (dist (hybridStep F₀ F₁ p x u) (hybridStep F₀ F₁ p y u)) ≤
      ENNReal.ofReal (L * dist x y) + ENNReal.ofReal J * (Ico m M).indicator 1 u := by
    intro u
    have hd := dist_nonneg (x := x) (y := y)
    by_cases hu : u ∈ Ico m M
    · rw [indicator_of_mem hu, Pi.one_apply, mul_one, ← ENNReal.ofReal_add (by positivity) hJ]
      apply ENNReal.ofReal_le_ofReal
      unfold hybridStep
      split_ifs with ha hb hb
      · linarith [hF₁ x y]
      · linarith [dist_triangle (F₁ x) (F₀ x) (F₀ y), hjump x, hF₀ x y]
      · linarith [dist_triangle (F₀ x) (F₀ y) (F₁ y), hjump y, hF₀ x y,
          dist_comm (F₀ y) (F₁ y)]
      · linarith [hF₀ x y]
    · rw [indicator_of_notMem hu, mul_zero, add_zero]
      apply ENNReal.ofReal_le_ofReal
      have hsame : drawEvent (p x) u = drawEvent (p y) u := by
        by_contra h
        exact hu ((drawEvent_mismatch_iff _ _ _).1 h)
      unfold hybridStep
      unfold drawEvent at hsame
      split_ifs at hsame ⊢ with ha hb hb <;> linarith [hF₁ x y, hF₀ x y]
  calc ∫⁻ u in Icc (0 : ℝ) 1, ENNReal.ofReal (dist (hybridStep F₀ F₁ p x u)
          (hybridStep F₀ F₁ p y u))
      ≤ ∫⁻ u in Icc (0 : ℝ) 1, (ENNReal.ofReal (L * dist x y) +
          ENNReal.ofReal J * (Ico m M).indicator 1 u) := lintegral_mono hpt
    _ = ENNReal.ofReal (L * dist x y) * volume (Icc (0 : ℝ) 1) +
          ENNReal.ofReal J * (volume.restrict (Icc (0 : ℝ) 1)) (Ico m M) := by
        rw [lintegral_add_left measurable_const, lintegral_const, Measure.restrict_apply_univ,
          lintegral_const_mul _ ((measurable_one).indicator measurableSet_Ico),
          lintegral_indicator_one measurableSet_Ico]
    _ ≤ ENNReal.ofReal (L * dist x y) * 1 + ENNReal.ofReal J * volume (Ico m M) := by
        rw [Real.volume_Icc, sub_zero, ENNReal.ofReal_one]
        exact add_le_add le_rfl (mul_le_mul_right (Measure.restrict_le_self _) _)
    _ = ENNReal.ofReal (L * dist x y + J * |p x - p y|) := by
        rw [mul_one, Real.volume_Ico, max_sub_min_eq_abs, abs_sub_comm, ← ENNReal.ofReal_mul hJ,
          ← ENNReal.ofReal_add (by positivity) (by positivity)]

/-- **hybrid_feedback_stability.** If in addition p is L_p-Lipschitz, the expected one-step
    distance is at most (L + J·L_p)·d(x, y): a contraction in expectation exactly when
    L + J·L_p < 1. The condition is a hypothesis; for a steep propensity it fails and the
    ignite / not-ignite bistability remains. -/
theorem hybrid_feedback_stability {X : Type*} [PseudoMetricSpace X] {F₀ F₁ : X → X}
    {p : X → ℝ} {L J Lp : ℝ} (hL : 0 ≤ L) (hJ : 0 ≤ J)
    (hF₀ : ∀ x y, dist (F₀ x) (F₀ y) ≤ L * dist x y)
    (hF₁ : ∀ x y, dist (F₁ x) (F₁ y) ≤ L * dist x y)
    (hjump : ∀ x, dist (F₁ x) (F₀ x) ≤ J) (hp : ∀ x y, |p x - p y| ≤ Lp * dist x y)
    (x y : X) :
    ∫⁻ u in Icc (0 : ℝ) 1, ENNReal.ofReal (dist (hybridStep F₀ F₁ p x u) (hybridStep F₀ F₁ p y u))
      ≤ ENNReal.ofReal ((L + J * Lp) * dist x y) := by
  refine le_trans (expected_transition_contraction hL hJ hF₀ hF₁ hjump x y)
    (ENNReal.ofReal_le_ofReal ?_)
  nlinarith [mul_le_mul_of_nonneg_left (hp x y) hJ]

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.wnorm_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.wnorm_nonneg

/-- info: 'Apgi.weighted_max_norm' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.weighted_max_norm

/-- info: 'Apgi.gain_matrix_certificate' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.gain_matrix_certificate

/-- info: 'Apgi.small_gain_step' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.small_gain_step

/-- info: 'Apgi.small_gain_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.small_gain_contraction

/-- info: 'Apgi.small_gain_exponential_decay' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.small_gain_exponential_decay

/-- info: 'Apgi.small_gain_bounded_input' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.small_gain_bounded_input

/-- info: 'Apgi.stochastic_mem_Icc' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.stochastic_mem_Icc

/-- info: 'Apgi.feedback_interval_preserving' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.feedback_interval_preserving

/-- info: 'Apgi.fbStep_gain_inequality' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.fbStep_gain_inequality

/-- info: 'Apgi.apgi_feedback_gain_certificate' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.apgi_feedback_gain_certificate

/-- info: 'Apgi.apgi_feedback_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.apgi_feedback_contraction

/-- info: 'Apgi.ignition_modes_difference_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.ignition_modes_difference_bound

/-- info: 'Apgi.logistic_hasDerivAt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.logistic_hasDerivAt

/-- info: 'Apgi.abs_logistic_sub_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.abs_logistic_sub_le

/-- info: 'Apgi.ignitionProb_eq_logistic' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.ignitionProb_eq_logistic

/-- info: 'Apgi.ignitionProb_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.ignitionProb_lipschitz

/-- info: 'Apgi.abs_exp_neg_sub_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.abs_exp_neg_sub_le

/-- info: 'Apgi.hazard_probability_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.hazard_probability_lipschitz

/-- info: 'Apgi.drawEvent_mismatch_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.drawEvent_mismatch_iff

/-- info: 'Apgi.coupled_ignition_mismatch_probability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.coupled_ignition_mismatch_probability

/-- info: 'Apgi.expected_transition_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.expected_transition_contraction

/-- info: 'Apgi.hybrid_feedback_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.hybrid_feedback_stability
