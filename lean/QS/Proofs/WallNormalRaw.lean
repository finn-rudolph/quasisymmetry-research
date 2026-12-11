module

public import QS.Proofs.WallNormalSystem
public import QS.Proofs.RegularPolarFaces
import QS.Proofs.ChartRowAlphabet
import Mathlib.Tactic.FinCases

/-! The first two reciprocal-spin layers in five field and harmonic equations,
specialized to the exceptional profile. The raw input is X124's verified
polynomial expansion of each original numerator. -/
@[expose] public noncomputable section
namespace QS.TStar.WallNormal
open Cert Cert.ChartRowCert Frenet Frenet.Expansion IntegerPolynomialIdentity SquareZeroPolynomial

private def charts : Fin 5 → Layer.Chart :=
  ![Polar.FieldRow.radial.chart,Polar.FieldRow.trace.chart,Polar.FieldRow.mixed.chart,
    Polar.FieldRow.difference.chart,Polar.harmonicChart]

private def expanded : Fin 5 → CPoly := ![expandedC3,expandedW11,expandedW30,expandedW31,expandedH03]

private def parts (i : Fin 5) := (Layer.split (charts i) (expanded i)).getD ([],[])
private def firstTail (r : CPoly) := r.filter fun t => digit t.2 1 == 0
private def tail (i : Fin 5) := firstTail (parts i).2
private def face (i : Fin 5) := (parts i).1

private theorem splitCheck (i : Fin 5) : Layer.split (charts i) (expanded i) =
    some (face i,(parts i).2) := by fin_cases i <;> decide +kernel

private theorem bounds (i : Fin 5) : (face i).all (fun t => t.2 < 256^31) = true ∧
    (tail i).all (fun t => t.2 < 256^31) = true := by fin_cases i <;> decide +kernel

private def firstForm (i : Fin 5) : Expr 22 :=
  (raw letter 31 (face i)).add ((((letter 0).pow (charts i).ampFactor).mul (letter 1)).mul
    (raw letter 31 (tail i)))

private theorem firstCheck (i : Fin 5) : check normals
    ((firstForm i).sub ((rowForm (baseRows i)).subst liftVar)) = true := by
  fin_cases i <;> decide +kernel

private theorem drop_tail {R : Type} [CommRing R] (y : ℕ → R) (h : y 1*y 1 = 0) (r : CPoly) :
    y 1*eval y (firstTail r) = y 1*eval y r := by
  induction r with
  | nil => rfl
  | cons t ts ih =>
    by_cases ht : digit t.2 1=0
    · simp [firstTail,ht,eval_cons,mul_add,←ih]
    · have hv : y 1*((t.1 : R)*mono y t.2)=0 := by
        rw [mono_sub_unit y ht]
        linear_combination (t.1 : R)*mono y (t.2-256^1)*h
      simp [firstTail,ht,eval_cons,mul_add,hv,←ih]

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

def integralLetters (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x)
    (hb : 0 ≤ ν p.spinAmplitude) (hz : ν p.z < 0) : ℕ → valRing ν
  | 0 => (p.polarJet hx hb).b
  | 1 => p.spinParameter hz
  | j+2 => ⟨coords p (j+2),(mem_valRing _ _).mpr (higher_integral p hx j)⟩

private theorem raw_zero (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0) (i : Fin 5) :
    eval (coords p) (expanded i) = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  fin_cases i
  exacts [field_radial_zero p hz,field_trace_zero p hz,mixed_zero p hz,Polar.difference_zero p hz,
    expanded_zero _ _ (image_eq p hz) _ _ _ _ _ H03Division H03Bound (raw_at_zero p 0)]

private theorem integral_equation (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x)
    (hb : 0 ≤ ν p.spinAmplitude) (hz : ν p.z < 0) (i : Fin 5) :
    let y := integralLetters p hx hb hz
    eval y (face i) + y 0^(charts i).ampFactor*y 1*eval y (parts i).2 = 0 := by
  let y := integralLetters p hx hb hz
  let f := (valRing ν).subtype
  have hwall : (charts i).wall = true := by fin_cases i <;> rfl
  have hn : p.z ≠ 0 := by intro h; simp [h] at hz
  have hs := Layer.split_spec (charts i) (coords p) (fun j => f (y j)) p.t_ne hn
    (by rw [Layer.amp,hwall,if_pos rfl]; rfl)
    (by rw [Layer.small,hwall,if_pos rfl]; rfl)
    (fun _ => rfl) (splitCheck i)
  rw [raw_zero p hn] at hs
  have h := (mul_eq_zero.mp hs.symm).resolve_left (mul_ne_zero (pow_ne_zero _ p.t_ne) (pow_ne_zero _ hn))
  apply Subtype.ext
  change f (eval y (face i) + y 0^(charts i).ampFactor*y 1*eval y (parts i).2) = f 0
  simp only [map_add,map_mul,map_pow,map_zero,ChartRowCert.map_eval]
  exact h

/-- The actual integral jet, mapped into a first-order quotient, annihilates
each of the five computed conormal rows. -/
theorem base_zero {R : Type} [CommRing R] (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x)
    (hb : 0 ≤ ν p.spinAmplitude) (hz : ν p.z < 0) (q : valRing ν →+* R) (a : ℕ → R)
    (hsq : ∀ i ∈ normals, ∀ j ∈ normals, a i*a j=0)
    (hy : ∀ i < 31, q (integralLetters p hx hb hz i) = (letter i).eval (fun j => a j.val))
    (i : Fin 5) : (rowForm (baseRows i)).eval (fun j => a j.val) = 0 := by
  let y := fun i => q (integralLetters p hx hb hz i)
  let z := fun i => (letter i).eval (fun j => a j.val)
  have e := eq_of_check a normals hsq _ _ (firstCheck i)
  have eq := congrArg q (integral_equation p hx hb hz i)
  simp only [map_add,map_mul,map_pow,map_zero,ChartRowCert.map_eval] at eq
  change eval y (face i) + y 0^(charts i).ampFactor*y 1*eval y (parts i).2 = 0 at eq
  have h : y 1*y 1 = 0 := by rw [show y 1 = a 11 from hy 1 (by decide)]; exact hsq 11 (by decide) 11 (by decide)
  rw [mul_assoc,←drop_tail y h] at eq
  have evals (f : CPoly) (hf : f.all (fun t => t.2 < 256^31) = true) :
      (raw letter 31 f).eval (fun j => a j.val) = eval y f := by
    rw [raw_spec _ _ _ _ (fun t ht => of_decide_eq_true (List.all_eq_true.mp hf t ht))]
    exact eval_eq_of_bound _ _ 31 f (fun j hj => (hy j hj).symm) hf
  simp only [firstForm,Expr.eval,Expr.eval_pow,evals _ (bounds i).1,evals _ (bounds i).2,
    ←hy 0 (by decide),←hy 1 (by decide),Expr.eval_subst] at e
  change eval y (face i) + y 0^(charts i).ampFactor*y 1*eval y (tail i) =
    (rowForm (baseRows i)).eval (fun j => a j.val) at e
  rw [←e,mul_assoc]
  exact eq

end QS.TStar.WallNormal
