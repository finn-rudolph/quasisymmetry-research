module

public import QS.Defs.TStarGradings
public import QS.Lib.FirstOrderPolynomial
import QS.Lib.BoundaryChartPoints
import Mathlib.Tactic.FinCases

/-! A polynomial presentation of the two components of a lifted row.
The seven coordinates are v₀,v₁,e₀,e₁,s₀,s₁ and the homogenizing variable h. -/

public section
namespace QS.TStar.Grading

open MvPolynomial

@[expose] def correctionVector {R : Type*} (p : FirstCorrection R) : Fin 6 → R :=
  ![p.v0,p.v1,p.e0,p.e1,p.s0,p.s1]

@[expose] def vectorCorrection {R : Type*} (v : Fin 6 → R) : FirstCorrection R :=
  ⟨v 0,v 1,v 2,v 3,v 4,v 5⟩

theorem correctionVector_vectorCorrection {R : Type*} (v : Fin 6 → R) :
    correctionVector (vectorCorrection v) = v := by funext i; fin_cases i <;> rfl

@[expose] noncomputable def rowFamily {R : Type*} [CommRing R] (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (t : Fin 7 → R) (i : Fin 24) :
    QuadraticAlgebra R (t 4) (t 5) :=
  let A := QuadraticAlgebra R (t 4) (t 5)
  let inc := algebraMap R A
  let scalar := inc.comp c
  let vals := chartLetters scalar k (scalar ∘ q) (fun j => scalar (q j)⁻¹) 1
    ⟨0,1⟩ ⟨t 0,t 1⟩ ⟨t 2,t 3⟩
  scalar ((q 0 ^ unitExponent i * q 1 * q 2)⁻¹) *
    homogenizedAt (scalar.comp (algebraMap ℚ ℂ)) i vals (inc z) (inc (t 6))

private theorem rowFamily_map {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S)
    (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (t : Fin 7 → R) (i : Fin 24) :
    mapQuadratic f rfl rfl (rowFamily c k q z t i) = rowFamily (f.comp c) k q (f z) (f ∘ t) i := by
  let A := QuadraticAlgebra R (t 4) (t 5)
  let B := QuadraticAlgebra S (f (t 4)) (f (t 5))
  let M : A →+* B := mapQuadratic f rfl rfl
  let scalar := (algebraMap R A).comp c
  let scalar' := (algebraMap S B).comp (f.comp c)
  have hi (r : R) : M (algebraMap R A r) = algebraMap S B (f r) :=
    QuadraticAlgebra.ext rfl (map_zero f)
  have hc (x : ℂ) : M (scalar x) = scalar' x := hi (c x)
  have hcomp : M.comp (scalar.comp (algebraMap ℚ ℂ)) = scalar'.comp (algebraMap ℚ ℂ) :=
    RingHom.ext fun x => hc _
  let l := chartLetters scalar k (scalar ∘ q) (fun j => scalar (q j)⁻¹) (1 : A)
    ⟨0,1⟩ ⟨t 0,t 1⟩ ⟨t 2,t 3⟩
  let l' := chartLetters scalar' k (scalar' ∘ q) (fun j => scalar' (q j)⁻¹) (1 : B)
    ⟨0,1⟩ ⟨f (t 0),f (t 1)⟩ ⟨f (t 2),f (t 3)⟩
  have hl : (fun j => M (l j)) = l' := by
    funext j
    fin_cases j <;> first | exact hc _ | exact map_one M | exact QuadraticAlgebra.ext (map_zero f) (map_one f) | rfl
  change M (scalar _ * homogenizedAt _ i l ((algebraMap R A) z) ((algebraMap R A) (t 6))) =
    scalar' _ * homogenizedAt _ i l' _ _
  rw [map_mul,hc,map_homogenizedAt,hcomp,hl,hi,hi]
  rfl

@[expose] noncomputable def rowComponent {R : Type*} [CommRing R] (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (i : Fin 24) (imag : Bool) : MvPolynomial (Fin 7) R :=
  let a := rowFamily (MvPolynomial.C.comp c) k q (MvPolynomial.C z) MvPolynomial.X i
  if imag then a.im else a.re

theorem eval_rowComponent {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S)
    (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R)
    (i : Fin 24) (imag : Bool) (t : Fin 7 → S) :
    eval₂ f t (rowComponent c k q z i imag) =
    let a := rowFamily (f.comp c) k q (f z) t i
    if imag then a.im else a.re := by
  let φ := eval₂Hom f t
  have h := rowFamily_map φ (MvPolynomial.C.comp c) k q (MvPolynomial.C z) X i
  have hx : φ ∘ MvPolynomial.X = t := funext fun j => eval₂_X _ _ _
  have hc : φ.comp (MvPolynomial.C.comp c) = f.comp c := RingHom.ext fun r => eval₂_C _ _ _
  have hz : φ (MvPolynomial.C z) = f z := eval₂_C _ _ _
  cases imag
  · have H := congrArg QuadraticAlgebra.re h
    change φ _ = (rowFamily _ k q _ (φ ∘ X) i).re at H
    rw [hc,hz] at H
    exact H.trans (congrArg (fun w => (rowFamily (f.comp c) k q (f z) w i).re) hx)
  · have H := congrArg QuadraticAlgebra.im h
    change φ _ = (rowFamily _ k q _ (φ ∘ X) i).im at H
    rw [hc,hz] at H
    exact H.trans (congrArg (fun w => (rowFamily (f.comp c) k q (f z) w i).im) hx)

@[expose] noncomputable def pivotBase {R : Type*} [CommRing R] (c : ℂ →+* R) (U : R) : Fin 7 → R :=
  ![U,-1,-(c (1/2))*U,1,0,U,0]

@[expose] def correctionDirection {R : Type*} (p : FirstCorrection R) (h : R) : Fin 7 → R :=
  ![p.v0,p.v1,p.e0,p.e1,p.s0,p.s1,h]

private theorem firstJetHom_jet {R : Type*} [CommRing R] (a b : R) :
    firstJetHom R (PowerSeries.C a + PowerSeries.X * PowerSeries.C b) = tangentPair a b := by
  apply TrivSqZeroExt.ext
  · change PowerSeries.constantCoeff _ = a
    simp
  · change PowerSeries.coeff 1 _ = b
    simp [PowerSeries.coeff_one_mul,PowerSeries.coeff_C]

/-- Values of the two actual coefficients are obtained from the polynomial row
component and its directional derivative. -/
theorem liftedRow_jet {R : Type} [CommRing R] (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R)
    (i : Fin 24) (imag : Bool) :
    let U := splitRoot c k q z
    let v := pivotBase c U
    let P := rowComponent c k q z i imag
    let a := liftedRow c k q z p i
    let f := if imag then a.im else a.re
    firstJetHom R f = tangentPair (eval v P)
      (∑ j, eval v (pderiv j P) * correctionDirection p 1 j) := by
  let U := splitRoot c k q z
  let v := pivotBase c U
  let d := correctionDirection p 1
  let t : Fin 7 → PowerSeries R := fun j => PowerSeries.C (v j) + PowerSeries.X * PowerSeries.C (d j)
  let t' : Fin 7 → PowerSeries R := ![
    PowerSeries.C U + PowerSeries.X * PowerSeries.C p.v0,
    PowerSeries.C (-1) + PowerSeries.X * PowerSeries.C p.v1,
    PowerSeries.C (-(c (1/2))*U) + PowerSeries.X * PowerSeries.C p.e0,
    PowerSeries.C 1 + PowerSeries.X * PowerSeries.C p.e1,
    PowerSeries.X * PowerSeries.C p.s0, PowerSeries.C U + PowerSeries.X * PowerSeries.C p.s1, PowerSeries.X]
  have htt : t = t' := by
    funext j
    fin_cases j <;> first | rfl | simp [t,t',v,d,pivotBase,correctionDirection,Matrix.cons_val]
  let P := rowComponent c k q z i imag
  have hp := eval_rowComponent PowerSeries.C c k q z i imag t'
  change eval₂ PowerSeries.C t' P =
    (if imag then (liftedRow c k q z p i).im else (liftedRow c k q z p i).re) at hp
  rw [← htt] at hp
  let J := firstJetHom R
  have hc : J.comp PowerSeries.C = (TrivSqZeroExt.inlAlgHom R R R).toRingHom.comp (RingHom.id R) := by
    ext r
    · change PowerSeries.constantCoeff (PowerSeries.C r) = r; simp
    · change PowerSeries.coeff 1 (PowerSeries.C r) = 0; simp [PowerSeries.coeff_C]
  change J _ = _
  rw [← hp,hom_eval₂,hc]
  simpa only [t, firstJetHom_jet, J,eval₂_id] using eval₂_dual_jet (RingHom.id R) v d P

end QS.TStar.Grading
