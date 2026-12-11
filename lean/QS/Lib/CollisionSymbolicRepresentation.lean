module

public import QS.Lib.CollisionSymbolicRows
public import QS.Lib.BigradedProgramSemantics
public import QS.Lib.CollisionJetEvaluation
import QS.Lib.CertElimUniversal
import Mathlib.Data.List.FinRange
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

@[expose] public section
namespace QS.TStar.Grading
open Cert Cert.Place

def TableOps.Represents.quadRep {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E}
    (r : o.Represents A) (a b : A) {s₀ s₁ : E} (h₀ : r.rel s₀ a) (h₁ : r.rel s₁ b) :
    (o.quadratic s₀ s₁).Represents (QuadraticAlgebra A a b) where
  rel e x := r.rel e.1 x.re ∧ r.rel e.2 x.im
  rat q := ⟨r.rat q,by change r.rel (o.rat 0) 0; simpa only [map_zero] using r.rat 0⟩
  add hx hy := ⟨r.add hx.1 hy.1,r.add hx.2 hy.2⟩
  mul {p q x y} hx hy := by
    constructor
    · change r.rel _ (x.re*y.re + a*x.im*y.im)
      rw [mul_assoc a]
      exact r.add (r.mul hx.1 hy.1) (r.mul h₀ (r.mul hx.2 hy.2))
    · change r.rel _ (x.re*y.im+x.im*y.re+b*x.im*y.im)
      rw [mul_assoc b]
      exact r.add (r.add (r.mul hx.1 hy.2) (r.mul hx.2 hy.1)) (r.mul h₁ (r.mul hx.2 hy.2))

noncomputable def quickRep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
    (hx : ∀ ij ∈ collisionPairs, x ij.1*x ij.2=1) : quickOps.Represents A where
  rel := polyRep x
  rat q := (laurentRep x collisionPairs (by decide) hx).rat q
  add h₁ h₂ := (laurentRep x collisionPairs (by decide) hx).add h₁ h₂
  mul {p q a b} hp hq := by
    intro s hs
    cases p with
    | none => contradiction
    | some p =>
      obtain ⟨hd,ha⟩ := hp p rfl
      dsimp [quickOps] at hs
      split at hs
      next he =>
        cases Option.some.inj hs
        rw [qeval_empty x (List.isEmpty_iff.mp he)] at ha
        exact ⟨Nat.zero_lt_one,by rw [qeval_zero,← ha,zero_mul]⟩
      next =>
        cases q with
        | none => contradiction
        | some q =>
          obtain ⟨he,hb⟩ := hq q rfl
          dsimp at hs
          split at hs
          next hz =>
            cases Option.some.inj hs
            rw [qeval_empty x (List.isEmpty_iff.mp hz)] at hb
            exact ⟨Nat.zero_lt_one,by rw [qeval_zero,← hb,mul_zero]⟩
          next =>
            rw [← ha,← hb]
            exact mul_spec x (by decide) hx hd he hs

@[expose] noncomputable def symbolValues {R : Type} [CommRing R] (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) (n : ℕ) : R :=
  if n < 12 then jetLetters c k q z n else
    match n with
    | 12 => c k.hFF | 13 => c k.hFFF | 14 => c k.hFFFF | 15 => c k.lFF
    | 16 => c k.mFFF | 17 => c k.mFFG | 18 => c k.mFGG | 19 => c k.mGGG
    | 20 => p.v0 | 21 => p.v1 | 22 => p.e0 | 23 => p.e1 | 24 => p.s0 | 25 => p.s1
    | _ => 0

theorem symbolValues_units {R : Type} [CommRing R] (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ)
    (hq : ∀ j, q j ≠ 0) (z : R) (p : FirstCorrection R) :
    ∀ ij ∈ collisionPairs, symbolValues c k q z p ij.1*symbolValues c k q z p ij.2=1 := by
  intro ij hij
  have H := jetLetters_units c k q hq z ij hij
  simp only [collisionPairs,List.mem_cons,List.not_mem_nil,or_false] at hij
  rcases hij with rfl|rfl|rfl <;> exact H

theorem quickRep_var {R : Type} [CommRing R] [Algebra ℚ R] (x : ℕ → R) (j : ℕ) :
    polyRep x (some (varPoly j)) (x j) := by
  intro p h; cases Option.some.inj h
  exact ⟨Nat.zero_lt_one,qeval_varPoly x j⟩

theorem symbolicRoot_rep {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (z : R) (p : FirstCorrection R) :
    polyRep (symbolValues c k q z p) symbolicRoot (splitRoot c k q z) := by
  let x := symbolValues c k q z p
  let r := quickRep x (symbolValues_units c k q hq z p)
  let V (n : ℕ) : Sym := some (varPoly n)
  have X (n : ℕ) : r.rel (V n) (x n) := quickRep_var x n
  have h1 : r.rel (quickOps.rat 1) 1 := by simpa only [map_one] using r.rat 1
  have hs := r.mul (r.rat (1/12)) (r.mul (X 4) (r.mul (X 5) (r.mul (X 6) (r.mul (X 7)
    (r.mul (X 0) (r.mul (X 0) (r.mul (X 0) h1)))))))
  change r.rel symbolicRoot _ at hs
  change r.rel symbolicRoot _
  convert hs using 1
  have hrat : algebraMap ℚ R = c.comp (algebraMap ℚ ℂ) := Subsingleton.elim _ _
  simp [x,symbolValues,jetLetters,splitRoot,hrat,RingHom.comp_apply]
  have hd : profileG k/(12*q 0*q 1*q 2) = (1/12)*((q 0)⁻¹*((q 1)⁻¹*((q 2)⁻¹*profileG k))) := by
    field_simp [hq 0,hq 1,hq 2] <;> ring
  rw [hd]; simp only [map_mul]; ring

theorem affine_num_bounds (i : Fin 24) (im : Bool) (j : Fin 7) :
    let P := if im then affineRowsIm i j else affineRowsRe i j
    0 < P.den ∧ ∀ t ∈ P.num, t.2 < 256^12 := by
  revert i im j; decide +kernel

theorem affineEntry_rep {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) (i : Fin 24) (im : Bool) (j : Fin 7) :
    polyRep (symbolValues c k q z p) (some (if im then affineRowsIm i j else affineRowsRe i j))
      ((JetExpr.affineEntry i im j).value (jetLetters c k q z)) := by
  let P := if im then affineRowsIm i j else affineRowsRe i j
  obtain ⟨hd,hb⟩ := affine_num_bounds i im j
  intro s hs
  cases Option.some.inj hs
  refine ⟨hd,?_⟩
  change P.qeval _ = P.qeval _
  unfold Cert.Place.Poly.qeval Cert.eval
  congr 2
  apply List.map_congr_left
  intro t ht
  rw [mono_fin _ (hb t ht),mono_fin _ (hb t ht)]
  congr 1

theorem symbolicExpectation_rep {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (z : R) (p : FirstCorrection R) (i : Fin 24) (im : Bool) :
    let x := jetLetters c k q z
    polyRep (symbolValues c k q z p) (symbolExpectation i im)
      ((JetExpr.affineEntry i im 6).value x + ∑ j : Fin 6, (JetExpr.affineEntry i im j.castSucc).value x * correctionVector p j) := by
  let x := symbolValues c k q z p
  let r := quickRep x (symbolValues_units c k q hq z p)
  let d := if im then affineRowsIm i else affineRowsRe i
  have he (j : Fin 7) : r.rel (some (d j)) ((JetExpr.affineEntry i im j).value (jetLetters c k q z)) := by
    dsimp [d]; split <;> rename_i h
    · have h' : im = true := h
      subst im; exact affineEntry_rep c k q z p i true j
    · have h' : im = false := Bool.eq_false_iff.mpr h
      subst im; exact affineEntry_rep c k q z p i false j
  have hvar (j : Fin 6) : r.rel (some (varPoly (20+j.val))) (correctionVector p j) := by
    have hv := quickRep_var x (20+j.val)
    fin_cases j <;> exact hv
  let v (j : Fin 6) := (JetExpr.affineEntry i im j.castSucc).value (jetLetters c k q z) * correctionVector p j
  let f (j : Fin 6) := quickOps.mul (some (d j.castSucc)) (some (varPoly (20+j.val)))
  have hs := r.sum (List.finRange 6) f v (fun j _ => r.mul (he j.castSucc) (hvar j))
  simp only [← List.ofFn_eq_map,Fin.sum_ofFn] at hs
  exact r.add (he 6) hs

end QS.TStar.Grading
