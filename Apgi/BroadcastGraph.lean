module

public import Apgi.Broadcast

/-!
# A finite communication graph for the broadcast interface (proposed extension, EQ-BCAST-2)

`Broadcast` defines delivery to designated recipients with no routing. This module adds the
smallest routing model: a finite directed graph on `Fin n` (an abstract architecture, not a
claim about anatomical pathways), a source node where the ignition event originates, and
flooding with one hop per step. The reached set after t hops is `reachSet adj src t`.

Properties proved, all from the definitions:
* without ignition nothing is delivered at any time (`graph_no_ignition_no_delivery`);
* a recipient is reached within t hops iff a walk of length ≤ t leads to it
  (`mem_reachSet_iff_walk`); an unreachable recipient never receives anything
  (`unreachable_recipient`);
* the reached set saturates by n − 1 hops (`reachSet_saturates`), so every reachable designated
  recipient receives the content from step n − 1 on (`delivery_time_bound`, `reachable_recipient`)
  and a graph in which every node is reachable delivers globally (`global_reachability`);
* relays are faithful: every delivered copy is the source content (`content_integrity`);
* with a direct edge from the source to every node the graph model agrees with `broadcast`
  from the first hop on (`graphBroadcast_star`).

Four quantities stay distinct: the event B(t) (ignition), the content, the information the
content carries about a target (`InformationValue`, in nats), and the thermodynamic κ. None
of the results here converts one into another.
-/

@[expose] public section

namespace Apgi

open Finset

variable {n : ℕ}

/-- Flooding: the nodes reached within t hops of `src` along edges `adj i j` (i → j). -/
def reachSet (adj : Fin n → Fin n → Prop) [DecidableRel adj] (src : Fin n) : ℕ → Finset (Fin n)
  | 0 => {src}
  | t + 1 => reachSet adj src t ∪ univ.filter (fun j => ∃ i ∈ reachSet adj src t, adj i j)

/-- Walks of exactly k hops from i to j. -/
def Walk (adj : Fin n → Fin n → Prop) : ℕ → Fin n → Fin n → Prop
  | 0, i, j => i = j
  | k + 1, i, j => ∃ m, Walk adj k i m ∧ adj m j

variable (adj : Fin n → Fin n → Prop) [DecidableRel adj] (src : Fin n)

theorem reachSet_succ_subset (t : ℕ) : reachSet adj src t ⊆ reachSet adj src (t + 1) :=
  subset_union_left

theorem reachSet_mono {t t' : ℕ} (h : t ≤ t') : reachSet adj src t ⊆ reachSet adj src t' := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => exact ih.trans (reachSet_succ_subset adj src _)

theorem src_mem_reachSet (t : ℕ) : src ∈ reachSet adj src t :=
  reachSet_mono adj src (Nat.zero_le t) (by simp [reachSet])

/-- **mem_reachSet_iff_walk.** j is reached within t hops iff some walk of length k ≤ t leads
    from src to j. -/
theorem mem_reachSet_iff_walk (t : ℕ) (j : Fin n) :
    j ∈ reachSet adj src t ↔ ∃ k ≤ t, Walk adj k src j := by
  induction t generalizing j with
  | zero =>
      simp only [reachSet, mem_singleton, Nat.le_zero, exists_eq_left, Walk]
      exact eq_comm
  | succ t ih =>
      simp only [reachSet, mem_union, mem_filter, mem_univ, true_and]
      constructor
      · rintro (h | ⟨i, hi, hij⟩)
        · obtain ⟨k, hk, hw⟩ := (ih j).1 h
          exact ⟨k, by omega, hw⟩
        · obtain ⟨k, hk, hw⟩ := (ih i).1 hi
          exact ⟨k + 1, by omega, i, hw, hij⟩
      · rintro ⟨k, hk, hw⟩
        rcases Nat.lt_or_ge k (t + 1) with hlt | hge
        · exact Or.inl ((ih j).2 ⟨k, by omega, hw⟩)
        · obtain rfl : k = t + 1 := by omega
          obtain ⟨i, hw', hij⟩ := hw
          exact Or.inr ⟨i, (ih i).2 ⟨t, le_rfl, hw'⟩, hij⟩

omit [DecidableRel adj] in
/-- Reachability (reflexive–transitive closure of the edge relation) gives a walk. -/
theorem walk_of_reachable {j : Fin n} (h : Relation.ReflTransGen adj src j) :
    ∃ k, Walk adj k src j := by
  induction h with
  | refl => exact ⟨0, rfl⟩
  | tail _ hbc ih =>
      obtain ⟨k, hk⟩ := ih
      exact ⟨k + 1, _, hk, hbc⟩

omit [DecidableRel adj] in
theorem reachable_of_walk {k : ℕ} {j : Fin n} (h : Walk adj k src j) :
    Relation.ReflTransGen adj src j := by
  induction k generalizing j with
  | zero => cases h; exact Relation.ReflTransGen.refl
  | succ k ih =>
      obtain ⟨m, hm, hmj⟩ := h
      exact (ih hm).tail hmj

/-- Once the reached set stops growing it never grows again. -/
theorem reachSet_stable {t : ℕ} (h : reachSet adj src (t + 1) = reachSet adj src t) (k : ℕ) :
    reachSet adj src (t + k) = reachSet adj src t := by
  induction k with
  | zero => rfl
  | succ k ih =>
      rw [← add_assoc]
      change reachSet adj src (t + k) ∪ _ = _
      rw [ih]
      exact h

/-- While the reached set keeps growing, it gains a node per hop. -/
theorem card_reachSet_of_growing (t : ℕ)
    (h : ∀ s < t, reachSet adj src (s + 1) ≠ reachSet adj src s) :
    t + 1 ≤ (reachSet adj src t).card := by
  induction t with
  | zero => simp [reachSet]
  | succ t ih =>
      have h1 := ih fun s hs => h s (by omega)
      have h2 : reachSet adj src t ⊂ reachSet adj src (t + 1) :=
        (reachSet_succ_subset adj src t).ssubset_of_ne (Ne.symm (h t (by omega)))
      have := card_lt_card h2
      omega

/-- **reachSet_saturates.** By n − 1 hops flooding has reached everything it ever will. -/
theorem reachSet_saturates {t : ℕ} (ht : n - 1 ≤ t) :
    reachSet adj src t = reachSet adj src (n - 1) := by
  have hn : 0 < n := Fin.pos src
  obtain ⟨s, hs, hst⟩ : ∃ s < n, reachSet adj src (s + 1) = reachSet adj src s := by
    by_contra hcon
    push Not at hcon
    have := card_reachSet_of_growing adj src n fun s hs => hcon s hs
    have := card_le_univ (reachSet adj src n)
    simp only [Fintype.card_fin] at this
    omega
  have e1 := reachSet_stable adj src hst (t - s)
  have e2 := reachSet_stable adj src hst (n - 1 - s)
  rw [show s + (t - s) = t by omega] at e1
  rw [show s + (n - 1 - s) = n - 1 by omega] at e2
  rw [e1, e2]

/-- Graph delivery: recipient r holds the content at step t iff ignition occurred, r is
    designated, and r is within t hops of the source. -/
def graphBroadcast {Content : Type*} (designated : Fin n → Bool) (ignition : Bool)
    (content : Content) (t : ℕ) (r : Fin n) : Option Content :=
  if ignition = true ∧ designated r = true ∧ r ∈ reachSet adj src t then some content else none

/-- **graph_no_ignition_no_delivery.** Without ignition no recipient receives anything at any
    time, whatever the graph. -/
theorem graph_no_ignition_no_delivery {Content : Type*} (designated : Fin n → Bool)
    (content : Content) (t : ℕ) (r : Fin n) :
    graphBroadcast adj src designated false content t r = none := by
  simp [graphBroadcast]

/-- **content_integrity.** Relays are faithful: every delivered copy is the source content. -/
theorem content_integrity {Content : Type*} {designated : Fin n → Bool} {ignition : Bool}
    {content c : Content} {t : ℕ} {r : Fin n}
    (h : graphBroadcast adj src designated ignition content t r = some c) : c = content := by
  unfold graphBroadcast at h
  split_ifs at h
  exact (Option.some_inj.1 h).symm

/-- **unreachable_recipient.** A recipient with no path from the source never receives the
    content. -/
theorem unreachable_recipient {Content : Type*} (designated : Fin n → Bool) (ignition : Bool)
    (content : Content) {r : Fin n} (hr : ¬ Relation.ReflTransGen adj src r) (t : ℕ) :
    graphBroadcast adj src designated ignition content t r = none := by
  have : r ∉ reachSet adj src t := fun h => by
    obtain ⟨k, -, hw⟩ := (mem_reachSet_iff_walk adj src t r).1 h
    exact hr (reachable_of_walk adj src hw)
  simp [graphBroadcast, this]

/-- **delivery_time_bound.** A reachable designated recipient holds the content at every step
    t ≥ n − 1 after an ignition. -/
theorem delivery_time_bound {Content : Type*} {designated : Fin n → Bool} (content : Content)
    {r : Fin n} (hd : designated r = true) (hr : Relation.ReflTransGen adj src r) {t : ℕ}
    (ht : n - 1 ≤ t) : graphBroadcast adj src designated true content t r = some content := by
  obtain ⟨k, hk⟩ := walk_of_reachable adj src hr
  have hmem : r ∈ reachSet adj src (max k t) :=
    (mem_reachSet_iff_walk adj src _ r).2 ⟨k, le_max_left _ _, hk⟩
  rw [reachSet_saturates adj src (le_trans ht (le_max_right _ _)),
    ← reachSet_saturates adj src ht] at hmem
  simp [graphBroadcast, hd, hmem]

/-- **reachable_recipient.** Delivery to a designated recipient happens at some step iff the
    recipient is reachable from the source (given ignition). -/
theorem reachable_recipient {Content : Type*} {designated : Fin n → Bool} (content : Content)
    {r : Fin n} (hd : designated r = true) :
    (∃ t, graphBroadcast adj src designated true content t r = some content) ↔
      Relation.ReflTransGen adj src r := by
  constructor
  · rintro ⟨t, ht⟩
    by_contra hr
    rw [unreachable_recipient adj src designated true content hr t] at ht
    simp at ht
  · intro hr
    exact ⟨n - 1, delivery_time_bound adj src content hd hr le_rfl⟩

/-- **global_reachability.** If every node is reachable from the source, every designated
    recipient holds the content from step n − 1 on. -/
theorem global_reachability {Content : Type*} {designated : Fin n → Bool} (content : Content)
    (hall : ∀ r, Relation.ReflTransGen adj src r) {t : ℕ} (ht : n - 1 ≤ t) (r : Fin n)
    (hd : designated r = true) :
    graphBroadcast adj src designated true content t r = some content :=
  delivery_time_bound adj src content hd (hall r) ht

/-- **graphBroadcast_star.** With an edge from the source to every node, the graph model is the
    routing-free interface `broadcast` from the first hop on. -/
theorem graphBroadcast_star {Content : Type*} (hstar : ∀ j, adj src j)
    (designated : Fin n → Bool) (ignition : Bool) (content : Content) {t : ℕ} (ht : 1 ≤ t)
    (r : Fin n) :
    graphBroadcast adj src designated ignition content t r =
      broadcast designated ignition content r := by
  have hmem : r ∈ reachSet adj src t := by
    refine (mem_reachSet_iff_walk adj src t r).2 ⟨1, ht, src, rfl, hstar r⟩
  unfold graphBroadcast broadcast
  cases ignition <;> cases designated r <;> simp [hmem]

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.reachSet_succ_subset' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reachSet_succ_subset

/-- info: 'Apgi.reachSet_mono' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reachSet_mono

/-- info: 'Apgi.src_mem_reachSet' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.src_mem_reachSet

/-- info: 'Apgi.mem_reachSet_iff_walk' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.mem_reachSet_iff_walk

/-- info: 'Apgi.walk_of_reachable' does not depend on any axioms -/
#guard_msgs in
#print axioms Apgi.walk_of_reachable

/-- info: 'Apgi.reachable_of_walk' does not depend on any axioms -/
#guard_msgs in
#print axioms Apgi.reachable_of_walk

/-- info: 'Apgi.reachSet_stable' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reachSet_stable

/-- info: 'Apgi.card_reachSet_of_growing' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.card_reachSet_of_growing

/-- info: 'Apgi.reachSet_saturates' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reachSet_saturates

/-- info: 'Apgi.graph_no_ignition_no_delivery' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.graph_no_ignition_no_delivery

/-- info: 'Apgi.content_integrity' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.content_integrity

/-- info: 'Apgi.unreachable_recipient' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.unreachable_recipient

/-- info: 'Apgi.delivery_time_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.delivery_time_bound

/-- info: 'Apgi.reachable_recipient' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.reachable_recipient

/-- info: 'Apgi.global_reachability' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.global_reachability

/-- info: 'Apgi.graphBroadcast_star' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.graphBroadcast_star
