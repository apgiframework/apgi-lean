module

public import Apgi.ReferenceEstimator

/-!
# Learning regimes, sharper bounds and configuration certificates

**Learning regimes of EQ-PRED-1.** With gain g = η·Π the prediction update is
x̂' = x̂ + g(x − x̂), so x̂' − x = (1 − g)(x̂ − x) (`learning_regime_error`). Three regimes:

* 0 ≤ g ≤ 1 — *interval-preserving*: a convex combination, x̂' stays in any interval holding x
  and x̂ (`learning_regime_interval`);
* 0 < g < 2 — *contracting*: |x̂' − x| = |1 − g|·|x̂ − x| with |1 − g| < 1
  (`learning_regime_contracting`), but for g > 1 the update overshoots and can leave the
  observation interval (`learning_regime_overshoot`);
* g ≥ 2 — *potentially unstable*: the error does not decrease (`learning_regime_unstable`) and
  grows strictly for g > 2 (`learning_regime_strict_growth`).

The registered range η_pred ∈ (0, 0.2) with Π_max = 10 gives g ∈ (0, 2): the whole registered
range lies in the contracting regime, and only η ≤ 0.1 lies in the interval-preserving one
(`cfgCore_learning_gain_bounded`). `pipeline_bounded_input_stability` covers only the
interval-preserving half. This module covers the whole contracting regime with a *ball*
invariant: if |x − c| ≤ r and |x̂ − c| ≤ R with |1 − G|·R + G·r ≤ R (G = η·Π_max < 2), the
update stays in the ball (`prediction_ball_step`); R = 2r/(2 − G) always works
(`prediction_ball_radius`). The registered range is not changed to fit the proof.

**Sharper bounds.** `standardize_sharp_bound` replaces 1/ε_stab by 1/(σ_min + ε_stab) *under
the hypothesis* σ ≥ σ_min; no positive σ_min holds in general (`refWindow_sd_zero`).
`surprise_state_dependent_bound` bounds S_inst by the current relative precisions instead of
Π_max. `allostatic_forcing_interval_bound` gives a one-sided interval for the forcing
η(C − V) + δB, and `threshold_invariant_interval_sharp` turns it into the invariant interval
θ − θ₀ ∈ [qF_l/(1 − q), qF_u/(1 − q)], which reduces to the symmetric bound when F_l = −F_u.
`pipeline_calibrated_stability` assembles these with the concrete estimator; its only
hypothesis beyond bounded inputs is the σ lower bound, and with σ_min = 0 that hypothesis is
discharged (`pipeline_contracting_regime_stability`).

**Certificates.** `stability_certificate_exists` constructs explicit radii (prediction balls,
S-interval, R_θ = max(|θ(0) − θ₀|, qM/(1 − q)), R_r = max(r(0), δ_ref/(1 − q_r))) for every
parameter point with Δt, τ_θ, τ_ref > 0, θ_floor ≤ θ₀, G < 2 and `PipeAdmissible`.
`cfgCore_bounded_input_stability` and `cfgCoreR_bounded_input_stability` instantiate it at the
CFG-CORE and CFG-CORE-R fixed values for every fitted value in the registered ranges. CFG-FULL
is not frozen, so no certificate is stated for it.
-/

@[expose] public section

namespace Apgi

open Filter

/-! ## 1. Learning-gain regimes (EQ-PRED-1) -/

/-- The prediction update with gain g = η·Π. -/
noncomputable def gainStep (xhat x g : ℝ) : ℝ := xhat + g * (x - xhat)

theorem gainStep_eq_channel (xhat x η pr : ℝ) :
    xhat + η * pr * predError x xhat = gainStep xhat x (η * pr) := by
  unfold gainStep predError
  ring

/-- x̂' − x = (1 − g)(x̂ − x). -/
theorem learning_regime_error (xhat x g : ℝ) : gainStep xhat x g - x = (1 - g) * (xhat - x) := by
  unfold gainStep
  ring

/-- Regime 0 ≤ g ≤ 1: interval-preserving. -/
theorem learning_regime_interval {a b xhat x g : ℝ} (hxh : xhat ∈ Set.Icc a b)
    (hx : x ∈ Set.Icc a b) (h0 : 0 ≤ g) (h1 : g ≤ 1) : gainStep xhat x g ∈ Set.Icc a b :=
  convex_update_mem_Icc hxh hx h0 h1

/-- Regime 0 < g < 2: contracting toward a fixed observation, factor |1 − g| < 1. -/
theorem learning_regime_contracting {g : ℝ} (h0 : 0 < g) (h2 : g < 2) (xhat x : ℝ) :
    |1 - g| < 1 ∧ |gainStep xhat x g - x| = |1 - g| * |xhat - x| :=
  ⟨abs_sub_lt_iff.2 ⟨by linarith, by linarith⟩, by rw [learning_regime_error, abs_mul]⟩

/-- For 1 < g the update overshoots: from x̂ = 0 toward x = 1 it leaves [0, 1]. -/
theorem learning_regime_overshoot {g : ℝ} (h1 : 1 < g) : gainStep 0 1 g ∉ Set.Icc (0 : ℝ) 1 := by
  intro h
  have := h.2
  unfold gainStep at this
  linarith

/-- Regime g ≥ 2: the error does not decrease. -/
theorem learning_regime_unstable {g : ℝ} (h2 : 2 ≤ g) (xhat x : ℝ) :
    |xhat - x| ≤ |gainStep xhat x g - x| := by
  rw [learning_regime_error, abs_mul]
  have : 1 ≤ |1 - g| := by rw [abs_of_nonpos (by linarith)]; linarith
  exact le_mul_of_one_le_left (abs_nonneg _) this

/-- For g > 2 the error grows strictly whenever x̂ ≠ x. -/
theorem learning_regime_strict_growth {g : ℝ} (h2 : 2 < g) {xhat x : ℝ} (hne : xhat ≠ x) :
    |xhat - x| < |gainStep xhat x g - x| := by
  rw [learning_regime_error, abs_mul]
  have h1 : 1 < |1 - g| := by rw [abs_of_nonpos (by linarith)]; linarith
  have hp : 0 < |xhat - x| := abs_pos.2 (sub_ne_zero.2 hne)
  nlinarith

/-- The ball budget for observation radius r, prediction radius R and maximal gain G. -/
def BallBudget (G r R : ℝ) : Prop :=
  0 ≤ r ∧ r ≤ R ∧ 0 ≤ G ∧ G < 2 ∧ |1 - G| * R + G * r ≤ R

/-- **Contracting-regime invariant.** |x − c| ≤ r, |x̂ − c| ≤ R and 0 ≤ g ≤ G under the ball
    budget give |x̂' − c| ≤ R. -/
theorem prediction_ball_step {c r R G xhat x g : ℝ} (hB : BallBudget G r R)
    (hx : |x - c| ≤ r) (hxh : |xhat - c| ≤ R) (hg0 : 0 ≤ g) (hg : g ≤ G) :
    |gainStep xhat x g - c| ≤ R := by
  obtain ⟨hr0, hrR, -, -, hbud⟩ := hB
  have hR0 : 0 ≤ R := le_trans hr0 hrR
  have e : gainStep xhat x g - c = (1 - g) * (xhat - c) + g * (x - c) := by
    unfold gainStep
    ring
  rw [e]
  calc |(1 - g) * (xhat - c) + g * (x - c)| ≤ |1 - g| * |xhat - c| + g * |x - c| := by
        refine le_trans (abs_add_le _ _) ?_
        rw [abs_mul, abs_mul, abs_of_nonneg hg0]
    _ ≤ |1 - g| * R + g * r :=
        add_le_add (mul_le_mul_of_nonneg_left hxh (abs_nonneg _))
          (mul_le_mul_of_nonneg_left hx hg0)
    _ ≤ R := by
        rcases le_total g 1 with h1 | h1
        · rw [abs_of_nonneg (by linarith)]
          nlinarith [mul_le_mul_of_nonneg_left hrR hg0]
        · rw [abs_of_nonpos (by linarith)]
          rw [abs_of_nonpos (by linarith : 1 - G ≤ 0)] at hbud
          nlinarith [mul_nonneg (sub_nonneg.2 hg) (add_nonneg hR0 hr0)]

/-- The budget is monotone in R. -/
theorem ballBudget_mono {G r R R' : ℝ} (hB : BallBudget G r R) (hR : R ≤ R') :
    BallBudget G r R' := by
  obtain ⟨hr0, hrR, hG0, hG2, hbud⟩ := hB
  refine ⟨hr0, le_trans hrR hR, hG0, hG2, ?_⟩
  have hk : 0 ≤ 1 - |1 - G| := by
    have : |1 - G| ≤ 1 := abs_le.2 ⟨by linarith, by linarith⟩
    linarith
  nlinarith [mul_le_mul_of_nonneg_left hR hk]

/-- R = 2r/(2 − G) satisfies the ball budget for every 0 ≤ G < 2 and r ≥ 0. -/
theorem prediction_ball_radius {G r : ℝ} (hG0 : 0 ≤ G) (hG2 : G < 2) (hr : 0 ≤ r) :
    BallBudget G r (2 * r / (2 - G)) := by
  have h2G : 0 < 2 - G := by linarith
  set R := 2 * r / (2 - G) with hRdef
  have hR : (2 - G) * R = 2 * r := by rw [hRdef]; field_simp
  have hrR : r ≤ R := by nlinarith
  refine ⟨hr, hrR, hG0, hG2, ?_⟩
  rcases le_total G 1 with h1 | h1
  · rw [abs_of_nonneg (by linarith)]
    nlinarith [mul_le_mul_of_nonneg_left hrR hG0]
  · rw [abs_of_nonpos (by linarith)]
    nlinarith

/-! ## 2. Sharper bounds -/

/-- **standardize_sharp_bound** (conditional). If σ ≥ σ_min ≥ 0 then
    |z| ≤ |ε − μ|/(σ_min + ε_stab). With σ_min = 0 this is the universal 1/ε_stab bound. -/
theorem standardize_sharp_bound {ε μ σ σmin es : ℝ} (hmin : 0 ≤ σmin) (hσ : σmin ≤ σ)
    (hes : 0 < es) : |standardize ε μ σ es| ≤ |ε - μ| / (σmin + es) := by
  unfold standardize
  rw [abs_div, abs_of_pos (show 0 < σ + es by linarith)]
  exact div_le_div_of_nonneg_left (abs_nonneg _) (by linarith) (by linarith)

/-- No positive σ_min holds in general: a window of two equal errors has σ = 0. -/
theorem refWindow_sd_zero (c : ℝ) : winSd [c, c] = 0 := by
  unfold winSd winVar winMean
  norm_num

/-- **surprise_state_dependent_bound.** The drive is bounded by the *current* relative
    precisions, which lie in [Π_min/Π̄, Π_max/Π̄]; the Π_max form is the worst case. -/
theorem surprise_state_dependent_bound {W : Type*} (R : RefEstimator W) {p : PipeParams}
    (hp : PipeAdmissible p) (s : PipeState W) (xe xi u : ℝ) :
    let l := pipeLog R p s xe xi u
    l.Sinst ≤ precRel l.prEeff p.pibarE * |l.ze| + precRel l.prIeff p.pibarI * |l.ziEff| ∧
      precRel l.prEeff p.pibarE ∈ Set.Icc (p.piMin / p.pibarE) (p.piMax / p.pibarE) ∧
      precRel l.prIeff p.pibarI ∈ Set.Icc (p.piMin / p.pibarI) (p.piMax / p.pibarI) := by
  intro l
  obtain ⟨_, _, hE, hI⟩ := pipeLog_prec_mem_Icc R hp.piMin_le s xe xi u
  have hEm := precRel_mem_Icc hp.pibarE_pos hE
  have hIm := precRel_mem_Icc hp.pibarI_pos hI
  have hEr : 0 ≤ precRel l.prEeff p.pibarE :=
    le_trans (div_nonneg hp.piMin_nonneg hp.pibarE_pos.le) hEm.1
  have hIr : 0 ≤ precRel l.prIeff p.pibarI :=
    le_trans (div_nonneg hp.piMin_nonneg hp.pibarI_pos.le) hIm.1
  refine ⟨?_, hEm, hIm⟩
  change drive p.m₀ (precRel l.prEeff p.pibarE) l.ze (precRel l.prIeff p.pibarI) l.ziEff ≤ _
  unfold drive driveTerm excessMag
  nlinarith [mul_nonneg hEr hp.m₀_nonneg, mul_nonneg hIr hp.m₀_nonneg]

/-- **allostatic_forcing_interval_bound.** One-sided bounds on the forcing η(C − V) + δB for
    η ≥ 0, C ∈ [C_l, C_u], V ∈ [V_l, V_u] and B ∈ {0, 1}. -/
theorem allostatic_forcing_interval_bound {η δ C V B Cl Cu Vl Vu : ℝ} (hη : 0 ≤ η)
    (hC : C ∈ Set.Icc Cl Cu) (hV : V ∈ Set.Icc Vl Vu) (hB : B = 0 ∨ B = 1) :
    η * (C - V) + δ * B ∈ Set.Icc (η * (Cl - Vu) + min 0 δ) (η * (Cu - Vl) + max 0 δ) := by
  have h1 : η * (Cl - Vu) ≤ η * (C - V) :=
    mul_le_mul_of_nonneg_left (by linarith [hC.1, hV.2]) hη
  have h2 : η * (C - V) ≤ η * (Cu - Vl) :=
    mul_le_mul_of_nonneg_left (by linarith [hC.2, hV.1]) hη
  rcases hB with h | h <;> subst h
  · exact ⟨by linarith [min_le_left 0 δ], by linarith [le_max_left 0 δ]⟩
  · exact ⟨by linarith [min_le_right 0 δ], by linarith [le_max_right 0 δ]⟩

/-- The value term lies in [0, v₁Z_e + v₂Z_i] for v₁, v₂ ≥ 0 and |z| ≤ Z. -/
theorem valueV_mem_Icc {v1 v2 ze zi Ze Zi : ℝ} (h1 : 0 ≤ v1) (h2 : 0 ≤ v2)
    (hze : |ze| ≤ Ze) (hzi : |zi| ≤ Zi) : valueV v1 v2 ze zi ∈ Set.Icc 0 (v1 * Ze + v2 * Zi) := by
  unfold valueV
  exact ⟨by positivity, add_le_add (mul_le_mul_of_nonneg_left hze h1)
    (mul_le_mul_of_nonneg_left hzi h2)⟩

/-- One threshold step maps the interval θ − θ₀ ∈ [l, u] into itself when the forcing lies in
    [F_l, F_u], l ≤ q(l + F_l), q(u + F_u) ≤ u and θ_floor − θ₀ ≤ u (the floor only raises θ). -/
theorem thresholdStep_mem_interval {θ θ₀ η C V δ B dt τ Fl Fu l u : ℝ}
    (hF : η * (C - V) + δ * B ∈ Set.Icc Fl Fu) (hθ : θ - θ₀ ∈ Set.Icc l u)
    (hl : l ≤ Real.exp (-(dt / τ)) * (l + Fl)) (hu : Real.exp (-(dt / τ)) * (u + Fu) ≤ u)
    (hfu : θ_floor - θ₀ ≤ u) : thresholdStep θ θ₀ η C V δ B dt τ - θ₀ ∈ Set.Icc l u := by
  have hq := (Real.exp_pos (-(dt / τ))).le
  have e : decayStep (allostaticStep θ η C V δ B) θ₀ dt τ - θ₀ =
      Real.exp (-(dt / τ)) * ((θ - θ₀) + (η * (C - V) + δ * B)) := by
    unfold decayStep allostaticStep
    ring
  have hlo : Real.exp (-(dt / τ)) * (l + Fl) ≤
      Real.exp (-(dt / τ)) * ((θ - θ₀) + (η * (C - V) + δ * B)) :=
    mul_le_mul_of_nonneg_left (add_le_add hθ.1 hF.1) hq
  have hhi : Real.exp (-(dt / τ)) * ((θ - θ₀) + (η * (C - V) + δ * B)) ≤
      Real.exp (-(dt / τ)) * (u + Fu) :=
    mul_le_mul_of_nonneg_left (add_le_add hθ.2 hF.2) hq
  unfold thresholdStep
  constructor
  · have := le_max_right θ_floor (decayStep (allostaticStep θ η C V δ B) θ₀ dt τ)
    linarith
  · have : max θ_floor (decayStep (allostaticStep θ η C V δ B) θ₀ dt τ) ≤ θ₀ + u :=
      max_le (by linarith) (by linarith)
    linarith

/-- **threshold_invariant_interval_sharp.** With q = e^{−Δt/τ_θ} < 1, forcing in [F_l, F_u]
    at every step, F_u ≥ 0 and θ_floor ≤ θ₀: if θ(0) − θ₀ ∈ [qF_l/(1 − q), qF_u/(1 − q)] then
    θ(t) − θ₀ stays there. For F_l = −M, F_u = M this is the symmetric ±qM/(1 − q) bound; for
    one-sided forcing (e.g. δ_reset·B ≥ 0) it is strictly sharper. -/
theorem threshold_invariant_interval_sharp {θ₀ η δ dt τ Fl Fu θi : ℝ} {C V B : ℕ → ℝ}
    (hdt : 0 < dt) (hτ : 0 < τ) (hfl : θ_floor ≤ θ₀) (hFu : 0 ≤ Fu)
    (hF : ∀ t, η * (C t - V t) + δ * B t ∈ Set.Icc Fl Fu)
    (h₀ : θi - θ₀ ∈ Set.Icc (Real.exp (-(dt / τ)) * Fl / (1 - Real.exp (-(dt / τ))))
      (Real.exp (-(dt / τ)) * Fu / (1 - Real.exp (-(dt / τ))))) (t : ℕ) :
    thetaTraj θ₀ η δ dt τ C V B θi t - θ₀ ∈
      Set.Icc (Real.exp (-(dt / τ)) * Fl / (1 - Real.exp (-(dt / τ))))
        (Real.exp (-(dt / τ)) * Fu / (1 - Real.exp (-(dt / τ)))) := by
  set q := Real.exp (-(dt / τ)) with hqdef
  have hq0 : 0 < q := Real.exp_pos _
  have hq1 : q < 1 := decayFactor_lt_one hdt hτ
  have h1q : 0 < 1 - q := by linarith
  have hfixL : q * (q * Fl / (1 - q) + Fl) = q * Fl / (1 - q) := by field_simp; ring
  have hfixU : q * (q * Fu / (1 - q) + Fu) = q * Fu / (1 - q) := by field_simp; ring
  have hU0 : 0 ≤ q * Fu / (1 - q) := div_nonneg (mul_nonneg hq0.le hFu) h1q.le
  induction t with
  | zero => exact h₀
  | succ t ih =>
      exact thresholdStep_mem_interval (hF t) ih hfixL.ge hfixU.le (by linarith)

/-! ## 3. The calibrated pipeline in the contracting regime -/

/-- Observation centres and radii, prediction radii and SD lower bounds for both channels. -/
structure CalBounds where
  ce : ℝ
  re : ℝ
  Re : ℝ
  ci : ℝ
  ri : ℝ
  Ri : ℝ
  σe : ℝ
  σi : ℝ

/-- The prediction boxes [c − R, c + R]; the reference-mean radii are the box widths 2R. -/
noncomputable def CalBounds.box (B : CalBounds) : InputBounds where
  ae := B.ce - B.Re
  be := B.ce + B.Re
  ai := B.ci - B.Ri
  bi := B.ci + B.Ri
  μe := 2 * B.Re
  μi := 2 * B.Ri

/-- |zᵉ| bound: |ε − μ| ≤ 2R + 2R, divided by σ_min + ε_stab. -/
noncomputable def CalBounds.Ze (p : PipeParams) (B : CalBounds) : ℝ :=
  4 * B.Re / (B.σe + p.epsStab)

/-- |zⁱ_eff| bound. -/
noncomputable def CalBounds.Zi (p : PipeParams) (B : CalBounds) : ℝ :=
  4 * B.Ri / (B.σi + p.epsStab) + |p.βDA|

/-- The forcing bound as a function of the z-score bounds. -/
noncomputable def forcingBoundZ (p : PipeParams) (K : CoreBox) (Ze Zi : ℝ) : ℝ :=
  |p.core.η| * (|p.c1| * max |K.L| |K.U| + |p.c2| + |p.v1| * Ze + |p.v2| * Zi) + |p.core.δ|

theorem forcingBound_eq_Z (p : PipeParams) (K : CoreBox) (I : InputBounds) :
    forcingBound p K I = forcingBoundZ p K (I.Ze p) (I.Zi p) := rfl

/-- Conditions of the calibrated, contracting-regime stability theorem. -/
structure PipeCalAdmissible (p : PipeParams) (K : CoreBox) (B : CalBounds) : Prop where
  pipe : PipeAdmissible p
  core : CoreBoxAdmissible p.core K (forcingBoundZ p K (B.Ze p) (B.Zi p))
  L_le : K.L ≤ driveLower p
  epsStab_pos : 0 < p.epsStab
  σe_nonneg : 0 ≤ B.σe
  σi_nonneg : 0 ≤ B.σi
  ηe_nonneg : 0 ≤ p.ηe
  ηi_nonneg : 0 ≤ p.ηi
  ballE : BallBudget (p.ηe * p.piMax) B.re B.Re
  ballI : BallBudget (p.ηi * p.piMax) B.ri B.Ri
  drive_le : p.piMax / p.pibarE * B.Ze p + p.piMax / p.pibarI * B.Zi p ≤ K.U

theorem mem_box_iff {x c R : ℝ} : x ∈ Set.Icc (c - R) (c + R) ↔ |x - c| ≤ R := by
  rw [abs_le, Set.mem_Icc]
  constructor <;> intro h <;> constructor <;> linarith [h.1, h.2]

/-- The forcing bound from z-score bounds, at a state with S ∈ [L, U] and B_prev ∈ {0, 1}. -/
theorem forcing_le_of_z_bounds {W : Type*} (R : RefEstimator W) {p : PipeParams} {K : CoreBox}
    {s : PipeState W} (hS : s.core.S ∈ Set.Icc K.L K.U) (hBp : s.Bprev = 0 ∨ s.Bprev = 1)
    {xe xi u Ze Zi : ℝ} (hze : |(pipeLog R p s xe xi u).ze| ≤ Ze)
    (hzi : |(pipeLog R p s xe xi u).ziEff| ≤ Zi) :
    |p.core.η * ((pipeLog R p s xe xi u).C - (pipeLog R p s xe xi u).V) +
      p.core.δ * (pipeLog R p s xe xi u).B| ≤ forcingBoundZ p K Ze Zi := by
  have hSa : |s.core.S| ≤ max |K.L| |K.U| := abs_le_max_abs_abs hS.1 hS.2
  have hBp' : |s.Bprev| ≤ 1 := by rcases hBp with h | h <;> simp [h]
  have hB : |(pipeLog R p s xe xi u).B| ≤ 1 := by
    rcases pipeLog_B_cases R p s xe xi u with h | h <;> simp [h]
  have hC : |(pipeLog R p s xe xi u).C| ≤ |p.c1| * max |K.L| |K.U| + |p.c2| := by
    change |costC p.c1 p.c2 0 s.core.S s.Bprev 0| ≤ _
    unfold costC
    calc |p.c1 * s.core.S + p.c2 * s.Bprev + 0 * 0| ≤ |p.c1 * s.core.S| + |p.c2 * s.Bprev| := by
          simpa using abs_add_le (p.c1 * s.core.S) (p.c2 * s.Bprev)
      _ ≤ |p.c1| * max |K.L| |K.U| + |p.c2| := by
          rw [abs_mul, abs_mul]
          exact add_le_add (mul_le_mul_of_nonneg_left hSa (abs_nonneg _))
            (mul_le_of_le_one_right (abs_nonneg _) hBp')
  have hV : |(pipeLog R p s xe xi u).V| ≤ |p.v1| * Ze + |p.v2| * Zi := by
    change |valueV p.v1 p.v2 (pipeLog R p s xe xi u).ze (pipeLog R p s xe xi u).ziEff| ≤ _
    unfold valueV
    refine le_trans (abs_add_le _ _) (add_le_add ?_ ?_) <;> rw [abs_mul, abs_abs]
    · exact mul_le_mul_of_nonneg_left hze (abs_nonneg _)
    · exact mul_le_mul_of_nonneg_left hzi (abs_nonneg _)
  unfold forcingBoundZ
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

/-- One calibrated step: the joint invariant (box, core, windows) is preserved, given the SD
    lower bounds at the current state. -/
theorem pipeStep_preserves_calInv {p : PipeParams} {K : CoreBox} {B : CalBounds}
    (hA : PipeCalAdmissible p K B) {s : PipeState Window} (hs : ConcreteInv p K B.box s)
    {xe xi : ℝ} (u : ℝ) (hxe : |xe - B.ce| ≤ B.re) (hxi : |xi - B.ci| ≤ B.ri)
    (hσe : B.σe ≤ winSd s.e.ref.buf) (hσi : B.σi ≤ winSd s.i.ref.buf) :
    ConcreteInv p K B.box (pipeStep refWindow p s xe xi u) := by
  have hp := hA.pipe
  have hes := hA.epsStab_pos
  obtain ⟨hst, hwe, hwi⟩ := hs
  have hRe0 : 0 ≤ B.Re := le_trans hA.ballE.1 hA.ballE.2.1
  have hRi0 : 0 ≤ B.Ri := le_trans hA.ballI.1 hA.ballI.2.1
  have hxeB : xe ∈ Set.Icc B.box.ae B.box.be :=
    mem_box_iff.2 (le_trans hxe hA.ballE.2.1)
  have hxiB : xi ∈ Set.Icc B.box.ai B.box.bi :=
    mem_box_iff.2 (le_trans hxi hA.ballI.2.1)
  have hμe : |winMean s.e.ref.buf| ≤ 2 * B.Re :=
    refWindow_mean_bounded (by linarith) hwe
  have hμi : |winMean s.i.ref.buf| ≤ 2 * B.Ri :=
    refWindow_mean_bounded (by linarith) hwi
  have hεe := predError_sub_mean_le hxeB hst.xhatE hμe
  have hεi := predError_sub_mean_le hxiB hst.xhatI hμi
  have wE : B.box.be - B.box.ae + 2 * B.Re = 4 * B.Re := by
    simp only [CalBounds.box]; ring
  have wI : B.box.bi - B.box.ai + 2 * B.Ri = 4 * B.Ri := by
    simp only [CalBounds.box]; ring
  have hze : |(pipeLog refWindow p s xe xi u).ze| ≤ B.Ze p := by
    refine le_trans (standardize_sharp_bound hA.σe_nonneg hσe hes) ?_
    unfold CalBounds.Ze
    rw [← wE]
    exact div_le_div_of_nonneg_right hεe (by linarith [hA.σe_nonneg])
  have hzi0 : |(pipeLog refWindow p s xe xi u).zi| ≤ 4 * B.Ri / (B.σi + p.epsStab) := by
    refine le_trans (standardize_sharp_bound hA.σi_nonneg hσi hes) ?_
    rw [← wI]
    exact div_le_div_of_nonneg_right hεi (by linarith [hA.σi_nonneg])
  have hzi : |(pipeLog refWindow p s xe xi u).ziEff| ≤ B.Zi p := by
    have h : (pipeLog refWindow p s xe xi u).ziEff =
        (pipeLog refWindow p s xe xi u).zi + p.βDA := rfl
    rw [h]
    exact le_trans (abs_add_le _ _) (add_le_add hzi0 le_rfl)
  obtain ⟨hSd, hEm, hIm⟩ := surprise_state_dependent_bound refWindow hp s xe xi u
  have hSinst : (pipeLog refWindow p s xe xi u).Sinst ∈ Set.Icc K.L K.U := by
    refine ⟨le_trans hA.L_le (pipeLog_Sinst_ge refWindow hp s xe xi u), ?_⟩
    refine le_trans hSd (le_trans ?_ hA.drive_le)
    have hEr : 0 ≤ precRel (pipeLog refWindow p s xe xi u).prEeff p.pibarE :=
      le_trans (div_nonneg hp.piMin_nonneg hp.pibarE_pos.le) hEm.1
    have hIr : 0 ≤ precRel (pipeLog refWindow p s xe xi u).prIeff p.pibarI :=
      le_trans (div_nonneg hp.piMin_nonneg hp.pibarI_pos.le) hIm.1
    have hmax : 0 ≤ p.piMax := le_trans hp.piMin_nonneg hp.piMin_le
    exact add_le_add (mul_le_mul hEm.2 hze (abs_nonneg _) (div_nonneg hmax hp.pibarE_pos.le))
      (mul_le_mul hIm.2 hzi (abs_nonneg _) (div_nonneg hmax hp.pibarI_pos.le))
  have hF := forcing_le_of_z_bounds refWindow hst.core.S hst.base.Bprev hze hzi
  obtain ⟨hpE, hpI, _, _⟩ := pipeLog_prec_mem_Icc refWindow hp.piMin_le s xe xi u
  have hgE0 : 0 ≤ p.ηe * (pipeLog refWindow p s xe xi u).prE :=
    mul_nonneg hA.ηe_nonneg (le_trans hp.piMin_nonneg hpE.1)
  have hgI0 : 0 ≤ p.ηi * (pipeLog refWindow p s xe xi u).prI :=
    mul_nonneg hA.ηi_nonneg (le_trans hp.piMin_nonneg hpI.1)
  refine ⟨⟨pipeInv_step refWindow hp hA.L_le hst.base xe xi u, ?_, ?_, ?_⟩, ?_, ?_⟩
  · rw [pipeStep_core]
    exact coreStep_preserves_compact_invariant hA.core hst.core hSinst
      (pipeLog_B_cases refWindow p s xe xi u) hF
  · change s.e.xhat + p.ηe * (pipeLog refWindow p s xe xi u).prE *
        predError xe s.e.xhat ∈ Set.Icc B.box.ae B.box.be
    rw [gainStep_eq_channel]
    exact mem_box_iff.2 (prediction_ball_step hA.ballE hxe (mem_box_iff.1 hst.xhatE) hgE0
      (mul_le_mul_of_nonneg_left hpE.2 hA.ηe_nonneg))
  · change s.i.xhat + p.ηi * (pipeLog refWindow p s xe xi u).prI *
        predError xi s.i.xhat ∈ Set.Icc B.box.ai B.box.bi
    rw [gainStep_eq_channel]
    exact mem_box_iff.2 (prediction_ball_step hA.ballI hxi (mem_box_iff.1 hst.xhatI) hgI0
      (mul_le_mul_of_nonneg_left hpI.2 hA.ηi_nonneg))
  · have h := predError_abs_le_width hxeB hst.xhatE
    have w : B.box.be - B.box.ae = B.box.μe := by simp only [CalBounds.box]; ring
    exact refWindow_push_preserves_bounds _ hwe (le_of_le_of_eq h w)
  · have h := predError_abs_le_width hxiB hst.xhatI
    have w : B.box.bi - B.box.ai = B.box.μi := by simp only [CalBounds.box]; ring
    exact refWindow_push_preserves_bounds _ hwi (le_of_le_of_eq h w)

/-- **pipeline_calibrated_stability.** Concrete estimator, contracting learning regime
    (η·Π_max < 2 with the ball budget), observations within radius r of their centres. If the
    window SDs stay above σ_min along the trajectory (a hypothesis: it cannot be guaranteed,
    `refWindow_sd_zero`), the invariant holds at every step with the calibrated z-bounds
    4R/(σ_min + ε_stab). -/
theorem pipeline_calibrated_stability {p : PipeParams} {K : CoreBox} {B : CalBounds}
    (hA : PipeCalAdmissible p K B) {s₀ : PipeState Window} (h₀ : ConcreteInv p K B.box s₀)
    (xe xi u : ℕ → ℝ) (hxe : ∀ n, |xe n - B.ce| ≤ B.re) (hxi : ∀ n, |xi n - B.ci| ≤ B.ri)
    (hσe : ∀ n, B.σe ≤ winSd (traj refWindow p s₀ xe xi u n).e.ref.buf)
    (hσi : ∀ n, B.σi ≤ winSd (traj refWindow p s₀ xe xi u n).i.ref.buf) :
    ∀ n, ConcreteInv p K B.box (traj refWindow p s₀ xe xi u n)
  | 0 => h₀
  | n + 1 => pipeStep_preserves_calInv hA
      (pipeline_calibrated_stability hA h₀ xe xi u hxe hxi hσe hσi n) (u n) (hxe n) (hxi n)
      (hσe n) (hσi n)

/-- **pipeline_contracting_regime_stability.** With σ_min = 0 the SD hypothesis is discharged:
    bounded-input stability on the whole contracting regime η·Π_max < 2, with no hypothesis on
    the reference statistics. -/
theorem pipeline_contracting_regime_stability {p : PipeParams} {K : CoreBox} {B : CalBounds}
    (hA : PipeCalAdmissible p K B) (hσ0 : B.σe = 0 ∧ B.σi = 0) {s₀ : PipeState Window}
    (h₀ : ConcreteInv p K B.box s₀) (xe xi u : ℕ → ℝ) (hxe : ∀ n, |xe n - B.ce| ≤ B.re)
    (hxi : ∀ n, |xi n - B.ci| ≤ B.ri) :
    ∀ n, ConcreteInv p K B.box (traj refWindow p s₀ xe xi u n) :=
  pipeline_calibrated_stability hA h₀ xe xi u hxe hxi
    (fun _ => hσ0.1 ▸ refWindow_sdNonneg _) (fun _ => hσ0.2 ▸ refWindow_sdNonneg _)

/-! ## 4. Certificates: explicit radii for every admissible parameter point -/

/-- The parameter hypotheses of the certificate. -/
structure CertHyp (p : PipeParams) : Prop where
  pipe : PipeAdmissible p
  epsStab_pos : 0 < p.epsStab
  dt_pos : 0 < p.core.dt
  τθ_pos : 0 < p.core.τθ
  τref_pos : 0 < p.core.τref
  floor_le : θ_floor ≤ p.core.θ₀
  ηe_nonneg : 0 ≤ p.ηe
  ηi_nonneg : 0 ≤ p.ηi
  Ge_lt : p.ηe * p.piMax < 2
  Gi_lt : p.ηi * p.piMax < 2

/-- The initial-state hypotheses: a valid base state and initial windows bounded by E₀
    (E₀ = 0 for the empty windows of `apgi_ref.initial_state`). -/
structure InitHyp (s₀ : PipeState Window) (E₀ : ℝ) : Prop where
  s2e : 0 ≤ s₀.e.s2
  s2i : 0 ≤ s₀.i.s2
  θ : θ_floor ≤ s₀.core.θ
  r : 0 ≤ s₀.core.r
  Bprev : s₀.Bprev = 0 ∨ s₀.Bprev = 1
  E₀_nonneg : 0 ≤ E₀
  winE : WinBounded E₀ s₀.e.ref
  winI : WinBounded E₀ s₀.i.ref

/-- Prediction radius: the ball radius 2r/(2 − G), enlarged to hold x̂(0) and the windows. -/
noncomputable def certRadius (G r xh c E₀ : ℝ) : ℝ := max (max (2 * r / (2 - G)) |xh - c|) (E₀ / 2)

/-- The certified bounds (σ_min = 0). -/
noncomputable def certBounds (p : PipeParams) (s₀ : PipeState Window) (ce re ci ri E₀ : ℝ) :
    CalBounds :=
  ⟨ce, re, certRadius (p.ηe * p.piMax) re s₀.e.xhat ce E₀, ci, ri,
    certRadius (p.ηi * p.piMax) ri s₀.i.xhat ci E₀, 0, 0⟩

/-- The forcing bound for S ∈ [L, U]. -/
noncomputable def certM (p : PipeParams) (B : CalBounds) (L U : ℝ) : ℝ :=
  |p.core.η| * (|p.c1| * max |L| |U| + |p.c2| + |p.v1| * B.Ze p + |p.v2| * B.Zi p) + |p.core.δ|

/-- The certified core box: L = min(driveLower, S(0)), U = max(drive bound, S(0)),
    R_θ = max(|θ(0) − θ₀|, qM/(1 − q)), R_r = max(r(0), δ_ref/(1 − q_r)). -/
noncomputable def certBox (p : PipeParams) (s₀ : PipeState Window) (B : CalBounds) : CoreBox :=
  let L := min (driveLower p) s₀.core.S
  let U := max (p.piMax / p.pibarE * B.Ze p + p.piMax / p.pibarI * B.Zi p) s₀.core.S
  let q := Real.exp (-(p.core.dt / p.core.τθ))
  let qr := Real.exp (-(p.core.dt / p.core.τref))
  ⟨L, U, max |s₀.core.θ - p.core.θ₀| (q * certM p B L U / (1 - q)),
    max s₀.core.r (p.core.δref / (1 - qr))⟩

theorem certRadius_ball {G r xh c E₀ : ℝ} (hG0 : 0 ≤ G) (hG2 : G < 2) (hr : 0 ≤ r) :
    BallBudget G r (certRadius G r xh c E₀) :=
  ballBudget_mono (prediction_ball_radius hG0 hG2 hr)
    (le_trans (le_max_left _ _) (le_max_left _ _))

/-- **stability_certificate_exists** (explicit form). The certified bounds and box satisfy
    every hypothesis of `pipeline_contracting_regime_stability`, and the initial state lies in
    the invariant. -/
theorem stability_certificate {p : PipeParams} (hc : CertHyp p) {s₀ : PipeState Window}
    {E₀ : ℝ} (hi : InitHyp s₀ E₀) {ce re ci ri : ℝ} (hre : 0 ≤ re) (hri : 0 ≤ ri) :
    PipeCalAdmissible p (certBox p s₀ (certBounds p s₀ ce re ci ri E₀))
        (certBounds p s₀ ce re ci ri E₀) ∧
      ConcreteInv p (certBox p s₀ (certBounds p s₀ ce re ci ri E₀))
        (certBounds p s₀ ce re ci ri E₀).box s₀ := by
  set B := certBounds p s₀ ce re ci ri E₀ with hBdef
  have hp := hc.pipe
  have hes := hc.epsStab_pos
  have hmax : 0 ≤ p.piMax := le_trans hp.piMin_nonneg hp.piMin_le
  have hGe0 : 0 ≤ p.ηe * p.piMax := mul_nonneg hc.ηe_nonneg hmax
  have hGi0 : 0 ≤ p.ηi * p.piMax := mul_nonneg hc.ηi_nonneg hmax
  have hballE : BallBudget (p.ηe * p.piMax) B.re B.Re := certRadius_ball hGe0 hc.Ge_lt hre
  have hballI : BallBudget (p.ηi * p.piMax) B.ri B.Ri := certRadius_ball hGi0 hc.Gi_lt hri
  have hReX : |s₀.e.xhat - ce| ≤ B.Re := le_trans (le_max_right _ _) (le_max_left _ _)
  have hRiX : |s₀.i.xhat - ci| ≤ B.Ri := le_trans (le_max_right _ _) (le_max_left _ _)
  have hReE : E₀ / 2 ≤ B.Re := le_max_right _ _
  have hRiE : E₀ / 2 ≤ B.Ri := le_max_right _ _
  have hRe0 : 0 ≤ B.Re := le_trans (abs_nonneg _) hReX
  have hRi0 : 0 ≤ B.Ri := le_trans (abs_nonneg _) hRiX
  have hZe : 0 ≤ B.Ze p := div_nonneg (by linarith) (by simp only [hBdef, certBounds]; linarith)
  have hZi : 0 ≤ B.Zi p :=
    add_nonneg (div_nonneg (by linarith) (by simp only [hBdef, certBounds]; linarith))
      (abs_nonneg _)
  have hD : 0 ≤ p.piMax / p.pibarE * B.Ze p + p.piMax / p.pibarI * B.Zi p :=
    add_nonneg (mul_nonneg (div_nonneg hmax hp.pibarE_pos.le) hZe)
      (mul_nonneg (div_nonneg hmax hp.pibarI_pos.le) hZi)
  have hDL : driveLower p ≤ 0 := by
    unfold driveLower
    exact neg_nonpos.2 (mul_nonneg hp.m₀_nonneg (add_nonneg
      (div_nonneg hmax hp.pibarE_pos.le) (div_nonneg hmax hp.pibarI_pos.le)))
  set K := certBox p s₀ B with hKdef
  have hKL : K.L = min (driveLower p) s₀.core.S := rfl
  have hKU : K.U = max (p.piMax / p.pibarE * B.Ze p + p.piMax / p.pibarI * B.Zi p) s₀.core.S :=
    rfl
  have hM : forcingBoundZ p K (B.Ze p) (B.Zi p) = certM p B K.L K.U := rfl
  set q := Real.exp (-(p.core.dt / p.core.τθ)) with hq
  set qr := Real.exp (-(p.core.dt / p.core.τref)) with hqr
  have hq1 : 0 < 1 - q := by linarith [decayFactor_lt_one hc.dt_pos hc.τθ_pos]
  have hqr1 : 0 < 1 - qr := by linarith [decayFactor_lt_one hc.dt_pos hc.τref_pos]
  have hKθ : K.Rθ = max |s₀.core.θ - p.core.θ₀| (q * certM p B K.L K.U / (1 - q)) := rfl
  have hKr : K.Rr = max s₀.core.r (p.core.δref / (1 - qr)) := rfl
  have hL0 : K.L ≤ 0 := le_trans (min_le_left _ _) hDL
  have hU0 : 0 ≤ K.U := le_trans hD (le_max_left _ _)
  have hcore : CoreBoxAdmissible p.core K (forcingBoundZ p K (B.Ze p) (B.Zi p)) := by
    refine ⟨hL0, hU0, hp.ρ_mem, hp.lam_mem, hc.floor_le, ?_, hp.δref_nonneg, ?_⟩
    · rw [hM, hKθ]
      have h := mul_le_mul_of_nonneg_left (le_max_right |s₀.core.θ - p.core.θ₀|
        (q * certM p B K.L K.U / (1 - q))) hq1.le
      have e : (1 - q) * (q * certM p B K.L K.U / (1 - q)) = q * certM p B K.L K.U := by
        field_simp
      linarith
    · rw [hKr]
      have h := mul_le_mul_of_nonneg_left (le_max_right s₀.core.r
        (p.core.δref / (1 - qr))) hqr1.le
      have e : (1 - qr) * (p.core.δref / (1 - qr)) = p.core.δref := by field_simp
      linarith
  refine ⟨⟨hp, hcore, min_le_left _ _, hes, le_rfl, le_rfl, hc.ηe_nonneg, hc.ηi_nonneg, hballE,
    hballI, le_max_left _ _⟩, ⟨⟨⟨hi.s2e, hi.s2i, hi.θ, hi.r, hi.Bprev, min_le_right _ _⟩,
    ⟨⟨min_le_right _ _, le_max_right _ _⟩, le_max_left _ _, hi.θ, ⟨hi.r, le_max_left _ _⟩⟩,
    mem_box_iff.2 hReX, mem_box_iff.2 hRiX⟩, ?_, ?_⟩⟩
  · exact fun x hx => le_trans (hi.winE x hx) (by change E₀ ≤ 2 * B.Re; linarith)
  · exact fun x hx => le_trans (hi.winI x hx) (by change E₀ ≤ 2 * B.Ri; linarith)

/-- **stability_certificate_exists.** For every parameter point satisfying `CertHyp`, every
    valid initial state and every pair of observation balls, there are a core box K and bounds
    B — fixed before the inputs are chosen — such that every input sequence inside the balls
    and every draw sequence keep the trajectory in the invariant at every step. -/
theorem stability_certificate_exists {p : PipeParams} (hc : CertHyp p) {s₀ : PipeState Window}
    {E₀ : ℝ} (hi : InitHyp s₀ E₀) {ce re ci ri : ℝ} (hre : 0 ≤ re) (hri : 0 ≤ ri) :
    ∃ K : CoreBox, ∃ B : CalBounds, B.ce = ce ∧ B.re = re ∧ B.ci = ci ∧ B.ri = ri ∧
      PipeCalAdmissible p K B ∧ ∀ xe xi u : ℕ → ℝ, (∀ n, |xe n - ce| ≤ re) →
        (∀ n, |xi n - ci| ≤ ri) → ∀ n, ConcreteInv p K B.box (traj refWindow p s₀ xe xi u n) := by
  obtain ⟨hA, h₀⟩ := stability_certificate hc hi (ce := ce) (ci := ci) hre hri
  exact ⟨_, _, rfl, rfl, rfl, rfl, hA, fun xe xi u hxe hxi =>
    pipeline_contracting_regime_stability hA ⟨rfl, rfl⟩ h₀ xe xi u hxe hxi⟩

/-! ## 5. CFG-CORE and CFG-CORE-R -/

/-- The fitted parameters of CFG-CORE (`configurations.json`, "fitted"). -/
structure CoreFit where
  γsig : ℝ
  rmax : ℝ
  ηθ : ℝ
  δreset : ℝ
  ρ : ℝ
  c1 : ℝ
  c2 : ℝ
  v1 : ℝ
  v2 : ℝ
  ηe : ℝ
  ηi : ℝ

/-- The registered ranges of the fitted parameters (`parameters.json`). Only ρ and η_pred
    enter the certificate; the others are listed so the certificate is stated on the full
    registered domain. -/
structure CoreFit.Registered (f : CoreFit) : Prop where
  γsig_mem : f.γsig ∈ Set.Icc (2 : ℝ) (15 / 2)
  rmax_pos : 0 < f.rmax
  ηθ_nonneg : 0 ≤ f.ηθ
  δreset_nonneg : 0 ≤ f.δreset
  ρ_mem : f.ρ ∈ Set.Icc (0 : ℝ) 1
  c2_nonneg : 0 ≤ f.c2
  v1_nonneg : 0 ≤ f.v1
  v2_nonneg : 0 ≤ f.v2
  ηe_mem : f.ηe ∈ Set.Ioo (0 : ℝ) (1 / 5)
  ηi_mem : f.ηi ∈ Set.Ioo (0 : ℝ) (1 / 5)

/-- CFG-CORE-R with refractory increment δ_ref, at the fixed values of
    `apgi_ref.CORE_DEFAULTS` (Δt = 0.01, τ_S = 0.3, θ₀ = θ_baseline, τ_θ = 20, τ_ref = 0.3,
    Π ∈ [0.1, 10], Π̄ = 1, m₀ = √(2/π), ε_stab = 10⁻⁸, T_e = 5, T_i = 10, neutral modulators). -/
noncomputable def cfgCoreR (f : CoreFit) (δref : ℝ) : PipeParams where
  core := { θ₀ := θ_baseline, η := f.ηθ, δ := f.δreset, dt := 1 / 100, τθ := 20,
            τref := 3 / 10, δref := δref, ρ := f.ρ, lam := leakGain (1 / 100) (3 / 10) }
  readout := { γNE := 0, gNE := 1, κup := 0, lower := 0, β5HT := 0, u := 0 }
  epsStab := 1 / 100000000
  piMin := 1 / 10
  piMax := 10
  gACh := 1
  βSM := 0
  marker := 0
  βDA := 0
  pibarE := 1
  pibarI := 1
  m₀ := Real.sqrt (2 / Real.pi)
  γsig := f.γsig
  rmax := f.rmax
  c1 := f.c1
  c2 := f.c2
  v1 := f.v1
  v2 := f.v2
  αe := emaAlpha (1 / 100) 5
  αi := emaAlpha (1 / 100) 10
  ηe := f.ηe
  ηi := f.ηi

/-- CFG-CORE: the refractory term is off (δ_ref = 0). -/
noncomputable def cfgCore (f : CoreFit) : PipeParams := cfgCoreR f 0

/-- **cfgCore_admissible_certified** (CFG-CORE-R for δ_ref ≥ 0, CFG-CORE at δ_ref = 0): every
    registered fitted value satisfies the certificate hypotheses. -/
theorem cfgCore_admissible_certified {f : CoreFit} (hf : f.Registered) {δref : ℝ}
    (hδ : 0 ≤ δref) : CertHyp (cfgCoreR f δref) := by
  have hdt : (0 : ℝ) < 1 / 100 := by norm_num
  refine ⟨⟨by norm_num [cfgCoreR], by norm_num [cfgCoreR], by norm_num [cfgCoreR],
    by norm_num [cfgCoreR], Real.sqrt_nonneg _,
    Set.Ioo_subset_Icc_self (emaAlpha_mem_Ioo (by norm_num) hdt),
    Set.Ioo_subset_Icc_self (emaAlpha_mem_Ioo (by norm_num) hdt), hf.ρ_mem,
    Set.Ioo_subset_Icc_self (leakGain_mem_Ioo (by norm_num) hdt), hδ⟩,
    by norm_num [cfgCoreR], by norm_num [cfgCoreR], by norm_num [cfgCoreR],
    by norm_num [cfgCoreR], by norm_num [cfgCoreR, θ_floor, θ_baseline], hf.ηe_mem.1.le,
    hf.ηi_mem.1.le, ?_, ?_⟩
  · change f.ηe * 10 < 2
    linarith [hf.ηe_mem.2]
  · change f.ηi * 10 < 2
    linarith [hf.ηi_mem.2]

/-- **cfgCore_learning_gain_bounded.** On the registered range the maximal gain η·Π_max lies in
    (0, 2) — the contracting regime — and it is interval-preserving (≤ 1) exactly when
    η ≤ 0.1. The registered upper bound 0.2 is the contraction bound 2/Π_max. -/
theorem cfgCore_learning_gain_bounded {f : CoreFit} (hf : f.Registered) (δref : ℝ) :
    0 < f.ηe * (cfgCoreR f δref).piMax ∧ f.ηe * (cfgCoreR f δref).piMax < 2 ∧
      (f.ηe * (cfgCoreR f δref).piMax ≤ 1 ↔ f.ηe ≤ 1 / 10) ∧
      0 < f.ηi * (cfgCoreR f δref).piMax ∧ f.ηi * (cfgCoreR f δref).piMax < 2 ∧
      (f.ηi * (cfgCoreR f δref).piMax ≤ 1 ↔ f.ηi ≤ 1 / 10) := by
  change 0 < f.ηe * 10 ∧ f.ηe * 10 < 2 ∧ (f.ηe * 10 ≤ 1 ↔ f.ηe ≤ 1 / 10) ∧
    0 < f.ηi * 10 ∧ f.ηi * 10 < 2 ∧ (f.ηi * 10 ≤ 1 ↔ f.ηi ≤ 1 / 10)
  have he := hf.ηe_mem
  have hi := hf.ηi_mem
  refine ⟨by linarith [he.1], by linarith [he.2], ⟨fun h => by linarith, fun h => by linarith⟩,
    by linarith [hi.1], by linarith [hi.2], ⟨fun h => by linarith, fun h => by linarith⟩⟩

/-- 1 − e^{−x} ≥ x/(1 + x) for x ≥ 0 (from e^x ≥ 1 + x). -/
theorem one_sub_exp_neg_ge {x : ℝ} (hx : 0 ≤ x) : x / (1 + x) ≤ 1 - Real.exp (-x) := by
  have h := Real.add_one_le_exp x
  have hpos : 0 < 1 + x := by linarith
  rw [Real.exp_neg]
  have hex : 0 < Real.exp x := Real.exp_pos x
  rw [div_le_iff₀ hpos]
  have : (Real.exp x)⁻¹ * Real.exp x = 1 := inv_mul_cancel₀ hex.ne'
  nlinarith [inv_pos.2 hex]

/-- **cfgCore_threshold_radius_exists.** For every forcing bound M ≥ 0, R_θ = 2001·M meets the
    CFG-CORE threshold budget q·M ≤ (1 − q)·R_θ (q = e^{−Δt/τ_θ} = e^{−1/2000}). -/
theorem cfgCore_threshold_radius_exists (f : CoreFit) (δref : ℝ) {M : ℝ} (hM : 0 ≤ M) :
    Real.exp (-((cfgCoreR f δref).core.dt / (cfgCoreR f δref).core.τθ)) * M ≤
      (1 - Real.exp (-((cfgCoreR f δref).core.dt / (cfgCoreR f δref).core.τθ))) * (2001 * M) := by
  change Real.exp (-((1 / 100 : ℝ) / 20)) * M ≤ (1 - Real.exp (-((1 / 100 : ℝ) / 20))) * (2001 * M)
  have h := one_sub_exp_neg_ge (x := (1 / 100 : ℝ) / 20) (by norm_num)
  have hq1 : Real.exp (-((1 / 100 : ℝ) / 20)) ≤ 1 := by
    rw [← Real.exp_zero]; exact Real.exp_le_exp.2 (by norm_num)
  have e : (1 / 100 : ℝ) / 20 / (1 + (1 / 100 : ℝ) / 20) = 1 / 2001 := by norm_num
  rw [e] at h
  nlinarith

/-- **cfgCore_refractory_radius_exists.** CFG-CORE (δ_ref = 0): R_r = 0. CFG-CORE-R
    (δ_ref ∈ [0.1, 0.5]): R_r = 31·δ_ref ≤ 15.5 meets δ_ref ≤ (1 − q_r)·R_r
    (q_r = e^{−Δt/τ_ref} = e^{−1/30}). -/
theorem cfgCore_refractory_radius_exists (f : CoreFit) :
    (cfgCore f).core.δref ≤
        (1 - Real.exp (-((cfgCore f).core.dt / (cfgCore f).core.τref))) * 0 ∧
      ∀ δref ∈ Set.Icc (1 / 10 : ℝ) (1 / 2), (cfgCoreR f δref).core.δref ≤
        (1 - Real.exp (-((cfgCoreR f δref).core.dt / (cfgCoreR f δref).core.τref))) *
          (31 * δref) ∧ 31 * δref ≤ 31 / 2 := by
  refine ⟨by simp [cfgCore, cfgCoreR], fun δref hδ => ?_⟩
  change δref ≤ (1 - Real.exp (-((1 / 100 : ℝ) / (3 / 10)))) * (31 * δref) ∧ _
  have h := one_sub_exp_neg_ge (x := (1 / 100 : ℝ) / (3 / 10)) (by norm_num)
  have e : (1 / 100 : ℝ) / (3 / 10) / (1 + (1 / 100 : ℝ) / (3 / 10)) = 1 / 31 := by norm_num
  rw [e] at h
  exact ⟨by nlinarith [hδ.1], by linarith [hδ.2]⟩

/-- **cfgCore_bounded_input_stability.** For every fitted value in the registered ranges of
    CFG-CORE, every valid initial state (empty windows: E₀ = 0) and every pair of observation
    balls there is a certified invariant set, fixed before the inputs, that every bounded input
    and draw sequence respects. -/
theorem cfgCore_bounded_input_stability {f : CoreFit} (hf : f.Registered)
    {s₀ : PipeState Window} {E₀ : ℝ} (hi : InitHyp s₀ E₀) {ce re ci ri : ℝ} (hre : 0 ≤ re)
    (hri : 0 ≤ ri) :
    ∃ K : CoreBox, ∃ B : CalBounds, B.ce = ce ∧ B.re = re ∧ B.ci = ci ∧ B.ri = ri ∧
      PipeCalAdmissible (cfgCore f) K B ∧ ∀ xe xi u : ℕ → ℝ, (∀ n, |xe n - ce| ≤ re) →
        (∀ n, |xi n - ci| ≤ ri) →
          ∀ n, ConcreteInv (cfgCore f) K B.box (traj refWindow (cfgCore f) s₀ xe xi u n) :=
  stability_certificate_exists (cfgCore_admissible_certified hf le_rfl) hi hre hri

/-- **cfgCoreR_bounded_input_stability.** The same for CFG-CORE-R, δ_ref ∈ [0.1, 0.5]. -/
theorem cfgCoreR_bounded_input_stability {f : CoreFit} (hf : f.Registered) {δref : ℝ}
    (hδ : δref ∈ Set.Icc (1 / 10 : ℝ) (1 / 2)) {s₀ : PipeState Window} {E₀ : ℝ}
    (hi : InitHyp s₀ E₀) {ce re ci ri : ℝ} (hre : 0 ≤ re) (hri : 0 ≤ ri) :
    ∃ K : CoreBox, ∃ B : CalBounds, B.ce = ce ∧ B.re = re ∧ B.ci = ci ∧ B.ri = ri ∧
      PipeCalAdmissible (cfgCoreR f δref) K B ∧ ∀ xe xi u : ℕ → ℝ, (∀ n, |xe n - ce| ≤ re) →
        (∀ n, |xi n - ci| ≤ ri) → ∀ n,
          ConcreteInv (cfgCoreR f δref) K B.box (traj refWindow (cfgCoreR f δref) s₀ xe xi u n) :=
  stability_certificate_exists (cfgCore_admissible_certified hf (by linarith [hδ.1])) hi hre hri

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.gainStep_eq_channel' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.gainStep_eq_channel

/-- info: 'Apgi.learning_regime_error' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.learning_regime_error

/-- info: 'Apgi.learning_regime_interval' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.learning_regime_interval

/-- info: 'Apgi.learning_regime_contracting' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.learning_regime_contracting

/-- info: 'Apgi.learning_regime_overshoot' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.learning_regime_overshoot

/-- info: 'Apgi.learning_regime_unstable' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.learning_regime_unstable

/-- info: 'Apgi.learning_regime_strict_growth' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.learning_regime_strict_growth

/-- info: 'Apgi.prediction_ball_step' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.prediction_ball_step

/-- info: 'Apgi.ballBudget_mono' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.ballBudget_mono

/-- info: 'Apgi.prediction_ball_radius' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.prediction_ball_radius

/-- info: 'Apgi.standardize_sharp_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.standardize_sharp_bound

/-- info: 'Apgi.refWindow_sd_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_sd_zero

/-- info: 'Apgi.surprise_state_dependent_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.surprise_state_dependent_bound

/-- info: 'Apgi.allostatic_forcing_interval_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.allostatic_forcing_interval_bound

/-- info: 'Apgi.valueV_mem_Icc' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.valueV_mem_Icc

/-- info: 'Apgi.thresholdStep_mem_interval' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.thresholdStep_mem_interval

/-- info: 'Apgi.threshold_invariant_interval_sharp' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.threshold_invariant_interval_sharp

/-- info: 'Apgi.forcingBound_eq_Z' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.forcingBound_eq_Z

/-- info: 'Apgi.mem_box_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.mem_box_iff

/-- info: 'Apgi.forcing_le_of_z_bounds' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.forcing_le_of_z_bounds

/-- info: 'Apgi.pipeStep_preserves_calInv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeStep_preserves_calInv

/-- info: 'Apgi.pipeline_calibrated_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_calibrated_stability

/-- info: 'Apgi.pipeline_contracting_regime_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_contracting_regime_stability

/-- info: 'Apgi.certRadius_ball' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.certRadius_ball

/-- info: 'Apgi.stability_certificate' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.stability_certificate

/-- info: 'Apgi.stability_certificate_exists' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.stability_certificate_exists

/-- info: 'Apgi.cfgCore_admissible_certified' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.cfgCore_admissible_certified

/-- info: 'Apgi.cfgCore_learning_gain_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.cfgCore_learning_gain_bounded

/-- info: 'Apgi.one_sub_exp_neg_ge' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.one_sub_exp_neg_ge

/-- info: 'Apgi.cfgCore_threshold_radius_exists' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.cfgCore_threshold_radius_exists

/-- info: 'Apgi.cfgCore_refractory_radius_exists' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.cfgCore_refractory_radius_exists

/-- info: 'Apgi.cfgCore_bounded_input_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.cfgCore_bounded_input_stability

/-- info: 'Apgi.cfgCoreR_bounded_input_stability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.cfgCoreR_bounded_input_stability
