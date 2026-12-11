module

public import QS.Proofs.NineRowsGenericFibreC4
public import QS.Lib.NineRowsGenericFibreJetMeaning
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place Cert.BranchRank
noncomputable section

@[expose] def chartSlots {A : Type*} (b : Centre) (one pivot a s h zero : A) (i : ℕ) : A :=
  if hi : i < 5 then Centre.lift b one pivot a s h ⟨i,hi⟩ else zero

private theorem chartSlots_rel {A B : Type*} (r : A → B → Prop) (b : Centre)
    {one e a s h z : A} {one' e' a' s' h' z' : B}
    (hc : r one one') (he : r e e') (ha : r a a') (hs : r s s') (hh : r h h') (hz : r z z') (j : ℕ) :
    r (chartSlots b one e a s h z j) (chartSlots b one' e' a' s' h' z' j) := by
  unfold chartSlots
  split
  next hj =>
    generalize (⟨j,hj⟩ : Fin 5) = i
    cases b <;> fin_cases i <;> assumption
  next => exact hz

@[expose] def closedSource (d : Direction) (b : Centre) (i : Fin 14) : Option Place.Poly :=
  let o := jetOps b.order
  let img := chartSlots b (o.rat 1) (some (closedPivot d b)) (cpVar 0) (cpVar 1) (cpVar 2) (o.rat 0)
  packedValue o img 5 (d.fullAt i)

@[expose] def closedJet (d : Direction) (b : Centre) (i : Fin 14) : Jet :=
  (closedCertificate d b).generators.getD i ⟨[],1⟩

@[expose] def closedTie (d : Direction) (b : Centre) (i : Fin 14) : Bool :=
  ((d.fullAt i).all fun t => t.2 < 256^5) && constantJet (closedJet d b i) &&
    matchesPoly (closedSource d b i) (jetAsPoly (closedJet d b i))

@[expose] def closedPoint (d : Direction) (b : Centre) (K : Type) [Field K] [CharZero K] : ℕ → JetRing K b.order :=
  let x := jetX K b.order
  chartSlots b 1 ((closedPivot d b).qeval x) (x 0) (x 1) (x 2) 0

noncomputable abbrev ClosedAlgebra (d : Direction) (b : Centre) (K : Type) [Field K] :=
  JetRing K b.order ⧸ jetIdeal (fun _ => (0 : K)) b.order (closedCertificate d b).generators

@[expose] noncomputable def closedImage (d : Direction) (b : Centre) (K : Type) [Field K] [CharZero K]
    (j : ℕ) : ClosedAlgebra d b K := Ideal.Quotient.mk _ (closedPoint d b K j)

theorem closedSource_rep (d : Direction) (b : Centre) (i : Fin 14)
    (K : Type) [Field K] [CharZero K] (hm : ∀ t ∈ d.fullAt i, t.2 < 256^5) :
    polyRep (jetX K b.order) (closedSource d b i) (Cert.eval (closedPoint d b K) (d.fullAt i)) := by
  let x := jetX K b.order
  let r := jetRep x b.order (jetX_vanish K b.order)
  have h1 : r.rel ((jetOps b.order).rat 1) 1 := by simpa only [map_one] using r.rat 1
  have h0 : r.rel ((jetOps b.order).rat 0) 0 := by simpa only [map_zero] using r.rat 0
  have hp : r.rel (some (closedPivot d b)) ((closedPivot d b).qeval x) := by
    intro p h
    cases Option.some.inj h
    refine ⟨?_,rfl⟩
    cases d <;> cases b <;> decide
  let v := chartSlots b ((jetOps b.order).rat 1) (some (closedPivot d b)) (cpVar 0) (cpVar 1) (cpVar 2)
    ((jetOps b.order).rat 0)
  apply packedValue_rep r (v := v) (x := closedPoint d b K) _ 5 _ hm
  exact chartSlots_rel r.rel b h1 hp (ordinaryRep_var x 0) (ordinaryRep_var x 1) (ordinaryRep_var x 2) h0

theorem closedTie_value (d : Direction) (b : Centre) (i : Fin 14) (K : Type) [Field K] [CharZero K]
    (t : closedTie d b i = true) :
    Cert.eval (closedPoint d b K) (d.fullAt i) = jetElement (fun _ => (0 : K)) b.order (closedJet d b i) := by
  obtain ⟨⟨hb,hc⟩,hm⟩ := (show (_ ∧ _) ∧ _ from by simpa only [closedTie,Bool.and_eq_true] using t)
  have hp := closedSource_rep d b i K (fun s hs => of_decide_eq_true (List.all_eq_true.mp hb s hs))
  exact (matchesPoly_sound _ hp hm).trans (jetAsPoly_value _ _ _ _ hc)

end
end QS.NineRowsGenericFibreProof
