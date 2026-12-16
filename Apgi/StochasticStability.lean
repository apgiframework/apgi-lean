module

public import Apgi.SmallGain
public import Mathlib.MeasureTheory.Measure.Prod
public import Mathlib.MeasureTheory.Integral.Lebesgue.Markov
public import Mathlib.MeasureTheory.Integral.Lebesgue.Map

/-!
# Stochastic stability (CL-54)

The deterministic theorems bound the pipeline for bounded inputs. This module states what
holds under random inputs and noise, in three explicitly separated noise regimes.

**Regime 1 — bounded noise.** If every realisation of the inputs lies in the observation balls,
every realisation of the trajectory stays in the certified invariant
(`pipeline_bounded_noise_stability`). No distributional assumption is needed; the noisy
reservoir is bounded for *any* noise (`noisy_resStep_abs_lt`, `noisy_resReadout_bounded`,
`noisy_reservoir_second_moment_bounded`), and a shared noise realisation cancels in the
difference of two copies (`noisy_resStep_shared_noise_contraction`).

**Regime 2 — finite second moment.** The process is a Markov chain X(t+1) = Φ(X(t), ξ(t))
with i.i.d. noise ξ(t) ~ ν. Its laws are *constructed* (`lawSeq`: μ(t+1) is the image of
μ(t) ⊗ ν under Φ) and obey the Chapman–Kolmogorov identity (`lawSeq_lintegral`), so the
hypotheses below are about Φ, ν and V only, never about the trajectory being proved bounded.
A kernel drift condition ∫V(Φ(x, ξ)) dν(ξ) ≤ q·V(x) + b turns into the expected recurrence
(`conditional_drift_to_recurrence`), hence a uniform moment bound
E V(X(t)) ≤ qᵗ·E V(X(0)) + b/(1 − q) (`expected_state_uniform_bound`), Markov tail bounds
(`stochastic_tail_bound`) and boundedness in probability (`pipeline_bounded_in_probability`);
`pipeline_moment_stability` packages them for any measurable Lyapunov function of the
pipeline chain. Instances: the prediction update with gain g ∈ (0, 1] and observations of
second moment σ² about c has E(x̂(t) − c)² ≤ (1 − g)ᵗ·E(x̂(0) − c)² + σ²
(`prediction_L2_stability`); the threshold, whose step satisfies
|θ' − θ₀| ≤ q|θ − θ₀| + q|F| (`thresholdStep_bounded`), has E(θ(t) − θ₀)² bounded whenever the
forcing has a uniformly bounded conditional second moment (`threshold_L2_bounded`); the
reference statistics obey μ² + σ²_w = mean of squares (`reference_estimator_L2_bound`).

**Regime 3 — heavy tails.** No stability claim. If the observation noise has infinite second
moment, a single prediction step already has infinite mean-square error
(`prediction_heavy_tail_unbounded`): second-moment statements cannot be extended to arbitrary
noise.
-/

@[expose] public section

namespace Apgi

open MeasureTheory Set
open scoped ENNReal

/-! ## Regime 1: bounded noise and the noisy reservoir -/

/-- **pipeline_bounded_noise_stability.** Bounded noise, pathwise: every realisation ω whose
    inputs stay in the observation balls keeps the trajectory in the certified invariant. -/
theorem pipeline_bounded_noise_stability {p : PipeParams} {K : CoreBox} {B : CalBounds}
    (hA : PipeCalAdmissible p K B) (hσ0 : B.σe = 0 ∧ B.σi = 0) {s₀ : PipeState Window}
    (h₀ : ConcreteInv p K B.box s₀) {Ω : Type*} (xe xi u : Ω → ℕ → ℝ)
    (hxe : ∀ ω n, |xe ω n - B.ce| ≤ B.re) (hxi : ∀ ω n, |xi ω n - B.ci| ≤ B.ri) :
    ∀ ω n, ConcreteInv p K B.box (traj refWindow p s₀ (xe ω) (xi ω) (u ω) n) := fun ω =>
  pipeline_contracting_regime_stability hA hσ0 h₀ (xe ω) (xi ω) (u ω) (hxe ω) (hxi ω)

/-- The reservoir step with additive noise ξ inside the nonlinearity. -/
noncomputable def noisyResStep {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (ξ x : Fin n → ℝ) (i : Fin n) : ℝ :=
  Real.tanh (∑ j, W i j * x j + ∑ k, Win i k * z k + ξ i)

/-- **noisy_resStep_abs_lt.** The noisy state stays in (−1, 1)ⁿ for every noise value. -/
theorem noisy_resStep_abs_lt {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (ξ x : Fin n → ℝ) (i : Fin n) : |noisyResStep W Win z ξ x i| < 1 :=
  Real.abs_tanh_lt_one _

/-- **noisy_resReadout_bounded.** 0 ≤ S_res ≤ Σᵢ|wᵢ| for every noise value. -/
theorem noisy_resReadout_bounded {n m : ℕ} (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (ξ x : Fin n → ℝ) (w : Fin n → ℝ) :
    0 ≤ resReadout w (noisyResStep W Win z ξ x) ∧
      resReadout w (noisyResStep W Win z ξ x) ≤ ∑ i, |w i| :=
  resReadout_bounded w _ fun i => (noisy_resStep_abs_lt W Win z ξ x i).le

/-- **noisy_resStep_shared_noise_contraction.** Two copies driven by the same input *and the
    same noise realisation* contract under the row-sum condition, exactly as without noise. -/
theorem noisy_resStep_shared_noise_contraction {n m : ℕ} {W : Fin n → Fin n → ℝ} {q : ℝ}
    (hq : 0 ≤ q) (hW : ∀ i, ∑ j, |W i j| ≤ q) (Win : Fin n → Fin m → ℝ) (z : Fin m → ℝ)
    (ξ x y : Fin n → ℝ) :
    ‖noisyResStep W Win z ξ x - noisyResStep W Win z ξ y‖ ≤ q * ‖x - y‖ := by
  refine (pi_norm_le_iff_of_nonneg (mul_nonneg hq (norm_nonneg _))).2 (fun i => ?_)
  rw [Pi.sub_apply, Real.norm_eq_abs]
  unfold noisyResStep
  refine le_trans (abs_tanh_sub_le _ _) ?_
  have e : (∑ j, W i j * x j + ∑ k, Win i k * z k + ξ i) -
      (∑ j, W i j * y j + ∑ k, Win i k * z k + ξ i) = ∑ j, W i j * (x j - y j) := by
    have hd : ∑ j, W i j * x j - ∑ j, W i j * y j = ∑ j, W i j * (x j - y j) := by
      rw [← Finset.sum_sub_distrib]
      simp [mul_sub]
    rw [← hd]
    ring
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

/-- **noisy_reservoir_second_moment_bounded.** For any noise law, E‖x'‖₂² ≤ N_res. -/
theorem noisy_reservoir_second_moment_bounded {n m : ℕ} {Ξ : Type*} [MeasurableSpace Ξ]
    (ν : Measure Ξ) [IsProbabilityMeasure ν] (W : Fin n → Fin n → ℝ) (Win : Fin n → Fin m → ℝ)
    (z : Fin m → ℝ) (ξ : Ξ → Fin n → ℝ) (x : Fin n → ℝ) :
    ∫⁻ ω, ENNReal.ofReal (∑ i, noisyResStep W Win z (ξ ω) x i ^ 2) ∂ν ≤ n := by
  have hpt : ∀ ω, ENNReal.ofReal (∑ i, noisyResStep W Win z (ξ ω) x i ^ 2) ≤ (n : ℝ≥0∞) := by
    intro ω
    rw [← ENNReal.ofReal_natCast]
    refine ENNReal.ofReal_le_ofReal ?_
    calc ∑ i, noisyResStep W Win z (ξ ω) x i ^ 2 ≤ ∑ _i : Fin n, (1 : ℝ) :=
          Finset.sum_le_sum fun i _ => by
            have h := noisy_resStep_abs_lt W Win z (ξ ω) x i
            rw [← sq_abs]
            nlinarith [abs_nonneg (noisyResStep W Win z (ξ ω) x i)]
      _ = n := by simp
  calc ∫⁻ ω, ENNReal.ofReal (∑ i, noisyResStep W Win z (ξ ω) x i ^ 2) ∂ν
      ≤ ∫⁻ _ω, (n : ℝ≥0∞) ∂ν := lintegral_mono hpt
    _ = n := by rw [lintegral_const, measure_univ, mul_one]

/-! ## Regime 2: the Markov chain, drift and moments -/

/-- The laws of X(t+1) = Φ(X(t), ξ(t)) with i.i.d. noise ξ(t) ~ ν: μ(t+1) is the image of
    μ(t) ⊗ ν under Φ. -/
noncomputable def lawSeq {X Ξ : Type*} [MeasurableSpace X] [MeasurableSpace Ξ]
    (Φ : X → Ξ → X) (ν : Measure Ξ) (μ₀ : Measure X) : ℕ → Measure X
  | 0 => μ₀
  | t + 1 => ((lawSeq Φ ν μ₀ t).prod ν).map (Function.uncurry Φ)

/-- Chapman–Kolmogorov for the constructed laws. -/
theorem lawSeq_lintegral {X Ξ : Type*} [MeasurableSpace X] [MeasurableSpace Ξ]
    {Φ : X → Ξ → X} (hΦ : Measurable (Function.uncurry Φ)) (ν : Measure Ξ) [SFinite ν]
    (μ₀ : Measure X) {f : X → ℝ≥0∞} (hf : Measurable f) (t : ℕ) :
    ∫⁻ x, f x ∂(lawSeq Φ ν μ₀ (t + 1)) = ∫⁻ x, ∫⁻ ξ, f (Φ x ξ) ∂ν ∂(lawSeq Φ ν μ₀ t) := by
  change ∫⁻ x, f x ∂(((lawSeq Φ ν μ₀ t).prod ν).map (Function.uncurry Φ)) = _
  rw [lintegral_map hf hΦ,
    lintegral_prod (fun z => f (Function.uncurry Φ z)) (hf.comp hΦ).aemeasurable]
  rfl

/-- The constructed laws are probability measures. -/
theorem lawSeq_isProbability {X Ξ : Type*} [MeasurableSpace X] [MeasurableSpace Ξ]
    (Φ : X → Ξ → X) (ν : Measure Ξ)
    [IsProbabilityMeasure ν] (μ₀ : Measure X) [IsProbabilityMeasure μ₀] (t : ℕ) :
    IsProbabilityMeasure (lawSeq Φ ν μ₀ t) := by
  induction t with
  | zero => exact ‹_›
  | succ t ih =>
      have := ih
      change IsProbabilityMeasure (((lawSeq Φ ν μ₀ t).prod ν).map (Function.uncurry Φ))
      infer_instance

/-- The ENNReal recurrence m(t+1) ≤ q·m(t) + b gives m(t) ≤ qᵗ·m(0) + b/(1 − q). -/
theorem ennreal_drift_recurrence {m : ℕ → ℝ≥0∞} {q b : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1)
    (hb : 0 ≤ b) (h : ∀ t, m (t + 1) ≤ ENNReal.ofReal q * m t + ENNReal.ofReal b) (t : ℕ) :
    m t ≤ ENNReal.ofReal (q ^ t) * m 0 + ENNReal.ofReal (b / (1 - q)) := by
  have h1q : 0 < 1 - q := by linarith
  have hB : 0 ≤ b / (1 - q) := div_nonneg hb h1q.le
  induction t with
  | zero => simp
  | succ t ih =>
      have e1 : q * q ^ t = q ^ (t + 1) := by ring
      have e2 : q * (b / (1 - q)) + b = b / (1 - q) := by field_simp; ring
      calc m (t + 1) ≤ ENNReal.ofReal q * m t + ENNReal.ofReal b := h t
        _ ≤ ENNReal.ofReal q * (ENNReal.ofReal (q ^ t) * m 0 + ENNReal.ofReal (b / (1 - q))) +
              ENNReal.ofReal b := by gcongr
        _ = ENNReal.ofReal (q ^ (t + 1)) * m 0 + ENNReal.ofReal (b / (1 - q)) := by
            rw [mul_add, ← mul_assoc, ← ENNReal.ofReal_mul hq0, ← ENNReal.ofReal_mul hq0, e1,
              add_assoc, ← ENNReal.ofReal_add (mul_nonneg hq0 hB) hb, e2]

/-- **conditional_drift_to_recurrence.** A kernel drift condition
    ∫V(Φ(x, ξ)) dν ≤ q·V(x) + b for every x gives E V(X(t+1)) ≤ q·E V(X(t)) + b. -/
theorem conditional_drift_to_recurrence {X Ξ : Type*} [MeasurableSpace X] [MeasurableSpace Ξ]
    {Φ : X → Ξ → X} (hΦ : Measurable (Function.uncurry Φ)) (ν : Measure Ξ)
    [IsProbabilityMeasure ν] (μ₀ : Measure X) [IsProbabilityMeasure μ₀] {V : X → ℝ≥0∞}
    (hV : Measurable V) {q b : ℝ}
    (hdrift : ∀ x, ∫⁻ ξ, V (Φ x ξ) ∂ν ≤ ENNReal.ofReal q * V x + ENNReal.ofReal b) (t : ℕ) :
    ∫⁻ x, V x ∂(lawSeq Φ ν μ₀ (t + 1)) ≤
      ENNReal.ofReal q * ∫⁻ x, V x ∂(lawSeq Φ ν μ₀ t) + ENNReal.ofReal b := by
  have := lawSeq_isProbability Φ ν μ₀ t
  rw [lawSeq_lintegral hΦ ν μ₀ hV t]
  calc ∫⁻ x, ∫⁻ ξ, V (Φ x ξ) ∂ν ∂(lawSeq Φ ν μ₀ t)
      ≤ ∫⁻ x, (ENNReal.ofReal q * V x + ENNReal.ofReal b) ∂(lawSeq Φ ν μ₀ t) :=
        lintegral_mono hdrift
    _ = ENNReal.ofReal q * ∫⁻ x, V x ∂(lawSeq Φ ν μ₀ t) + ENNReal.ofReal b := by
        rw [lintegral_add_right _ measurable_const, lintegral_const_mul' _ _ ENNReal.ofReal_ne_top,
          lintegral_const, measure_univ, mul_one]

/-- **expected_state_uniform_bound.** Under the kernel drift condition with 0 ≤ q < 1,
    E V(X(t)) ≤ qᵗ·E V(X(0)) + b/(1 − q) ≤ E V(X(0)) + b/(1 − q) for every t. -/
theorem expected_state_uniform_bound {X Ξ : Type*} [MeasurableSpace X] [MeasurableSpace Ξ]
    {Φ : X → Ξ → X} (hΦ : Measurable (Function.uncurry Φ)) (ν : Measure Ξ)
    [IsProbabilityMeasure ν] (μ₀ : Measure X) [IsProbabilityMeasure μ₀] {V : X → ℝ≥0∞}
    (hV : Measurable V) {q b : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1) (hb : 0 ≤ b)
    (hdrift : ∀ x, ∫⁻ ξ, V (Φ x ξ) ∂ν ≤ ENNReal.ofReal q * V x + ENNReal.ofReal b) (t : ℕ) :
    ∫⁻ x, V x ∂(lawSeq Φ ν μ₀ t) ≤
        ENNReal.ofReal (q ^ t) * ∫⁻ x, V x ∂μ₀ + ENNReal.ofReal (b / (1 - q)) ∧
      ∫⁻ x, V x ∂(lawSeq Φ ν μ₀ t) ≤ ∫⁻ x, V x ∂μ₀ + ENNReal.ofReal (b / (1 - q)) := by
  have h := ennreal_drift_recurrence (m := fun t => ∫⁻ x, V x ∂(lawSeq Φ ν μ₀ t)) hq0 hq1 hb
    (conditional_drift_to_recurrence hΦ ν μ₀ hV hdrift) t
  refine ⟨h, le_trans h ?_⟩
  gcongr
  calc ENNReal.ofReal (q ^ t) * ∫⁻ x, V x ∂μ₀ ≤ 1 * ∫⁻ x, V x ∂μ₀ := by
        gcongr
        exact ENNReal.ofReal_le_one.2 (pow_le_one₀ hq0 hq1.le)
    _ = ∫⁻ x, V x ∂μ₀ := one_mul _

/-- **stochastic_tail_bound** (Markov). P(V(X(t)) ≥ c) ≤ E V(X(t))/c for 0 < c < ∞. -/
theorem stochastic_tail_bound {X : Type*} [MeasurableSpace X] (μ : Measure X) {V : X → ℝ≥0∞}
    (hV : Measurable V) {c : ℝ≥0∞} (hc0 : c ≠ 0) (hc : c ≠ ∞) :
    μ {x | c ≤ V x} ≤ (∫⁻ x, V x ∂μ) / c :=
  meas_ge_le_lintegral_div hV.aemeasurable hc0 hc

/-- **pipeline_bounded_in_probability.** Under the drift condition and E V(X(0)) < ∞, the
    process is tight: for every ε > 0 there is one finite level c with P(V(X(t)) ≥ c) ≤ ε for
    every t. -/
theorem pipeline_bounded_in_probability {X Ξ : Type*} [MeasurableSpace X] [MeasurableSpace Ξ]
    {Φ : X → Ξ → X} (hΦ : Measurable (Function.uncurry Φ)) (ν : Measure Ξ)
    [IsProbabilityMeasure ν] (μ₀ : Measure X) [IsProbabilityMeasure μ₀] {V : X → ℝ≥0∞}
    (hV : Measurable V) {q b : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1) (hb : 0 ≤ b)
    (hdrift : ∀ x, ∫⁻ ξ, V (Φ x ξ) ∂ν ≤ ENNReal.ofReal q * V x + ENNReal.ofReal b)
    (h₀ : ∫⁻ x, V x ∂μ₀ ≠ ∞) {ε : ℝ≥0∞} (hε : ε ≠ 0) :
    ∃ c : ℝ≥0∞, c ≠ ∞ ∧ ∀ t, lawSeq Φ ν μ₀ t {x | c ≤ V x} ≤ ε := by
  set K := ∫⁻ x, V x ∂μ₀ + ENNReal.ofReal (b / (1 - q)) with hK
  have hKt : K ≠ ∞ := ENNReal.add_ne_top.2 ⟨h₀, ENNReal.ofReal_ne_top⟩
  by_cases hεt : ε = ∞
  · exact ⟨1, ENNReal.one_ne_top, fun t => hεt ▸ le_top⟩
  refine ⟨K / ε + 1, ENNReal.add_ne_top.2 ⟨(ENNReal.div_lt_top hKt hε).ne, ENNReal.one_ne_top⟩,
    fun t => ?_⟩
  have hc0 : K / ε + 1 ≠ 0 := by simp
  have hct : K / ε + 1 ≠ ∞ := ENNReal.add_ne_top.2 ⟨(ENNReal.div_lt_top hKt hε).ne,
    ENNReal.one_ne_top⟩
  have hm := (expected_state_uniform_bound hΦ ν μ₀ hV hq0 hq1 hb hdrift t).2
  refine le_trans (stochastic_tail_bound _ hV hc0 hct) ?_
  refine le_trans (ENNReal.div_le_div_right hm _) (ENNReal.div_le_of_le_mul ?_)
  calc K = ε * (K / ε) := (ENNReal.mul_div_cancel hε hεt).symm
    _ ≤ ε * (K / ε + 1) := by gcongr; exact le_self_add

/-- **pipeline_moment_stability.** For the pipeline (or any) Markov chain with a measurable
    Lyapunov function V meeting the kernel drift condition: uniform moments and tightness.
    The drift condition is a hypothesis on Φ, ν and V; it is verified below for the prediction
    and threshold coordinates, not for the full pipeline state. -/
theorem pipeline_moment_stability {X Ξ : Type*} [MeasurableSpace X] [MeasurableSpace Ξ]
    {Φ : X → Ξ → X} (hΦ : Measurable (Function.uncurry Φ)) (ν : Measure Ξ)
    [IsProbabilityMeasure ν] (μ₀ : Measure X) [IsProbabilityMeasure μ₀] {V : X → ℝ≥0∞}
    (hV : Measurable V) {q b : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1) (hb : 0 ≤ b)
    (hdrift : ∀ x, ∫⁻ ξ, V (Φ x ξ) ∂ν ≤ ENNReal.ofReal q * V x + ENNReal.ofReal b)
    (h₀ : ∫⁻ x, V x ∂μ₀ ≠ ∞) :
    (∀ t, ∫⁻ x, V x ∂(lawSeq Φ ν μ₀ t) ≤ ∫⁻ x, V x ∂μ₀ + ENNReal.ofReal (b / (1 - q))) ∧
      ∀ ε : ℝ≥0∞, ε ≠ 0 → ∃ c : ℝ≥0∞, c ≠ ∞ ∧ ∀ t, lawSeq Φ ν μ₀ t {x | c ≤ V x} ≤ ε :=
  ⟨fun t => (expected_state_uniform_bound hΦ ν μ₀ hV hq0 hq1 hb hdrift t).2,
    fun _ hε => pipeline_bounded_in_probability hΦ ν μ₀ hV hq0 hq1 hb hdrift h₀ hε⟩

/-! ## Instances: prediction, threshold, reference statistics -/

/-- The prediction kernel: x̂' = x̂ + g(ξ − x̂) with observation ξ ~ ν. -/
noncomputable def predKernel (g : ℝ) (xhat ξ : ℝ) : ℝ := gainStep xhat ξ g

/-- Squared distance to c, as an ENNReal Lyapunov function. -/
noncomputable def sqDev (c x : ℝ) : ℝ≥0∞ := ENNReal.ofReal ((x - c) ^ 2)

theorem measurable_sqDev (c : ℝ) : Measurable (sqDev c) := by
  unfold sqDev
  fun_prop

theorem measurable_predKernel (g : ℝ) : Measurable (Function.uncurry (predKernel g)) := by
  unfold predKernel gainStep
  fun_prop

/-- Kernel drift of the prediction update for g ∈ [0, 1]:
    ∫(x̂' − c)² dν ≤ (1 − g)(x̂ − c)² + g·σ² when ∫(ξ − c)² dν ≤ σ². -/
theorem prediction_L2_drift {g σ2 c : ℝ} (hg0 : 0 ≤ g) (hg1 : g ≤ 1)
    (ν : Measure ℝ) [IsProbabilityMeasure ν]
    (hν : ∫⁻ ξ, sqDev c ξ ∂ν ≤ ENNReal.ofReal σ2) (x : ℝ) :
    ∫⁻ ξ, sqDev c (predKernel g x ξ) ∂ν ≤
      ENNReal.ofReal (1 - g) * sqDev c x + ENNReal.ofReal (g * σ2) := by
  have hpt : ∀ ξ, sqDev c (predKernel g x ξ) ≤
      ENNReal.ofReal (1 - g) * sqDev c x + ENNReal.ofReal g * sqDev c ξ := by
    intro ξ
    unfold sqDev predKernel gainStep
    rw [← ENNReal.ofReal_mul (by linarith), ← ENNReal.ofReal_mul hg0,
      ← ENNReal.ofReal_add (mul_nonneg (by linarith) (sq_nonneg _)) (mul_nonneg hg0 (sq_nonneg _))]
    refine ENNReal.ofReal_le_ofReal ?_
    nlinarith [mul_nonneg (mul_nonneg hg0 (by linarith : (0 : ℝ) ≤ 1 - g)) (sq_nonneg (x - ξ))]
  calc ∫⁻ ξ, sqDev c (predKernel g x ξ) ∂ν
      ≤ ∫⁻ ξ, (ENNReal.ofReal (1 - g) * sqDev c x + ENNReal.ofReal g * sqDev c ξ) ∂ν :=
        lintegral_mono hpt
    _ = ENNReal.ofReal (1 - g) * sqDev c x + ENNReal.ofReal g * ∫⁻ ξ, sqDev c ξ ∂ν := by
        rw [lintegral_add_left measurable_const, lintegral_const, measure_univ, mul_one,
          lintegral_const_mul' _ _ ENNReal.ofReal_ne_top]
    _ ≤ ENNReal.ofReal (1 - g) * sqDev c x + ENNReal.ofReal g * ENNReal.ofReal σ2 := by gcongr
    _ = ENNReal.ofReal (1 - g) * sqDev c x + ENNReal.ofReal (g * σ2) := by
        rw [ENNReal.ofReal_mul hg0]

/-- **prediction_L2_stability.** Observations i.i.d. with E(ξ − c)² ≤ σ² and gain
    g ∈ (0, 1]: E(x̂(t) − c)² ≤ (1 − g)ᵗ·E(x̂(0) − c)² + σ² for every t. -/
theorem prediction_L2_stability {g σ2 c : ℝ} (hg0 : 0 < g) (hg1 : g ≤ 1) (hσ : 0 ≤ σ2)
    (ν : Measure ℝ) [IsProbabilityMeasure ν] (hν : ∫⁻ ξ, sqDev c ξ ∂ν ≤ ENNReal.ofReal σ2)
    (μ₀ : Measure ℝ) [IsProbabilityMeasure μ₀] (t : ℕ) :
    ∫⁻ x, sqDev c x ∂(lawSeq (predKernel g) ν μ₀ t) ≤
      ENNReal.ofReal ((1 - g) ^ t) * ∫⁻ x, sqDev c x ∂μ₀ + ENNReal.ofReal σ2 := by
  have h := (expected_state_uniform_bound (measurable_predKernel g) ν μ₀ (measurable_sqDev c)
    (by linarith) (by linarith) (mul_nonneg hg0.le hσ)
    (prediction_L2_drift hg0.le hg1 ν hν) t).1
  have e : g * σ2 / (1 - (1 - g)) = σ2 := by rw [sub_sub_cancel]; field_simp
  rwa [e] at h

/-- (qa + qb)² ≤ q·a² + q²/(1 − q)·b² for 0 < q < 1. -/
theorem sq_affine_le {q a b : ℝ} (hq0 : 0 < q) (hq1 : q < 1) :
    (q * a + q * b) ^ 2 ≤ q * a ^ 2 + q ^ 2 / (1 - q) * b ^ 2 := by
  have h1 : 0 < 1 - q := by linarith
  have e : q * a ^ 2 + q ^ 2 / (1 - q) * b ^ 2 - (q * a + q * b) ^ 2 =
      q * ((1 - q) * a - q * b) ^ 2 / (1 - q) := by
    field_simp
    ring
  have : 0 ≤ q * ((1 - q) * a - q * b) ^ 2 / (1 - q) :=
    div_nonneg (mul_nonneg hq0.le (sq_nonneg _)) h1.le
  linarith

/-- **threshold_L2_bounded.** If a chain coordinate θ satisfies |θ(Φ(x, ξ)) − θ₀| ≤
    q|θ(x) − θ₀| + q|F(x, ξ)| (as `thresholdStep_bounded` gives with M = |F|) and the forcing has
    a uniformly bounded conditional second moment ∫F(x, ξ)² dν ≤ M₂, then
    E(θ(t) − θ₀)² ≤ qᵗ·E(θ(0) − θ₀)² + q²M₂/(1 − q)². -/
theorem threshold_L2_bounded {X Ξ : Type*} [MeasurableSpace X] [MeasurableSpace Ξ]
    {Φ : X → Ξ → X} (hΦ : Measurable (Function.uncurry Φ)) (ν : Measure Ξ)
    [IsProbabilityMeasure ν] (μ₀ : Measure X) [IsProbabilityMeasure μ₀] {θc : X → ℝ}
    (hθc : Measurable θc) {θ₀ q M2 : ℝ} (hq0 : 0 < q) (hq1 : q < 1) (hM2 : 0 ≤ M2)
    {F : X → Ξ → ℝ} (hstep : ∀ x ξ, |θc (Φ x ξ) - θ₀| ≤ q * |θc x - θ₀| + q * |F x ξ|)
    (hF : ∀ x, ∫⁻ ξ, ENNReal.ofReal (F x ξ ^ 2) ∂ν ≤ ENNReal.ofReal M2) (t : ℕ) :
    ∫⁻ x, sqDev θ₀ (θc x) ∂(lawSeq Φ ν μ₀ t) ≤
      ENNReal.ofReal (q ^ t) * ∫⁻ x, sqDev θ₀ (θc x) ∂μ₀ +
        ENNReal.ofReal (q ^ 2 / (1 - q) * M2 / (1 - q)) := by
  have h1q : 0 < 1 - q := by linarith
  have hc : 0 ≤ q ^ 2 / (1 - q) := div_nonneg (sq_nonneg _) h1q.le
  have hV : Measurable fun x => sqDev θ₀ (θc x) := (measurable_sqDev θ₀).comp hθc
  refine (expected_state_uniform_bound hΦ ν μ₀ hV hq0.le hq1 (mul_nonneg hc hM2)
    (fun x => ?_) t).1
  have hpt : ∀ ξ, sqDev θ₀ (θc (Φ x ξ)) ≤
      ENNReal.ofReal q * sqDev θ₀ (θc x) + ENNReal.ofReal (q ^ 2 / (1 - q)) *
        ENNReal.ofReal (F x ξ ^ 2) := by
    intro ξ
    unfold sqDev
    rw [← ENNReal.ofReal_mul hq0.le, ← ENNReal.ofReal_mul hc,
      ← ENNReal.ofReal_add (mul_nonneg hq0.le (sq_nonneg _)) (mul_nonneg hc (sq_nonneg _))]
    refine ENNReal.ofReal_le_ofReal ?_
    have hs := hstep x ξ
    have h2 : (θc (Φ x ξ) - θ₀) ^ 2 ≤ (q * |θc x - θ₀| + q * |F x ξ|) ^ 2 := by
      rw [← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) hs 2
    have h3 := sq_affine_le (a := |θc x - θ₀|) (b := |F x ξ|) hq0 hq1
    rw [sq_abs, sq_abs] at h3
    linarith
  calc ∫⁻ ξ, sqDev θ₀ (θc (Φ x ξ)) ∂ν
      ≤ ∫⁻ ξ, (ENNReal.ofReal q * sqDev θ₀ (θc x) + ENNReal.ofReal (q ^ 2 / (1 - q)) *
          ENNReal.ofReal (F x ξ ^ 2)) ∂ν := lintegral_mono hpt
    _ = ENNReal.ofReal q * sqDev θ₀ (θc x) + ENNReal.ofReal (q ^ 2 / (1 - q)) *
          ∫⁻ ξ, ENNReal.ofReal (F x ξ ^ 2) ∂ν := by
        rw [lintegral_add_left measurable_const, lintegral_const, measure_univ, mul_one,
          lintegral_const_mul' _ _ ENNReal.ofReal_ne_top]
    _ ≤ ENNReal.ofReal q * sqDev θ₀ (θc x) + ENNReal.ofReal (q ^ 2 / (1 - q)) *
          ENNReal.ofReal M2 := by gcongr; exact hF x
    _ = ENNReal.ofReal q * sqDev θ₀ (θc x) + ENNReal.ofReal (q ^ 2 / (1 - q) * M2) := by
        rw [ENNReal.ofReal_mul hc]

/-- The threshold step meets the coordinate hypothesis of `threshold_L2_bounded` with
    F = η(C − V) + δB. -/
theorem thresholdStep_affine_bound (θ θ₀ η C V δ B dt τ : ℝ) (hfl : θ_floor ≤ θ₀) :
    |thresholdStep θ θ₀ η C V δ B dt τ - θ₀| ≤
      Real.exp (-(dt / τ)) * |θ - θ₀| + Real.exp (-(dt / τ)) * |η * (C - V) + δ * B| :=
  thresholdStep_bounded hfl le_rfl

/-- **reference_estimator_L2_bound.** For a window with at least two entries,
    μ² + σ²_w = (1/n)Σw², so both the squared mean and the variance are bounded by the
    empirical second moment of the stored errors. -/
theorem reference_estimator_L2_bound {w : List ℝ} (h2 : 2 ≤ w.length) :
    winMean w ^ 2 + winVar w = (w.map fun x => x ^ 2).sum / w.length ∧
      winMean w ^ 2 ≤ (w.map fun x => x ^ 2).sum / w.length ∧
      winVar w ≤ (w.map fun x => x ^ 2).sum / w.length := by
  have hn : (0 : ℝ) < w.length := by exact_mod_cast (by omega : 0 < w.length)
  have hm : winMean w = w.sum / w.length := by
    unfold winMean
    simp [show ¬ w.length < 2 by omega]
  have hsum : w.sum = w.length * winMean w := by rw [hm]; field_simp
  have e : winMean w ^ 2 + winVar w = (w.map fun x => x ^ 2).sum / w.length := by
    unfold winVar
    rw [list_sum_sq_sub, hsum]
    field_simp
    ring
  exact ⟨e, by linarith [refWindow_variance_nonneg w], by linarith [sq_nonneg (winMean w)]⟩

/-! ## Regime 3: heavy tails -/

/-- **prediction_heavy_tail_unbounded.** If the observations have infinite second moment about
    c, one prediction step with gain g > 0 has infinite mean-square error, from every x̂. -/
theorem prediction_heavy_tail_unbounded {g c : ℝ} (hg : 0 < g) (ν : Measure ℝ)
    [IsProbabilityMeasure ν] (hν : ∫⁻ ξ, sqDev c ξ ∂ν = ∞) (x : ℝ) :
    ∫⁻ ξ, sqDev c (predKernel g x ξ) ∂ν = ∞ := by
  set a := (1 - g) * (x - c)
  have hpt : ∀ ξ, ENNReal.ofReal (g ^ 2 / 2) * sqDev c ξ ≤
      sqDev c (predKernel g x ξ) + ENNReal.ofReal (a ^ 2) := by
    intro ξ
    unfold sqDev predKernel gainStep
    rw [← ENNReal.ofReal_mul (by positivity), ← ENNReal.ofReal_add (sq_nonneg _) (sq_nonneg _)]
    refine ENNReal.ofReal_le_ofReal ?_
    have e : x + g * (ξ - x) - c = a + g * (ξ - c) := by simp only [a]; ring
    rw [e]
    nlinarith [sq_nonneg (a + g * (ξ - c) + a)]
  have hlow : ∫⁻ ξ, ENNReal.ofReal (g ^ 2 / 2) * sqDev c ξ ∂ν = ∞ := by
    rw [lintegral_const_mul' _ _ ENNReal.ofReal_ne_top, hν, ENNReal.mul_top]
    exact (ENNReal.ofReal_pos.2 (by positivity)).ne'
  have h := lintegral_mono hpt (μ := ν)
  rw [hlow, lintegral_add_right _ measurable_const] at h
  rcases ENNReal.add_eq_top.1 (top_le_iff.1 h) with h' | h'
  · exact h'
  · simp at h'

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.pipeline_bounded_noise_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_bounded_noise_stability

/-- info: 'Apgi.noisy_resStep_abs_lt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.noisy_resStep_abs_lt

/-- info: 'Apgi.noisy_resReadout_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.noisy_resReadout_bounded

/-- info: 'Apgi.noisy_resStep_shared_noise_contraction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.noisy_resStep_shared_noise_contraction

/-- info: 'Apgi.noisy_reservoir_second_moment_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.noisy_reservoir_second_moment_bounded

/-- info: 'Apgi.lawSeq_lintegral' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.lawSeq_lintegral

/-- info: 'Apgi.lawSeq_isProbability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.lawSeq_isProbability

/-- info: 'Apgi.ennreal_drift_recurrence' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.ennreal_drift_recurrence

/-- info: 'Apgi.conditional_drift_to_recurrence' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.conditional_drift_to_recurrence

/-- info: 'Apgi.expected_state_uniform_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.expected_state_uniform_bound

/-- info: 'Apgi.stochastic_tail_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.stochastic_tail_bound

/-- info: 'Apgi.pipeline_bounded_in_probability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_bounded_in_probability

/-- info: 'Apgi.pipeline_moment_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_moment_stability

/-- info: 'Apgi.measurable_sqDev' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.measurable_sqDev

/-- info: 'Apgi.measurable_predKernel' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.measurable_predKernel

/-- info: 'Apgi.prediction_L2_drift' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.prediction_L2_drift

/-- info: 'Apgi.prediction_L2_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.prediction_L2_stability

/-- info: 'Apgi.sq_affine_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.sq_affine_le

/-- info: 'Apgi.threshold_L2_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.threshold_L2_bounded

/-- info: 'Apgi.thresholdStep_affine_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.thresholdStep_affine_bound

/-- info: 'Apgi.reference_estimator_L2_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reference_estimator_L2_bound

/-- info: 'Apgi.prediction_heavy_tail_unbounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.prediction_heavy_tail_unbounded
