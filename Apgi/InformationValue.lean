module

public import Apgi.BroadcastGraph
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-!
# The information value of a broadcast message (proposed extension, EQ-BCAST-3)

A recipient predicts a target Y from its own history H, with or without the broadcast message M.
All three are finite; `Joint` is their joint pmf. Under log loss (nats) the best predictor
without M is p(y | h), with M it is p(y | h, m) (`posterior_optimal`: no predictor does better),
and the gain from the message is the conditional mutual information:

  E[L_without] − E[L_with] = I(Y; M | H)                      (`info_value_eq_condMI`)

with I(Y; M | H) ≥ 0 (`condMI_nonneg`, Gibbs' inequality from log x ≤ x − 1), equal to 0 when M
carries no information about Y beyond H (`condMI_zero_of_condIndep`), at most the message
entropy bound log |M| (`condMI_le_log_card`), never increased by recipient-side processing
f(M) (`condMI_push_le`, the conditional data-processing inequality), and the benefit of any
actual predictor is at most I (`benefit_le_condMI`). Without ignition the delivered message is
the constant `none` and carries no information (`broadcast_off_no_information`).

These are statements about a model of a recipient, in nats. They do not identify B(t) with
information, do not say which recipients exist, and do not convert nats to energy: any link
from I to κ (ATP per bit) needs a separately justified calibration.
-/

@[expose] public section

namespace Apgi

open Finset Real

/-- The pointwise Gibbs bound p − r ≤ p·log(p/r) for p, r ≥ 0 with r > 0 wherever p > 0. -/
theorem sub_le_mul_log_div {p r : ℝ} (hp : 0 ≤ p) (hr : 0 ≤ r) (hpr : 0 < p → 0 < r) :
    p - r ≤ p * Real.log (p / r) := by
  rcases hp.eq_or_lt with h | h
  · subst h
    simp [hr]
  · have hr' := hpr h
    have h1 := Real.log_le_sub_one_of_pos (div_pos hr' h)
    have h2 : Real.log (p / r) = -Real.log (r / p) := by rw [← Real.log_inv, inv_div]
    have h3 : p * (r / p - 1) = r - p := by field_simp
    rw [h2]
    nlinarith [mul_le_mul_of_nonneg_left h1 h.le]

/-- **gibbs_inequality.** For a pmf p and a sub-pmf r with r > 0 wherever p > 0,
    Σ p log(p/r) ≥ 0. -/
theorem gibbs_inequality {X : Type*} [Fintype X] {p r : X → ℝ} (hp : ∀ x, 0 ≤ p x)
    (hp1 : ∑ x, p x = 1) (hr : ∀ x, 0 ≤ r x) (hr1 : ∑ x, r x ≤ 1)
    (hpr : ∀ x, 0 < p x → 0 < r x) : 0 ≤ ∑ x, p x * Real.log (p x / r x) := by
  have := Finset.sum_le_sum fun x (_ : x ∈ univ) => sub_le_mul_log_div (hp x) (hr x) (hpr x)
  rw [Finset.sum_sub_distrib, hp1] at this
  linarith

/-- **entropy_le_log_card.** H(p) = −Σ p log p ≤ log |X|. -/
theorem entropy_le_log_card {X : Type*} [Fintype X] {p : X → ℝ} (hp : ∀ x, 0 ≤ p x)
    (hp1 : ∑ x, p x = 1) : -∑ x, p x * Real.log (p x) ≤ Real.log (Fintype.card X) := by
  have hc : (0 : ℝ) < Fintype.card X := by
    rcases isEmpty_or_nonempty X with h | h
    · simp at hp1
    · exact_mod_cast Fintype.card_pos
  have g := gibbs_inequality hp hp1 (r := fun _ => 1 / (Fintype.card X : ℝ))
    (fun _ => by positivity) (by simp [hc.ne']) (fun _ _ => by positivity)
  have e : ∀ x, p x * Real.log (p x / (1 / (Fintype.card X : ℝ))) =
      p x * Real.log (p x) + p x * Real.log (Fintype.card X) := by
    intro x
    rcases (hp x).eq_or_lt with h | h
    · simp [← h]
    · rw [div_div_eq_mul_div, div_one, Real.log_mul h.ne' hc.ne']
      ring
  simp only [e, Finset.sum_add_distrib, ← Finset.sum_mul, hp1, one_mul] at g
  linarith

variable {H M Y : Type*} [Fintype H] [Fintype M] [Fintype Y]

/-- A joint pmf of history H, message M and target Y. -/
structure Joint (H M Y : Type*) [Fintype H] [Fintype M] [Fintype Y] where
  p : H → M → Y → ℝ
  nonneg : ∀ h m y, 0 ≤ p h m y
  sum_one : ∑ h, ∑ m, ∑ y, p h m y = 1


variable (J : Joint H M Y)

/-- p(h, m). -/
def Joint.pHM (h : H) (m : M) : ℝ := ∑ y, J.p h m y
/-- p(h, y). -/
def Joint.pHY (h : H) (y : Y) : ℝ := ∑ m, J.p h m y
/-- p(h). -/
def Joint.pH (h : H) : ℝ := ∑ m, ∑ y, J.p h m y

/-- Expected log loss of the predictor q(y | h, m). -/
noncomputable def Joint.lossOf (q : H → M → Y → ℝ) : ℝ :=
  -∑ h, ∑ m, ∑ y, J.p h m y * Real.log (q h m y)

/-- Expected log loss of the posterior p(y | h, m) (the recipient uses the message). -/
noncomputable def Joint.lossWith : ℝ := J.lossOf fun h m y => J.p h m y / J.pHM h m

/-- Expected log loss of p(y | h) (the recipient ignores the message). -/
noncomputable def Joint.lossWithout : ℝ := J.lossOf fun h _ y => J.pHY h y / J.pH h

/-- Conditional mutual information I(Y; M | H), in nats. -/
noncomputable def Joint.condMI : ℝ :=
  ∑ h, ∑ m, ∑ y, J.p h m y * Real.log (J.p h m y * J.pH h / (J.pHM h m * J.pHY h y))

theorem Joint.pHM_nonneg (h : H) (m : M) : 0 ≤ J.pHM h m :=
  Finset.sum_nonneg fun y _ => J.nonneg h m y

theorem Joint.pHY_nonneg (h : H) (y : Y) : 0 ≤ J.pHY h y :=
  Finset.sum_nonneg fun m _ => J.nonneg h m y

theorem Joint.pH_nonneg (h : H) : 0 ≤ J.pH h :=
  Finset.sum_nonneg fun m _ => J.pHM_nonneg h m

theorem Joint.le_pHM (h : H) (m : M) (y : Y) : J.p h m y ≤ J.pHM h m :=
  Finset.single_le_sum (fun y _ => J.nonneg h m y) (mem_univ y)

theorem Joint.le_pHY (h : H) (m : M) (y : Y) : J.p h m y ≤ J.pHY h y :=
  Finset.single_le_sum (fun m _ => J.nonneg h m y) (mem_univ m)

theorem Joint.pHM_le_pH (h : H) (m : M) : J.pHM h m ≤ J.pH h :=
  Finset.single_le_sum (fun m _ => J.pHM_nonneg h m) (mem_univ m)

theorem Joint.sum_pHM (h : H) : ∑ m, J.pHM h m = J.pH h := rfl

theorem Joint.sum_pHY (h : H) : ∑ y, J.pHY h y = J.pH h := by
  unfold pHY pH
  exact Finset.sum_comm

theorem Joint.sum_pH : ∑ h, J.pH h = 1 := J.sum_one

/-- **info_value_eq_condMI.** E[L_without] − E[L_with] = I(Y; M | H). -/
theorem Joint.info_value_eq_condMI : J.lossWithout - J.lossWith = J.condMI := by
  have e : ∀ h m y, J.p h m y * Real.log (J.p h m y * J.pH h / (J.pHM h m * J.pHY h y)) =
      J.p h m y * Real.log (J.p h m y / J.pHM h m) -
        J.p h m y * Real.log (J.pHY h y / J.pH h) := by
    intro h m y
    rcases (J.nonneg h m y).eq_or_lt with hp | hp
    · simp [← hp]
    · have h1 := hp.trans_le (J.le_pHM h m y)
      have h2 := hp.trans_le (J.le_pHY h m y)
      have h3 := h1.trans_le (J.pHM_le_pH h m)
      have ea : J.p h m y * J.pH h / (J.pHM h m * J.pHY h y) =
          (J.p h m y / J.pHM h m) / (J.pHY h y / J.pH h) := by
        field_simp
      rw [ea, Real.log_div (div_pos hp h1).ne' (div_pos h2 h3).ne']
      ring
  simp only [condMI, e, Finset.sum_sub_distrib, lossWithout, lossWith, lossOf]
  ring

/-- **condMI_nonneg.** I(Y; M | H) ≥ 0 (Gibbs). -/
theorem Joint.condMI_nonneg : 0 ≤ J.condMI := by
  set r : H → M → Y → ℝ := fun h m y => J.pHM h m * J.pHY h y / J.pH h
  have hpt : ∀ h m y, J.p h m y - r h m y ≤
      J.p h m y * Real.log (J.p h m y * J.pH h / (J.pHM h m * J.pHY h y)) := by
    intro h m y
    have e : J.p h m y * J.pH h / (J.pHM h m * J.pHY h y) = J.p h m y / r h m y := by
      simp only [r]
      rw [div_div_eq_mul_div]
    rw [e]
    refine sub_le_mul_log_div (J.nonneg h m y) ?_ fun hp => ?_
    · exact div_nonneg (mul_nonneg (J.pHM_nonneg h m) (J.pHY_nonneg h y)) (J.pH_nonneg h)
    · have h1 := hp.trans_le (J.le_pHM h m y)
      exact div_pos (mul_pos h1 (hp.trans_le (J.le_pHY h m y))) (h1.trans_le (J.pHM_le_pH h m))
  have hr : ∀ h, ∑ m, ∑ y, r h m y = J.pH h := by
    intro h
    simp only [r, ← Finset.sum_div, ← Finset.mul_sum, ← Finset.sum_mul, sum_pHY, sum_pHM]
    exact mul_self_div_self _
  have := Finset.sum_le_sum fun h (_ : h ∈ univ) => Finset.sum_le_sum fun m (_ : m ∈ univ) =>
    Finset.sum_le_sum fun y (_ : y ∈ univ) => hpt h m y
  simp only [Finset.sum_sub_distrib, hr, sum_pH, J.sum_one] at this
  unfold condMI
  linarith

/-- **posterior_optimal.** No predictor q (a sub-pmf in y for each (h, m), positive where the
    data have mass) has lower expected log loss than the posterior. -/
theorem Joint.posterior_optimal (q : H → M → Y → ℝ) (hq : ∀ h m y, 0 ≤ q h m y)
    (hq1 : ∀ h m, ∑ y, q h m y ≤ 1) (hqp : ∀ h m y, 0 < J.p h m y → 0 < q h m y) :
    J.lossWith ≤ J.lossOf q := by
  set r : H → M → Y → ℝ := fun h m y => J.pHM h m * q h m y
  have hpt : ∀ h m y, J.p h m y - r h m y ≤
      J.p h m y * Real.log (J.p h m y / J.pHM h m) - J.p h m y * Real.log (q h m y) := by
    intro h m y
    rcases (J.nonneg h m y).eq_or_lt with hp | hp
    · simp only [← hp, zero_sub, zero_mul, sub_zero, neg_nonpos, r]
      exact mul_nonneg (J.pHM_nonneg h m) (hq h m y)
    · have h1 := hp.trans_le (J.le_pHM h m y)
      have h2 := hqp h m y hp
      have := sub_le_mul_log_div (J.nonneg h m y) (mul_nonneg (J.pHM_nonneg h m) (hq h m y))
        fun _ => mul_pos h1 h2
      rw [← div_div, Real.log_div (div_pos hp h1).ne' h2.ne', mul_sub] at this
      exact this
  have hr : ∀ h, ∑ m, ∑ y, r h m y ≤ J.pH h := by
    intro h
    simp only [r, ← Finset.mul_sum]
    refine le_trans (Finset.sum_le_sum fun m _ => ?_) (le_of_eq (J.sum_pHM h))
    exact mul_le_of_le_one_right (J.pHM_nonneg h m) (hq1 h m)
  have := Finset.sum_le_sum fun h (_ : h ∈ univ) => Finset.sum_le_sum fun m (_ : m ∈ univ) =>
    Finset.sum_le_sum fun y (_ : y ∈ univ) => hpt h m y
  simp only [Finset.sum_sub_distrib, J.sum_one] at this
  have hsum : ∑ h, ∑ m, ∑ y, r h m y ≤ 1 :=
    le_trans (Finset.sum_le_sum fun h _ => hr h) (le_of_eq J.sum_pH)
  unfold lossWith lossOf
  linarith

/-- **benefit_le_condMI.** The predictive benefit of the message for any admissible predictor
    is at most I(Y; M | H). -/
theorem Joint.benefit_le_condMI (q : H → M → Y → ℝ) (hq : ∀ h m y, 0 ≤ q h m y)
    (hq1 : ∀ h m, ∑ y, q h m y ≤ 1) (hqp : ∀ h m y, 0 < J.p h m y → 0 < q h m y) :
    J.lossWithout - J.lossOf q ≤ J.condMI := by
  rw [← J.info_value_eq_condMI]
  linarith [J.posterior_optimal q hq hq1 hqp]

/-- **condMI_zero_of_condIndep.** If M is conditionally independent of Y given H
    (p(h,m,y)p(h) = p(h,m)p(h,y)), the message carries no information: I = 0. -/
theorem Joint.condMI_zero_of_condIndep
    (hci : ∀ h m y, J.p h m y * J.pH h = J.pHM h m * J.pHY h y) :
    J.condMI = 0 := by
  unfold condMI
  refine Finset.sum_eq_zero fun h _ => Finset.sum_eq_zero fun m _ =>
    Finset.sum_eq_zero fun y _ => ?_
  rcases (J.nonneg h m y).eq_or_lt with hp | hp
  · simp [← hp]
  · have h1 := hp.trans_le (J.le_pHM h m y)
    have h2 := hp.trans_le (J.le_pHY h m y)
    rw [hci, div_self (mul_pos h1 h2).ne', Real.log_one, mul_zero]

/-- **condMI_le_log_card.** I(Y; M | H) ≤ H(M | H) ≤ log |M|: a message from a finite alphabet
    carries at most log |M| nats about anything. -/
theorem Joint.condMI_le_log_card : J.condMI ≤ Real.log (Fintype.card M) := by
  -- I = Σ p log(p/p(h,y)) + Σ p(h,m) log(p(h)/p(h,m)); the first sum is ≤ 0.
  have hsplit : ∀ h m y, J.p h m y * Real.log (J.p h m y * J.pH h / (J.pHM h m * J.pHY h y)) ≤
      J.p h m y * Real.log (J.pH h / J.pHM h m) := by
    intro h m y
    rcases (J.nonneg h m y).eq_or_lt with hp | hp
    · simp [← hp]
    · have h1 := hp.trans_le (J.le_pHM h m y)
      have h2 := hp.trans_le (J.le_pHY h m y)
      have h3 := h1.trans_le (J.pHM_le_pH h m)
      have ea : J.p h m y * J.pH h / (J.pHM h m * J.pHY h y) =
          (J.p h m y / J.pHY h y) * (J.pH h / J.pHM h m) := by
        field_simp
      rw [ea, Real.log_mul (div_pos hp h2).ne' (div_pos h3 h1).ne', mul_add]
      have : Real.log (J.p h m y / J.pHY h y) ≤ 0 :=
        Real.log_nonpos (div_nonneg hp.le h2.le) ((div_le_one h2).2 (J.le_pHY h m y))
      nlinarith
  have hmarg : ∀ h m, ∑ y, J.p h m y * Real.log (J.pH h / J.pHM h m) =
      J.pHM h m * Real.log (J.pH h / J.pHM h m) := fun h m => by
    rw [← Finset.sum_mul]; rfl
  -- Gibbs on (h, m): Σ p(h,m) log(p(h,m)|M|/p(h)) ≥ 0.
  have hne : Nonempty M := by
    by_contra hM
    rw [not_nonempty_iff] at hM
    have := J.sum_one
    simp at this
  have hc : (0 : ℝ) < Fintype.card M := by exact_mod_cast Fintype.card_pos
  have hg : ∀ h m, J.pHM h m * Real.log (J.pH h / J.pHM h m) ≤
      J.pHM h m * Real.log (Fintype.card M) - (J.pHM h m - J.pH h / Fintype.card M) := by
    intro h m
    have := sub_le_mul_log_div (J.pHM_nonneg h m)
      (div_nonneg (J.pH_nonneg h) hc.le) (r := J.pH h / Fintype.card M)
      fun hp => div_pos (hp.trans_le (J.pHM_le_pH h m)) hc
    rcases (J.pHM_nonneg h m).eq_or_lt with hp | hp
    · rw [← hp] at this ⊢
      simp only [zero_mul, zero_sub, sub_neg_eq_add, zero_add] at this ⊢
      linarith
    · have h3 := hp.trans_le (J.pHM_le_pH h m)
      have e : J.pHM h m / (J.pH h / Fintype.card M) =
          Fintype.card M / (J.pH h / J.pHM h m) := by field_simp
      rw [e, Real.log_div hc.ne' (div_pos h3 hp).ne', mul_sub] at this
      linarith
  have hrow : ∀ h, ∑ m, (J.pHM h m - J.pH h / Fintype.card M) = 0 := fun h => by
    rw [Finset.sum_sub_distrib, sum_pHM, Finset.sum_const, card_univ, nsmul_eq_mul,
      mul_div_cancel₀ _ hc.ne', sub_self]
  have e1 : ∀ h, ∑ m, (J.pHM h m * Real.log (Fintype.card M) -
      (J.pHM h m - J.pH h / Fintype.card M)) = J.pH h * Real.log (Fintype.card M) := fun h => by
    rw [Finset.sum_sub_distrib, ← Finset.sum_mul, sum_pHM, hrow h, sub_zero]
  calc J.condMI ≤ ∑ h, ∑ m, ∑ y, J.p h m y * Real.log (J.pH h / J.pHM h m) :=
        Finset.sum_le_sum fun h _ => Finset.sum_le_sum fun m _ =>
          Finset.sum_le_sum fun y _ => hsplit h m y
    _ = ∑ h, ∑ m, J.pHM h m * Real.log (J.pH h / J.pHM h m) := by simp only [hmarg]
    _ ≤ ∑ h, ∑ m, (J.pHM h m * Real.log (Fintype.card M) -
          (J.pHM h m - J.pH h / Fintype.card M)) :=
        Finset.sum_le_sum fun h _ => Finset.sum_le_sum fun m _ => hg h m
    _ = Real.log (Fintype.card M) := by
        simp only [e1, ← Finset.sum_mul, sum_pH, one_mul]

/-! ## Recipient-side processing: the conditional data-processing inequality -/

variable {M' : Type*} [Fintype M'] [DecidableEq M']

/-- The joint law of (H, f(M), Y). -/
def Joint.push (f : M → M') : Joint H M' Y where
  p h m' y := ∑ m ∈ univ.filter (fun m => f m = m'), J.p h m y
  nonneg h m' y := Finset.sum_nonneg fun m _ => J.nonneg h m y
  sum_one := by
    rw [← J.sum_one]
    refine Finset.sum_congr rfl fun h _ => ?_
    calc ∑ m', ∑ y, ∑ m ∈ univ.filter (fun m => f m = m'), J.p h m y
        = ∑ y, ∑ m', ∑ m ∈ univ.filter (fun m => f m = m'), J.p h m y := Finset.sum_comm
      _ = ∑ y, ∑ m, J.p h m y :=
          Finset.sum_congr rfl fun y _ => Finset.sum_fiberwise univ f fun m => J.p h m y
      _ = ∑ m, ∑ y, J.p h m y := Finset.sum_comm

theorem Joint.le_push_p (f : M → M') (h : H) (m : M) (y : Y) :
    J.p h m y ≤ (J.push f).p h (f m) y :=
  Finset.single_le_sum (f := fun m => J.p h m y) (fun m _ => J.nonneg h m y)
    (by simp : m ∈ univ.filter (fun m'' => f m'' = f m))

theorem Joint.push_pHY (f : M → M') (h : H) (y : Y) : (J.push f).pHY h y = J.pHY h y :=
  Finset.sum_fiberwise univ f fun m => J.p h m y

theorem Joint.push_pH (f : M → M') (h : H) : (J.push f).pH h = J.pH h := by
  rw [← (J.push f).sum_pHY, ← J.sum_pHY]
  exact Finset.sum_congr rfl fun y _ => J.push_pHY f h y

/-- Summing g(f m)·p(h, m, y) over m is summing g(m')·p'(h, m', y) over m'. -/
theorem Joint.sum_comp_push (f : M → M') (h : H) (y : Y) (g : M' → ℝ) :
    ∑ m, J.p h m y * g (f m) = ∑ m', (J.push f).p h m' y * g m' := by
  rw [← Finset.sum_fiberwise univ f fun m => J.p h m y * g (f m)]
  refine Finset.sum_congr rfl fun m' _ => ?_
  rw [show (J.push f).p h m' y = ∑ m ∈ univ.filter (fun m => f m = m'), J.p h m y from rfl,
    Finset.sum_mul]
  refine Finset.sum_congr rfl fun m hm => ?_
  rw [(Finset.mem_filter.1 hm).2]

/-- **condMI_push_le.** Processing the message cannot add information about Y:
    I(Y; f(M) | H) ≤ I(Y; M | H). -/
theorem Joint.condMI_push_le (f : M → M') : (J.push f).condMI ≤ J.condMI := by
  set J' := J.push f
  set q : H → M → Y → ℝ := fun h m y => J'.p h (f m) y / J'.pHM h (f m)
  have hq : ∀ h m y, 0 ≤ q h m y := fun h m y =>
    div_nonneg (J'.nonneg h (f m) y) (J'.pHM_nonneg h (f m))
  have hq1 : ∀ h m, ∑ y, q h m y ≤ 1 := fun h m => by
    simp only [q, ← Finset.sum_div]
    exact div_self_le_one _
  have hqp : ∀ h m y, 0 < J.p h m y → 0 < q h m y := fun h m y hp => by
    have h1 := hp.trans_le (J.le_push_p f h m y)
    exact div_pos h1 (h1.trans_le (J'.le_pHM h (f m) y))
  have hloss : J.lossOf q = J'.lossWith := by
    unfold lossOf lossWith lossOf
    congr 1
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [Finset.sum_comm, Finset.sum_comm (f := fun m' y => J'.p h m' y * _)]
    exact Finset.sum_congr rfl fun y _ =>
      J.sum_comp_push f h y fun m' => Real.log (J'.p h m' y / J'.pHM h m')
  have hwo : J'.lossWithout = J.lossWithout := by
    unfold lossWithout lossOf
    congr 1
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [Finset.sum_comm, Finset.sum_comm (f := fun m y => J.p h m y * _)]
    refine Finset.sum_congr rfl fun y _ => ?_
    dsimp only
    rw [← Finset.sum_mul, ← Finset.sum_mul]
    change J'.pHY h y * _ = J.pHY h y * _
    rw [show J'.pHY h y = J.pHY h y from J.push_pHY f h y,
      show J'.pH h = J.pH h from J.push_pH f h]
  have := J.posterior_optimal q hq hq1 hqp
  rw [← J.info_value_eq_condMI, ← J'.info_value_eq_condMI, hwo]
  linarith

/-- A message that is constant carries no information. -/
theorem Joint.condMI_push_const (c : M') : (J.push fun _ => c).condMI = 0 := by
  refine (J.push fun _ => c).condMI_zero_of_condIndep fun h m' y => ?_
  rw [push_pHY, push_pH]
  by_cases hm : m' = c
  · subst hm
    have e : ∀ y', (J.push fun _ => m').p h m' y' = J.pHY h y' := fun y' => by
      simp [push, pHY]
    have eHM : (J.push fun _ => m').pHM h m' = J.pH h := by
      unfold pHM
      simp only [e, sum_pHY]
    rw [e, eHM, mul_comm]
  · have e : ∀ y', (J.push fun _ => c).p h m' y' = 0 := fun y' => by
      simp [push, Ne.symm hm]
    have eHM : (J.push fun _ => c).pHM h m' = 0 := by simp [pHM, e]
    rw [e, eHM, zero_mul, zero_mul]


/-- **broadcast_off_no_information.** Without ignition the recipient's delivered message is the
    constant `none`, so it carries no information about Y beyond the recipient's history. -/
theorem broadcast_off_no_information {n : ℕ} [DecidableEq M] (J : Joint H M Y)
    (designated : Fin n → Bool) (r : Fin n) :
    (J.push fun m => broadcast designated false m r).condMI = 0 := by
  have e : (fun m : M => broadcast designated false m r) = fun _ => none := by
    funext m
    exact broadcast_off designated m r
  rw [e]
  exact J.condMI_push_const none

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.sub_le_mul_log_div' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.sub_le_mul_log_div

/-- info: 'Apgi.gibbs_inequality' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.gibbs_inequality

/-- info: 'Apgi.entropy_le_log_card' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.entropy_le_log_card

/-- info: 'Apgi.Joint.pHM_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.pHM_nonneg

/-- info: 'Apgi.Joint.pHY_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.pHY_nonneg

/-- info: 'Apgi.Joint.pH_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.pH_nonneg

/-- info: 'Apgi.Joint.le_pHM' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.le_pHM

/-- info: 'Apgi.Joint.le_pHY' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.le_pHY

/-- info: 'Apgi.Joint.pHM_le_pH' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.pHM_le_pH

/-- info: 'Apgi.Joint.sum_pHM' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.sum_pHM

/-- info: 'Apgi.Joint.sum_pHY' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.sum_pHY

/-- info: 'Apgi.Joint.sum_pH' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.sum_pH

/-- info: 'Apgi.Joint.info_value_eq_condMI' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.info_value_eq_condMI

/-- info: 'Apgi.Joint.condMI_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.condMI_nonneg

/-- info: 'Apgi.Joint.posterior_optimal' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.posterior_optimal

/-- info: 'Apgi.Joint.benefit_le_condMI' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.benefit_le_condMI

/-- info: 'Apgi.Joint.condMI_zero_of_condIndep' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.condMI_zero_of_condIndep

/-- info: 'Apgi.Joint.condMI_le_log_card' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.condMI_le_log_card

/-- info: 'Apgi.Joint.le_push_p' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.le_push_p

/-- info: 'Apgi.Joint.push_pHY' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.push_pHY

/-- info: 'Apgi.Joint.push_pH' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.push_pH

/-- info: 'Apgi.Joint.sum_comp_push' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.sum_comp_push

/-- info: 'Apgi.Joint.condMI_push_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.condMI_push_le

/-- info: 'Apgi.Joint.condMI_push_const' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.Joint.condMI_push_const

/-- info: 'Apgi.broadcast_off_no_information' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.broadcast_off_no_information
