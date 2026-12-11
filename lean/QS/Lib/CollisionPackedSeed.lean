module

public import QS.Lib.CollisionBandSemantics
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Read a frozen seed directly into two sparse lists. A checked digit increment
represents one factor, and balanced integer sums collect the whole seed. -/

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open Cert Cert.Place RowProgram

def packFactors : List (Fin 24) → ℕ → Option ℕ
  | [],a => some a
  | i::is,a =>
    if i.val=10 then packFactors is a else
    if digit a (genericIndex i)<255 then packFactors is (a+256^(genericIndex i)) else none

private theorem packFactors_value {A : Type} [CommRing A] (x : Fin 24 → A) (z : A) (he : Admissible x)
    (w : List (Fin 24)) (a k : ℕ) (h : packFactors w a=some k) :
    mono (genericValues x z) k = mono (genericValues x z) a*(w.map x).prod := by
  induction w generalizing a with
  | nil =>
    obtain rfl := Option.some.inj h; simp
  | cons j l ih =>
    simp only [packFactors] at h
    by_cases hj : j.val=10
    · rw [if_pos hj] at h
      have e : j=10 := Fin.ext hj
      subst j; simpa [he.1] using ih a h
    · rw [if_neg hj] at h
      split at h
      next hd =>
        rw [ih _ h,mono_add_unit _ _ _ hd,List.map_cons,List.prod_cons,mul_assoc]
        have E : genericValues x z (genericIndex j) = x j := by fin_cases j <;> first | rfl | contradiction
        rw [E]
      next => contradiction

def bandTerm (V S : ℤ) (n : ℕ) (t : ℤ × ℕ) : Option CPoly := do
  let w := factors t.2
  if (V-(w.map (rowLetterWeight 0)).sum).toNat ≠ n then return []
  let dz := (S-(w.map (rowLetterWeight 1)).sum).toNat
  if 256 ≤ dz then none else
    let k ← packFactors w dz
    return [(t.1,k)]

def layerTerm {A : Type} [CommRing A] (x : Fin 24 → A) (z : A) (V S : ℤ) (n : ℕ) (t : ℤ × ℕ) : A :=
  let w := factors t.2
  if (V-(w.map (rowLetterWeight 0)).sum).toNat=n then
    z^(S-(w.map (rowLetterWeight 1)).sum).toNat*((t.1:A)*(w.map x).prod) else 0

private theorem bandTerm_value {A : Type} [CommRing A] (x : Fin 24 → A) (z : A) (he : Admissible x)
    (V S : ℤ) (n : ℕ) (t : ℤ × ℕ) {r : CPoly} (hr : bandTerm V S n t=some r) :
    eval (genericValues x z) r = layerTerm x z V S n t := by
  let w := factors t.2
  let dz := (S-(w.map (rowLetterWeight 1)).sum).toNat
  by_cases ht : (V-(w.map (rowLetterWeight 0)).sum).toNat=n
  · have H : (if 256 ≤ dz then none else do
        let k ← packFactors w dz; return [(t.1,k)])=some r := by
      simpa [bandTerm,w,dz,ht] using hr
    split at H
    next => contradiction
    next hb =>
      cases hp : packFactors w dz with
      | none => simp [hp] at H
      | some k =>
        simp [hp] at H
        subst r
        have hz : mono (genericValues x z) dz = z^dz := by
          rw [mono_fin _ (show dz<256^1 by simpa using Nat.lt_of_not_ge hb),Fin.prod_univ_one]
          simp [genericValues,digit,Nat.mod_eq_of_lt (Nat.lt_of_not_ge hb)]
        simp only [eval_cons,eval_nil,add_zero,layerTerm,show (V-((factors t.2).map (rowLetterWeight 0)).sum).toNat=n from ht,ite_true]
        rw [packFactors_value x z he w dz k hp,hz]
        change (t.1:A)*(z^dz*(w.map x).prod) = z^dz*((t.1:A)*(w.map x).prod)
        ring
  · have H : ([] : CPoly) = r := by simpa [bandTerm,w,ht] using hr
    subst r
    simp [layerTerm,w,ht]

noncomputable def collectSum {α : Type} (f : α → Option CPoly) (l : List α) : Option CPoly :=
  (Branch.collect f l).map sumAll

private theorem collectSum_value {A α : Type} [CommRing A] (x : ℕ → A) (f : α → Option CPoly) (F : α → A)
    (hf : ∀ t p,f t=some p → eval x p=F t) (l : List α) {s : CPoly} (h : collectSum f l=some s) :
    eval x s=(l.map F).sum := by
  have H (l : List α) (ps : List CPoly) (h : Branch.collect f l=some ps) : sumEval x ps=(l.map F).sum := by
    induction l generalizing ps with
    | nil => obtain rfl := Option.some.inj h; simp
    | cons a l ih =>
      cases h1 : f a with
      | none => simp [Branch.collect,h1] at h
      | some b =>
        cases h2 : Branch.collect f l with
        | none => simp [Branch.collect,h1,h2] at h
        | some bs =>
          simp [Branch.collect,h1,h2] at h
          subst ps
          simp [hf _ _ h1,ih bs h2]
  cases hp : Branch.collect f l with
  | none => simp [collectSum,hp] at h
  | some ps =>
    simp [collectSum,hp] at h
    subst s
    exact (eval_sumAll x ps).trans (H l ps hp)

noncomputable def packedTable (T : TermTable) (V S : ℤ) (n : ℕ) : Sym := do
  let b ← collectSum (collectSum (bandTerm V S n)) T.chunks
  quickOps.mul (quickOps.rat T.scale) (some (⟨reducePairs collisionPairs b,1⟩ : BoundaryPoly))

private theorem packedTable_value {A : Type} [CommRing A] [Algebra ℚ A]
    (x : Fin 24 → A) (z : A) (he : Admissible x) (T : TermTable) (V S : ℤ) (n : ℕ) :
    polyRep (genericValues x z) (packedTable T V S n)
      (algebraMap ℚ A T.scale*(T.chunks.flatten.map (layerTerm x z V S n)).sum) := by
  let y := genericValues x z
  let r := quickRep y (generic_units x z he)
  cases hp : collectSum (collectSum (bandTerm V S n)) T.chunks with
  | none =>
    intro s hs
    simp [packedTable,hp] at hs
  | some b =>
    have h := collectSum_value y _ (fun l : List (ℤ × ℕ) => (l.map (layerTerm x z V S n)).sum)
      (fun l _ hc => collectSum_value y _ _ (fun t _ ht => bandTerm_value x z he V S n t ht) l hc) T.chunks hp
    have hr : r.rel (some (⟨reducePairs collisionPairs b,1⟩ : BoundaryPoly))
        (T.chunks.flatten.map (layerTerm x z V S n)).sum := by
      intro s hs
      cases Option.some.inj hs
      refine ⟨Nat.zero_lt_one,?_⟩
      simp only [Cert.Place.Poly.qeval,Nat.cast_one,div_one,map_one,one_mul,
        eval_reducePairs y collisionPairs (by decide) (generic_units x z he),h,List.map_flatten,List.sum_flatten,
        List.map_map,Function.comp_def]
    unfold packedTable
    rw [hp]
    exact r.mul (r.rat _) hr

private theorem two_layers {A : Type} [CommRing A] (x : Fin 24 → A) (z h : A) (h0 : h^2=0)
    (V S : ℤ) (t : ℤ × ℕ) : layerTerm x z V S 0 t+h*layerTerm x z V S 1 t=termValue x z h V S t := by
  let n := (V-((factors t.2).map (rowLetterWeight 0)).sum).toNat
  change (if n=0 then _ else 0) + h*(if n=1 then _ else 0) = h^n*_
  by_cases hn : n=0
  · simp [hn]
  · by_cases h1 : n=1
    · simp [h1]
    · have hN : h^n=0 := pow_eq_zero_of_le (by omega) h0
      simp [hn,h1,hN]

noncomputable def lowerBandTest (b : Fin 4) (f : Form) : Bool :=
  let part := packedTable (rowTable b) (seedBound 0 b.castSucc.castSucc.castSucc.castSucc)
    (seedBound 1 b.castSucc.castSucc.castSucc.castSucc)
  pairTest (part 0,part 1) f.bands.coeffs

theorem models_lower (b : Fin 4) (f : Form) (hf : coverage f=true) (test : lowerBandTest b f=true) :
    Models (lower b) f := by
  intro A _ _ x z h he h0
  let V := seedBound 0 b.castSucc.castSucc.castSucc.castSucc
  let S := seedBound 1 b.castSucc.castSucc.castSucc.castSucc
  let T := rowTable b
  have hrep : (genericRep x z h he h0).rel (packedTable T V S 0,packedTable T V S 1) (ringTable x z h V S T) := by
    refine ⟨_,_,packedTable_value x z he T V S 0,packedTable_value x z he T V S 1,?_⟩
    unfold ringTable
    rw [← mul_assoc h, mul_comm h (algebraMap ℚ A T.scale),mul_assoc,← mul_add]
    congr 1
    induction T.chunks.flatten with
    | nil => simp
    | cons a l ih =>
      simp only [List.map_cons,List.sum_cons,mul_add,ih,← two_layers x z h h0 V S a]
      ring
  exact (coverage_value hf x z h he h0).trans ((pairTest_sound x z h he h0 hrep
    (f.bands.represented (Bool.and_eq_true_iff.mp hf).1 x z h he h0) test).symm)

end QS.TStar.Grading.CollisionHorner
