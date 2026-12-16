module

public import Apgi.Pipeline

/-!
# A minimal architectural broadcast interface (proposed extension, EQ-BCAST-1)

SSOT §10 step 12 reads "If B(t) = 1: broadcast". The SSOT does not define what broadcast
delivers or to whom. This module separates three properties and formalizes only the second:

1. **Ignition**: an access event occurs (B(t) = 1; `pipeLog_B_eq_one_iff`).
2. **Architectural broadcast**: the event makes its content available to designated
   recipients. Formalized here as an abstract access interface, `broadcast`.
3. **Functional broadcast**: recipients use the content to improve their computations.
   Not formalized. It needs a communication model and an empirical test, e.g. the held-out
   prediction-loss difference ΔL_broadcast = L_without context − L_with context, which is a
   separate quantity from the thermodynamic parameter κ.

Every theorem below follows from the definition of `broadcast`. They are interface
properties, not findings about neural communication, and the interface stays a proposed
architectural extension until it enters the canonical specification.
-/

@[expose] public section

namespace Apgi

/-- The access interface: recipient r receives the content exactly when ignition occurred and
    r is designated. A routing-free definition, not a neural mechanism. -/
def broadcast {n : ℕ} {Content : Type*} (designated : Fin n → Bool) (ignition : Bool)
    (content : Content) (recipient : Fin n) : Option Content :=
  if ignition && designated recipient then some content else none

/-- No content is delivered through this interface without ignition. -/
theorem broadcast_off {n : ℕ} {Content : Type*} (designated : Fin n → Bool) (content : Content)
    (r : Fin n) : broadcast designated false content r = none := by
  simp [broadcast]

/-- Ignition makes the content available to every designated recipient. -/
theorem broadcast_on {n : ℕ} {Content : Type*} {designated : Fin n → Bool} (content : Content)
    {r : Fin n} (hr : designated r = true) :
    broadcast designated true content r = some content := by
  simp [broadcast, hr]

/-- All designated recipients of one event obtain the same content. -/
theorem broadcast_content_consistency {n : ℕ} {Content : Type*} (designated : Fin n → Bool)
    (ignition : Bool) (content : Content) {r₁ r₂ : Fin n} (h₁ : designated r₁ = true)
    (h₂ : designated r₂ = true) :
    broadcast designated ignition content r₁ = broadcast designated ignition content r₂ := by
  simp [broadcast, h₁, h₂]

/-- Delivery depends on ignition: a recipient receives some content iff ignition occurred and
    it is designated; in particular, for a designated recipient, delivery ↔ ignition. -/
theorem broadcast_ignition_dependency {n : ℕ} {Content : Type*} (designated : Fin n → Bool)
    (ignition : Bool) (content : Content) (r : Fin n) :
    (broadcast designated ignition content r).isSome = true ↔
      ignition = true ∧ designated r = true := by
  unfold broadcast
  cases ignition <;> cases designated r <;> simp

/-- The interface wired to the canonical pipeline: at step t the event is B(t) = 1 from the
    hazard sampler of SSOT step 9. -/
noncomputable def pipeBroadcast {W : Type*} {n : ℕ} {Content : Type*} (R : RefEstimator W)
    (p : PipeParams) (s : PipeState W) (xe xi u : ℝ) (designated : Fin n → Bool)
    (content : Content) (r : Fin n) : Option Content :=
  broadcast designated (decide ((pipeLog R p s xe xi u).B = 1)) content r

/-- In the pipeline a designated recipient receives content exactly when the uniform draw
    falls below the hazard, i.e. exactly on an ignition event. -/
theorem pipeBroadcast_isSome_iff {W : Type*} {n : ℕ} {Content : Type*} (R : RefEstimator W)
    (p : PipeParams) (s : PipeState W) (xe xi u : ℝ) {designated : Fin n → Bool}
    (content : Content) {r : Fin n} (hr : designated r = true) :
    (pipeBroadcast R p s xe xi u designated content r).isSome = true ↔
      u < hazardProb p.rmax
        (ignitionProb p.γsig s.core.S (thetaEff p.readout s.core.θ s.core.r)) p.core.dt := by
  unfold pipeBroadcast
  rw [broadcast_ignition_dependency, ← pipeLog_B_eq_one_iff R p s xe xi u]
  simp [hr]

end Apgi

end

/-! ## Axiom audit (self-enforcing). -/

/-- info: 'Apgi.broadcast_off' depends on axioms: [propext] -/
#guard_msgs in
#print axioms Apgi.broadcast_off

/-- info: 'Apgi.broadcast_on' depends on axioms: [propext] -/
#guard_msgs in
#print axioms Apgi.broadcast_on

/-- info: 'Apgi.broadcast_content_consistency' depends on axioms: [propext] -/
#guard_msgs in
#print axioms Apgi.broadcast_content_consistency

/-- info: 'Apgi.broadcast_ignition_dependency' depends on axioms: [propext] -/
#guard_msgs in
#print axioms Apgi.broadcast_ignition_dependency

/-- info: 'Apgi.pipeBroadcast_isSome_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Apgi.pipeBroadcast_isSome_iff
