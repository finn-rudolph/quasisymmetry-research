module

public import QS.Lib.CollisionHornerChecks
public import QS.Lib.CertDeriv
import QS.Lib.CertPlaceArithmetic
import Mathlib.Tactic.Ring

/-! Differentiate the two stored bands before multiplying by the ten components
of the field. On dual numbers the projection onto the square-zero ideal is a derivation. -/

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open Cert Cert.Place

def partialBand (p : BoundaryPoly) (j : ℕ) : BoundaryPoly := ⟨derivP (256^j) 0 (256^j) p.num,p.den⟩

private theorem partial_cons {B : Type*} [CommRing B] (x : ℕ → B) (t : ℤ × ℕ) (ts : CPoly) (j : ℕ) :
    eval x (derivP (256^j) 0 (256^j) (t::ts)) =
      (t.1 : B) * digit t.2 j * mono x (dropVar t.2 j) + eval x (derivP (256^j) 0 (256^j) ts) := by
  simp only [eval_derivP,List.map_cons,List.sum_cons,Nat.cast_zero,sub_zero]
  change _ * (digit t.2 j : B) * _ + _ = _
  by_cases h : digit t.2 j=0 <;> simp [dropVar,h]

private theorem coeff_chain {B : Type*} [CommRing B] [Algebra ℚ B] (D : Derivation ℚ B B) (x : ℕ → B) (n : ℕ)
    (hx : ∀ j ≥ n,D (x j)=0) (p : CPoly) :
    D (eval x p) = ∑ j ∈ Finset.range n, eval x (derivP (256^j) 0 (256^j) p) * D (x j) := by
  induction p with
  | nil => simp [derivP]
  | cons t ts ih =>
    have hm := deriv_mono_of_le (D.restrictScalars ℤ) x (m := t.2)
      (Finset.range_subset_range.mpr (le_max_left t.2 n))
    have hsum : D (mono x t.2) = ∑ j ∈ Finset.range n,
        (digit t.2 j : B) * mono x (dropVar t.2 j) * D (x j) := by
      apply hm.trans
      symm
      apply Finset.sum_subset (Finset.range_subset_range.mpr (le_max_right t.2 n))
      intro j _ hj
      simp [hx j (by simpa using hj)]
    simp_rw [partial_cons,add_mul,Finset.sum_add_distrib]
    rw [eval_cons,map_add,D.leibniz,D.map_intCast,smul_zero,add_zero,smul_eq_mul,hsum,ih,Finset.mul_sum]
    congr 1
    apply Finset.sum_congr rfl
    intro j _; ring

private theorem rational_chain {B : Type*} [CommRing B] [Algebra ℚ B] (D : Derivation ℚ B B) (x : ℕ → B)
    (n : ℕ) (hx : ∀ j ≥ n,D (x j)=0) (p : BoundaryPoly) :
    D (p.qeval x) = ∑ j ∈ Finset.range n,(partialBand p j).qeval x * D (x j) := by
  simp only [Cert.Place.Poly.qeval,partialBand,D.leibniz,D.map_algebraMap,smul_eq_mul,
    coeff_chain D x n hx,Finset.mul_sum,mul_assoc,mul_zero,add_zero]

private noncomputable def dualEuler (A : Type*) [CommRing A] [Algebra ℚ A] :
    Derivation ℚ (DualNumber A) (DualNumber A) :=
  Derivation.mk' (((TrivSqZeroExt.inrHom A A).comp (TrivSqZeroExt.sndHom A A)).restrictScalars ℚ) (by
    intro a b
    apply TrivSqZeroExt.ext
    · change 0 = a.fst*0 + b.fst*0
      ring
    · change a.fst*b.snd + a.snd*b.fst = (a.fst*b.snd+a.snd*0)+(b.fst*a.snd+b.snd*0)
      ring)

theorem qeval_map {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (x : ℕ → A) (p : BoundaryPoly) : f (p.qeval x) = p.qeval (f ∘ x) := by
  have hh : f.comp (algebraMap ℚ A) = algebraMap ℚ B := Subsingleton.elim _ _
  simp only [Cert.Place.Poly.qeval,map_mul,← RingHom.comp_apply,hh]
  unfold Cert.eval
  simp [map_list_sum,Function.comp_def,List.map_map,mono,map_prod]

theorem qeval_tangent {A : Type*} [CommRing A] [Algebra ℚ A] (x d : ℕ → A) (n : ℕ)
    (hd : ∀ j ≥ n,d j=0) (p : BoundaryPoly) :
    let y j := tangentPair (x j) (d j)
    (p.qeval y).snd = ∑ j ∈ Finset.range n,(partialBand p j).qeval x*d j := by
  let y j := tangentPair (x j) (d j)
  have hD (j : ℕ) : dualEuler A (y j) = tangentPair 0 (d j) := rfl
  have H := rational_chain (dualEuler A) y n (fun j hj => by rw [hD,hd j hj]; rfl) p
  let snd := TrivSqZeroExt.sndHom A A
  have HH := congrArg snd H
  change (p.qeval y).snd = snd _ at HH
  rw [map_sum] at HH
  apply HH.trans
  apply Finset.sum_congr rfl
  intro j _
  have hf := qeval_map (TrivSqZeroExt.fstHom A A A).toRingHom y (partialBand p j)
  change ((partialBand p j).qeval y).fst = (partialBand p j).qeval x at hf
  change ((partialBand p j).qeval y).fst*d j + ((partialBand p j).qeval y).snd*0 = _
  rw [hf,mul_zero,add_zero]

end QS.TStar.Grading.CollisionHorner
