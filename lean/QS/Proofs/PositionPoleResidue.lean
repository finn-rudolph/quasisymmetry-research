module

public import QS.Proofs.PositionPoleQuotient
public import Mathlib.FieldTheory.Separable
import Mathlib.Tactic

/-! Stationary points of the residue equations and the residue conic. -/

@[expose] public section
namespace QS.TStar.PositionPole
open PositionPoleData

def residueValues {A : Type*} [Zero A] (r l m e : A) : ℕ → A
  | 0 => r | 1 => l | 2 => m | 3 => e | _ => 0

noncomputable def residueRow {F : Type*} [Field F] [CharZero F] (i : Fin 6) (r l m e : F) : F :=
  formValue (residueValues r l m e) (seed i)

def residueSpeed {F : Type*} [Field F] (r l m : F) := (l+r*m)/2+2*r^2

structure ResidueSystem {F : Type*} [Field F] [CharZero F]
    (D : Derivation ℚ F F) (r l m e : F) : Prop where
  unit : 1-r^2 ≠ 0
  dr : D r = (1-r^2)*(m/2+2*r)
  dl : D l = -l*(2+l+residueSpeed r l m)
  dm : D m = 2*e-(l+residueSpeed r l m)*m
  de : D e = -3*l*(m+r*l)/2-(l+2*residueSpeed r l m)*e
  rows (j : Fin 3) : residueRow (Fin.natAdd 3 j) r l m e = 0

theorem deriv_algebraic {F : Type*} [Field F] [CharZero F]
    (D : Derivation ℚ F F) (x : F) (h : IsAlgebraic ℚ x) : D x = 0 := by
  let p := minpoly ℚ x
  have hx : Polynomial.aeval x p = 0 := minpoly.aeval ℚ x
  have hp := (minpoly.irreducible h.isIntegral).separable.aeval_derivative_ne_zero hx
  have chain (q : Polynomial ℚ) : D (Polynomial.aeval x q) = Polynomial.aeval x q.derivative * D x := by
    induction q using Polynomial.induction_on' with
    | add u v hu hv => simp [hu,hv,add_mul]
    | monomial n a =>
      rw [Polynomial.aeval_monomial,D.leibniz,D.leibniz_pow,D.map_algebraMap,
        Polynomial.derivative_monomial,Polynomial.aeval_monomial]
      simp only [smul_eq_mul,nsmul_eq_mul,map_mul,map_natCast]
      ring
  exact (mul_eq_zero.mp ((chain p).symm.trans (by rw [hx,map_zero]))).resolve_left hp

noncomputable def stationaryPoly : Polynomial ℚ :=
  let X := Polynomial.X (R := ℚ)
  (-48)*X^5-248*X^4-480*X^3-128*X^2-512*X

private theorem stationary_difference {F : Type*} [Field F] [CharZero F] (r l : F) :
    residueRow 4 r l (-4*r) (-3*r*l) - residueRow 5 r l (-4*r) (-3*r*l) =
      Polynomial.aeval l stationaryPoly := by
  norm_num [residueRow,formValue,residueValues,seed,seeds,stationaryPoly,map_ofNat] <;> ring

private theorem stationary_zero {F : Type*} [Field F] [CharZero F] (r : F) :
    residueRow 3 r 0 (-4*r) 0 = -128*(r^2+1) := by
  norm_num [residueRow,formValue,residueValues,seed,seeds] <;> ring

theorem stationary_conic {F : Type*} [Field F] [CharZero F] (D : Derivation ℚ F F)
    (r l m e : F) (h : ResidueSystem D r l m e) (hr : IsAlgebraic ℚ r) :
    l=0 ∧ e=0 ∧ m= -4*r ∧ r^2= -1 := by
  have dr := deriv_algebraic D r hr
  have hm : m = -4*r := by
    have H := (mul_eq_zero.mp (h.dr.symm.trans dr)).resolve_left h.unit
    linear_combination 2*H
  have dm : D m = 0 := by rw [hm,D.leibniz,dr,map_neg,show D (4:F)=0 from D.map_natCast 4]; simp
  have he : e= -3*r*l := by
    have H := h.dm.symm.trans dm
    rw [hm] at H
    dsimp [residueSpeed] at H
    linear_combination H/2
  have root : Polynomial.aeval l stationaryPoly = 0 := by
    rw [←stationary_difference r,←hm,←he]
    exact sub_eq_zero.mpr ((h.rows 1).trans (h.rows 2).symm)
  have hn : stationaryPoly ≠ 0 := by
    intro hz
    have eq := congrArg (Polynomial.eval (1:ℚ)) hz
    norm_num [stationaryPoly] at eq
  have dl := deriv_algebraic D l ⟨stationaryPoly,hn,root⟩
  have dl' := h.dl.symm.trans dl
  rw [hm] at dl'
  dsimp [residueSpeed] at dl'
  have hcases := mul_eq_zero.mp dl'
  have hl : l = 0 := by
    rcases hcases with hl|hl
    · exact neg_eq_zero.mp hl
    · have lval : l= -4/3 := by linear_combination (2/3)*hl
      rw [lval] at root
      norm_num [stationaryPoly,map_ofNat] at root
  have ez : e=0 := by simp [he,hl]
  have z0 := h.rows 0
  rw [hl,ez,hm] at z0
  change residueRow 3 r 0 (-4*r) 0 = 0 at z0
  rw [stationary_zero] at z0
  exact ⟨hl,ez,hm,by linear_combination -z0/128⟩

end QS.TStar.PositionPole
