module

public import Apgi.BoundedStability

/-!
# The concrete sliding-window reference estimator (EQ-STD-1)

`pipeline_bounded_input_stability` takes the reference estimator as an abstract
`RefEstimator` and therefore assumes, along the trajectory, a bound on the reference mean.
This module removes that assumption for the estimator the reference implementation uses.

**The estimator** (`apgi_ref._ref_stats` and the window update in `apgi_ref.pipeline_step`):

* the window is a list of past prediction errors, oldest first; the initial window is empty
  (`apgi_ref.initial_state`);
* a `Window` carries its capacity N and its entries; `refPush N w ε` appends ε and keeps
  the last `N` entries (Python:
  `s[key].append(eps); del s[key][:-N]` with `N = max(2, round(T/dt))`, i.e. 500 for the
  exteroceptive and 1000 for the interoceptive channel at the CFG-CORE defaults);
* with fewer than two entries the statistics are (μ, σ) = (0, 1); otherwise μ is the sample
  mean and σ the *population* standard deviation √(Σ(w − μ)²/n).

The statistics are read before the current error is pushed (`pipeLog` uses `s.e.ref`;
`channelUpdate` pushes afterwards), so the current sample is excluded from its own
standardization (`refWindow_excludes_current`).

**What is proved.** If every entry of the window satisfies |w| ≤ E then |μ| ≤ E
(`refWindow_mean_bounded`, for E ≥ 0), the variance is non-negative
(`refWindow_variance_nonneg`) and at most E² (`refWindow_variance_le`), and
0 ≤ σ ≤ max(1, E) (`refWindow_sd_bounded`). A push of a value with |ε| ≤ E preserves the
entry bound (`refWindow_push_preserves_bounds`); the window length after a push is
min(n + 1, N) (`refPush_length`), which covers initialization and partly filled windows.
Along any sequence of pushes the bound holds at every step (`refWindow_traj_invariant`).

In the pipeline the pushed value is ε = x − x̂ with x, x̂ ∈ [a, b], so |ε| ≤ b − a. Hence
`pipeline_stability_concrete_estimator`: the bounded-input stability theorem holds with the
concrete estimator and **without** the reference-mean hypothesis, given only that the initial
windows obey the same entry bound (vacuous for the empty initial windows,
`pipeline_stability_empty_windows`).

**What is not proved.** No positive lower bound on σ: a window of equal errors has σ = 0, so
the 1/ε_stab scaling of the z-score bound remains (see `standardize_sharp_bound` in
`Apgi.Certificates` for the conditional sharper form).
-/

@[expose] public section

namespace Apgi

open Filter

/-! ## The estimator -/

/-- Sample mean of the window; 0 for fewer than two entries (EQ-STD-1, `_ref_stats`). -/
noncomputable def winMean (w : List ℝ) : ℝ :=
  if w.length < 2 then 0 else w.sum / w.length

/-- Population variance of the window about its mean. -/
noncomputable def winVar (w : List ℝ) : ℝ :=
  (w.map fun x => (x - winMean w) ^ 2).sum / w.length

/-- Population standard deviation; 1 for fewer than two entries (EQ-STD-1, `_ref_stats`). -/
noncomputable def winSd (w : List ℝ) : ℝ :=
  if w.length < 2 then 1 else Real.sqrt (winVar w)

/-- Append ε and keep the last N entries (`append` then `del s[key][:-N]`). -/
def refPush (N : ℕ) (w : List ℝ) (ε : ℝ) : List ℝ :=
  (w ++ [ε]).drop (w.length + 1 - N)

/-- A reference window: its capacity N (`max(2, round(T/dt))`, per channel) and its entries,
    oldest first. -/
structure Window where
  cap : ℕ
  buf : List ℝ

/-- The concrete sliding-window estimator. Each channel's window carries its own capacity,
    as in the reference implementation (N = 500 for T_e = 5, N = 1000 for T_i = 10). -/
noncomputable def refWindow : RefEstimator Window where
  mean w := winMean w.buf
  sd w := winSd w.buf
  push w ε := ⟨w.cap, refPush w.cap w.buf ε⟩

/-- Every entry of the list is bounded by E in absolute value. -/
def ListBounded (E : ℝ) (w : List ℝ) : Prop := ∀ x ∈ w, |x| ≤ E

/-- Every entry of the window is bounded by E in absolute value. -/
def WinBounded (E : ℝ) (w : Window) : Prop := ListBounded E w.buf

/-! ## Window structure -/

/-- Length after a push: min(n + 1, N). This covers the empty initial window and every
    partly filled window. -/
theorem refPush_length (N : ℕ) (w : List ℝ) (ε : ℝ) :
    (refPush N w ε).length = min (w.length + 1) N := by
  unfold refPush
  rw [List.length_drop, List.length_append, List.length_singleton]
  omega

/-- For N ≥ 1 a push keeps the newest entry last: refPush N w ε = (oldest dropped) ++ [ε]. -/
theorem refPush_eq_append (N : ℕ) (hN : 1 ≤ N) (w : List ℝ) (ε : ℝ) :
    refPush N w ε = w.drop (w.length + 1 - N) ++ [ε] := by
  unfold refPush
  exact List.drop_append_of_le_length (by omega)

/-- The current sample is excluded from its own standardization: the pipeline reads the
    statistics of the window *before* the push, and pushes the error afterwards. -/
theorem refWindow_excludes_current (p : PipeParams) (s : PipeState Window) (xe xi u : ℝ) :
    (pipeLog refWindow p s xe xi u).ze =
        standardize (predError xe s.e.xhat) (winMean s.e.ref.buf) (winSd s.e.ref.buf)
          p.epsStab ∧
      (pipeLog refWindow p s xe xi u).zi =
        standardize (predError xi s.i.xhat) (winMean s.i.ref.buf) (winSd s.i.ref.buf)
          p.epsStab ∧
      (pipeStep refWindow p s xe xi u).e.ref =
        ⟨s.e.ref.cap, refPush s.e.ref.cap s.e.ref.buf (predError xe s.e.xhat)⟩ ∧
      (pipeStep refWindow p s xe xi u).i.ref =
        ⟨s.i.ref.cap, refPush s.i.ref.cap s.i.ref.buf (predError xi s.i.xhat)⟩ :=
  ⟨rfl, rfl, rfl, rfl⟩

/-- Window capacities never change along a pipeline trajectory. -/
theorem traj_window_cap (p : PipeParams) (s₀ : PipeState Window) (xe xi u : ℕ → ℝ) (n : ℕ) :
    (traj refWindow p s₀ xe xi u n).e.ref.cap = s₀.e.ref.cap ∧
      (traj refWindow p s₀ xe xi u n).i.ref.cap = s₀.i.ref.cap := by
  induction n with
  | zero => exact ⟨rfl, rfl⟩
  | succ n ih => exact ih

/-! ## Bounds on the statistics -/

theorem list_abs_sum_le {E : ℝ} : ∀ {w : List ℝ}, ListBounded E w → |w.sum| ≤ w.length * E
  | [], _ => by simp
  | x :: w, h => by
      have hx := h x (List.mem_cons_self ..)
      have hw : ListBounded E w := fun y hy => h y (List.mem_cons_of_mem _ hy)
      have ih := list_abs_sum_le hw
      rw [List.sum_cons, List.length_cons]
      push_cast
      linarith [abs_add_le x w.sum]

theorem list_sum_sq_le {E : ℝ} : ∀ {w : List ℝ}, ListBounded E w →
    (w.map fun x => x ^ 2).sum ≤ w.length * E ^ 2
  | [], _ => by simp
  | x :: w, h => by
      have hx := h x (List.mem_cons_self ..)
      have hw : ListBounded E w := fun y hy => h y (List.mem_cons_of_mem _ hy)
      have ih := list_sum_sq_le hw
      have hx2 : x ^ 2 ≤ E ^ 2 := by
        rw [← sq_abs x]
        exact pow_le_pow_left₀ (abs_nonneg x) hx 2
      simp only [List.map_cons, List.sum_cons, List.length_cons]
      push_cast
      linarith

/-- Σ(x − c)² = Σx² − 2cΣx + n c², for every centre c. -/
theorem list_sum_sq_sub (c : ℝ) : ∀ w : List ℝ,
    (w.map fun x => (x - c) ^ 2).sum =
      (w.map fun x => x ^ 2).sum - 2 * c * w.sum + w.length * c ^ 2
  | [] => by simp
  | x :: w => by
      simp only [List.map_cons, List.sum_cons, List.length_cons, list_sum_sq_sub c w]
      push_cast
      ring

/-- **refWindow_mean_bounded.** If every entry is at most E ≥ 0 in absolute value, so is the
    mean (the empty and one-entry windows give mean 0). -/
theorem refWindow_mean_bounded {E : ℝ} (hE : 0 ≤ E) {w : List ℝ} (hw : ListBounded E w) :
    |winMean w| ≤ E := by
  unfold winMean
  split_ifs with h
  · simpa using hE
  · have hn : (0 : ℝ) < w.length := by exact_mod_cast (by omega : 0 < w.length)
    rw [abs_div, abs_of_pos hn, div_le_iff₀ hn]
    linarith [list_abs_sum_le hw]

/-- **refWindow_variance_nonneg.** -/
theorem refWindow_variance_nonneg (w : List ℝ) : 0 ≤ winVar w := by
  unfold winVar
  refine div_nonneg (List.sum_nonneg ?_) (Nat.cast_nonneg _)
  intro y hy
  obtain ⟨x, -, rfl⟩ := List.mem_map.1 hy
  positivity

/-- The population variance is at most E² when every entry is bounded by E
    (Σ(x − μ)² = Σx² − nμ² ≤ Σx² ≤ nE² for n ≥ 2). -/
theorem refWindow_variance_le {E : ℝ} {w : List ℝ} (hw : ListBounded E w)
    (h2 : 2 ≤ w.length) : winVar w ≤ E ^ 2 := by
  have hn : (0 : ℝ) < w.length := by exact_mod_cast (by omega : 0 < w.length)
  have hm : winMean w = w.sum / w.length := by
    unfold winMean
    simp [show ¬ w.length < 2 by omega]
  have hsum : w.sum = w.length * winMean w := by
    rw [hm]
    field_simp
  unfold winVar
  rw [list_sum_sq_sub, div_le_iff₀ hn]
  have := list_sum_sq_le hw
  have hsq : 0 ≤ (w.length : ℝ) * winMean w ^ 2 := by positivity
  rw [hsum]
  have e : (w.map fun x => x ^ 2).sum - 2 * winMean w * (w.length * winMean w) +
      w.length * winMean w ^ 2 = (w.map fun x => x ^ 2).sum - w.length * winMean w ^ 2 := by
    ring
  rw [e]
  linarith

/-- **refWindow_sd_bounded.** 0 ≤ σ ≤ max(1, E): σ = 1 for fewer than two entries, otherwise
    σ = √var ≤ |E|. -/
theorem refWindow_sd_bounded {E : ℝ} (hE : 0 ≤ E) {w : List ℝ} (hw : ListBounded E w) :
    0 ≤ winSd w ∧ winSd w ≤ max 1 E := by
  unfold winSd
  split_ifs with h
  · exact ⟨zero_le_one, le_max_left _ _⟩
  · refine ⟨Real.sqrt_nonneg _, le_trans ?_ (le_max_right _ _)⟩
    rw [Real.sqrt_le_left hE]
    exact refWindow_variance_le hw (by omega)

/-- The concrete estimator has a non-negative standard deviation everywhere. -/
theorem refWindow_sdNonneg : refWindow.SdNonneg := by
  intro w
  change 0 ≤ winSd w.buf
  unfold winSd
  split_ifs
  · exact zero_le_one
  · exact Real.sqrt_nonneg _

/-! ## Invariance under pushes -/

/-- **refWindow_push_preserves_bounds.** Pushing a value bounded by E keeps every entry
    bounded by E (the drop only removes entries). -/
theorem refWindow_push_preserves_bounds {E : ℝ} (N : ℕ) {w : List ℝ} (hw : ListBounded E w)
    {ε : ℝ} (hε : |ε| ≤ E) : ListBounded E (refPush N w ε) := by
  intro x hx
  have hx' : x ∈ w ++ [ε] := List.mem_of_mem_drop hx
  rcases List.mem_append.1 hx' with h | h
  · exact hw x h
  · rw [List.mem_singleton.1 h]
    exact hε

/-- The window after t pushes of the sequence ε. -/
def winTraj (N : ℕ) (w₀ : List ℝ) (ε : ℕ → ℝ) : ℕ → List ℝ
  | 0 => w₀
  | t + 1 => refPush N (winTraj N w₀ ε t) (ε t)

/-- **refWindow_traj_invariant.** An initial window and a pushed sequence bounded by E give
    windows bounded by E at every step, and the mean and σ bounds at every step. -/
theorem refWindow_traj_invariant {E : ℝ} (hE : 0 ≤ E) (N : ℕ) {w₀ : List ℝ}
    (h₀ : ListBounded E w₀) {ε : ℕ → ℝ} (hε : ∀ t, |ε t| ≤ E) (t : ℕ) :
    ListBounded E (winTraj N w₀ ε t) ∧ |winMean (winTraj N w₀ ε t)| ≤ E ∧
      0 ≤ winSd (winTraj N w₀ ε t) ∧ winSd (winTraj N w₀ ε t) ≤ max 1 E := by
  have hb : ∀ t, ListBounded E (winTraj N w₀ ε t) := by
    intro t
    induction t with
    | zero => exact h₀
    | succ t ih => exact refWindow_push_preserves_bounds N ih (hε t)
  exact ⟨hb t, refWindow_mean_bounded hE (hb t), refWindow_sd_bounded hE (hb t)⟩

/-- The window length after t pushes from the empty window is min(t, N). -/
theorem winTraj_empty_length (N : ℕ) (ε : ℕ → ℝ) (t : ℕ) :
    (winTraj N [] ε t).length = min t N := by
  induction t with
  | zero => simp [winTraj]
  | succ t ih =>
      change (refPush N (winTraj N [] ε t) (ε t)).length = _
      rw [refPush_length, ih]
      omega

/-! ## The pipeline with the concrete estimator -/

/-- The pushed error is bounded by the width of the observation interval. -/
theorem predError_abs_le_width {a b x xhat : ℝ} (hx : x ∈ Set.Icc a b)
    (hxh : xhat ∈ Set.Icc a b) : |predError x xhat| ≤ b - a := by
  have h := predError_sub_mean_le (μ := 0) (Mμ := 0) hx hxh (by simp)
  simpa using h

/-- The joint invariant: bounded-input invariant plus bounded reference windows. -/
structure ConcreteInv (p : PipeParams) (K : CoreBox) (I : InputBounds)
    (s : PipeState Window) : Prop where
  stable : PipeStableInv p K I s
  winE : WinBounded I.μe s.e.ref
  winI : WinBounded I.μi s.i.ref

/-- **pipeline_stability_concrete_estimator.** With the sliding-window estimator (any
    capacities), bounded observations, `PipeStableAdmissible` parameters with reference-mean
    radii at least the interval widths (b − a ≤ μ), and initial windows bounded by those radii,
    the bounded-input invariant and the window bounds hold at every step, for every draw
    sequence. The reference-mean hypothesis of `pipeline_bounded_input_stability` is derived,
    not assumed. -/
theorem pipeline_stability_concrete_estimator {p : PipeParams} {K : CoreBox}
    {I : InputBounds} (hA : PipeStableAdmissible p K I) (hwe : I.be - I.ae ≤ I.μe)
    (hwi : I.bi - I.ai ≤ I.μi) {s₀ : PipeState Window} (h₀ : PipeStableInv p K I s₀)
    (hw₀e : WinBounded I.μe s₀.e.ref) (hw₀i : WinBounded I.μi s₀.i.ref)
    (xe xi u : ℕ → ℝ) (hxe : ∀ n, xe n ∈ Set.Icc I.ae I.be)
    (hxi : ∀ n, xi n ∈ Set.Icc I.ai I.bi) :
    ∀ n, ConcreteInv p K I (traj refWindow p s₀ xe xi u n) := by
  have hμe0 : 0 ≤ I.μe := by linarith [h₀.xhatE.1, h₀.xhatE.2]
  have hμi0 : 0 ≤ I.μi := by linarith [h₀.xhatI.1, h₀.xhatI.2]
  intro n
  induction n with
  | zero => exact ⟨h₀, hw₀e, hw₀i⟩
  | succ n ih =>
      obtain ⟨hs, he, hi⟩ := ih
      refine ⟨pipeStep_preserves_stableInv refWindow hA refWindow_sdNonneg hs (u n)
        (hxe n) (hxi n) (refWindow_mean_bounded hμe0 he) (refWindow_mean_bounded hμi0 hi),
        ?_, ?_⟩
      · exact refWindow_push_preserves_bounds _ he
          (le_trans (predError_abs_le_width (hxe n) hs.xhatE) hwe)
      · exact refWindow_push_preserves_bounds _ hi
          (le_trans (predError_abs_le_width (hxi n) hs.xhatI) hwi)

/-- The empty initial windows of `apgi_ref.initial_state` satisfy the window hypothesis
    vacuously: stability with the concrete estimator from empty windows. -/
theorem pipeline_stability_empty_windows {p : PipeParams} {K : CoreBox}
    {I : InputBounds} (hA : PipeStableAdmissible p K I) (hwe : I.be - I.ae ≤ I.μe)
    (hwi : I.bi - I.ai ≤ I.μi) {s₀ : PipeState Window} (h₀ : PipeStableInv p K I s₀)
    (he : s₀.e.ref.buf = []) (hi : s₀.i.ref.buf = []) (xe xi u : ℕ → ℝ)
    (hxe : ∀ n, xe n ∈ Set.Icc I.ae I.be) (hxi : ∀ n, xi n ∈ Set.Icc I.ai I.bi) :
    ∀ n, PipeStableInv p K I (traj refWindow p s₀ xe xi u n) := fun n =>
  (pipeline_stability_concrete_estimator hA hwe hwi h₀
    (by intro x hx; rw [he] at hx; cases hx) (by intro x hx; rw [hi] at hx; cases hx)
    xe xi u hxe hxi n).stable

/-- The threshold ultimate bound with the concrete estimator: no reference-mean hypothesis. -/
theorem pipeline_theta_eventually_concrete {p : PipeParams} {K : CoreBox}
    {I : InputBounds} (hA : PipeStableAdmissible p K I) (hwe : I.be - I.ae ≤ I.μe)
    (hwi : I.bi - I.ai ≤ I.μi) (hdt : 0 < p.core.dt) (hτ : 0 < p.core.τθ)
    {s₀ : PipeState Window} (h₀ : PipeStableInv p K I s₀)
    (hw₀e : WinBounded I.μe s₀.e.ref) (hw₀i : WinBounded I.μi s₀.i.ref) (xe xi u : ℕ → ℝ)
    (hxe : ∀ n, xe n ∈ Set.Icc I.ae I.be) (hxi : ∀ n, xi n ∈ Set.Icc I.ai I.bi)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n in atTop, |(traj refWindow p s₀ xe xi u n).core.θ - p.core.θ₀| ≤
      Real.exp (-(p.core.dt / p.core.τθ)) * forcingBound p K I /
        (1 - Real.exp (-(p.core.dt / p.core.τθ))) + ε := by
  have hinv := pipeline_stability_concrete_estimator hA hwe hwi h₀ hw₀e hw₀i xe xi u hxe hxi
  have hμe0 : 0 ≤ I.μe := by linarith [h₀.xhatE.1, h₀.xhatE.2]
  have hμi0 : 0 ≤ I.μi := by linarith [h₀.xhatI.1, h₀.xhatI.2]
  exact pipeline_theta_eventually refWindow hA refWindow_sdNonneg hdt hτ h₀ xe xi u
    hxe hxi (fun n => refWindow_mean_bounded hμe0 (hinv n).winE)
    (fun n => refWindow_mean_bounded hμi0 (hinv n).winI) hε

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.refPush_length' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refPush_length

/-- info: 'Apgi.refPush_eq_append' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refPush_eq_append

/-- info: 'Apgi.refWindow_excludes_current' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_excludes_current

/-- info: 'Apgi.traj_window_cap' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.traj_window_cap

/-- info: 'Apgi.list_abs_sum_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.list_abs_sum_le

/-- info: 'Apgi.list_sum_sq_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.list_sum_sq_le

/-- info: 'Apgi.list_sum_sq_sub' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.list_sum_sq_sub

/-- info: 'Apgi.refWindow_mean_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_mean_bounded

/-- info: 'Apgi.refWindow_variance_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_variance_nonneg

/-- info: 'Apgi.refWindow_variance_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_variance_le

/-- info: 'Apgi.refWindow_sd_bounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_sd_bounded

/-- info: 'Apgi.refWindow_sdNonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_sdNonneg

/-- info: 'Apgi.refWindow_push_preserves_bounds' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_push_preserves_bounds

/-- info: 'Apgi.refWindow_traj_invariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.refWindow_traj_invariant

/-- info: 'Apgi.winTraj_empty_length' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.winTraj_empty_length

/-- info: 'Apgi.predError_abs_le_width' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.predError_abs_le_width

/-- info: 'Apgi.pipeline_stability_concrete_estimator' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_stability_concrete_estimator

/-- info: 'Apgi.pipeline_stability_empty_windows' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_stability_empty_windows

/-- info: 'Apgi.pipeline_theta_eventually_concrete' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeline_theta_eventually_concrete
