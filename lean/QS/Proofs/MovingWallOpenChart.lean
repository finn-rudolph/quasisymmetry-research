module

public import QS.Data.MovingWallOpen
public import QS.Lib.PolynomialChartSpecialization
public import QS.Proofs.ExceptionalWallFaces
import Mathlib.Tactic.FieldSimp

/-! Solving the two mixed residue rows and differentiating both solutions
before substituting in the cubic row. Here E = D/X, l = L/X, s = P/X,
and y = h/X². -/

@[expose] public section
namespace QS.TStar.MovingWall
open IntegerPolynomialIdentity

variable {K : Type} [Field K] [CharZero K]

def velocities : Fin 4 → Expr 4 := ![velocity0,velocity1,velocity2,velocity3]
def offset : Expr 4 := (.var 3 : Expr 4).sub (.lit 1)

structure Faces (z : Fin 4 → K) (u v uu vv q : K) : Prop where
  trace : traceBase.eval z + traceL.eval z*u + traceP.eval z*v = 0
  mixed : mixedBase.eval z + mixedL.eval z*u + mixedP.eval z*v = 0
  cubic : differenceBase.eval z + differenceL.eval z*u + differenceP.eval z*v +
    differenceLL.eval z*uu + differencePP.eval z*vv = 0
  radial : radialBase.eval z + radialL.eval z*u + radialP.eval z*v = 4*q

structure Motion (E : Derivation ℤ K K) (z : Fin 4 → K) (u v uu vv : K) : Prop where
  db : E (z 0) = z 0*(2*z 2-z 1)
  dl : E (z 1) = u-z 1*(z 3-1)
  ds : E (z 2) = v-z 2*(z 3-1)
  dy : E (z 3) = -2*z 3*(z 3-1)
  du : E u = uu-2*u*(z 3-1)
  dv : E v = vv-2*v*(z 3-1)

def chart (j : PolarFace.Jet K) : Fin 4 → K := ![j.b,j.l/j.x,j.p/j.x,j.k.hF/j.x^2]
def profileValue (j : PolarFace.Jet K) := j.k.omF + 2*j.k.hF*j.k.omG/j.x + j.k.hFF/j.x^2

theorem chart_motion (j : PolarFace.Jet K) (m : PolarFace.WallMotion j) (hx : j.x ≠ 0) :
    Motion (j.x⁻¹ • m.d) (chart j) (j.dl/j.x^2) (j.dp/j.x^2) (j.ddl/j.x^3) (j.ddp/j.x^3) := by
  constructor <;>
    simp [chart,smul_apply,m.d.leibniz_div,m.d.leibniz_pow,m.dx,m.dl,m.dp,m.db,m.dh,m.ddl,m.ddp,
      smul_eq_mul] <;> field_simp <;> ring

theorem chart_faces (j : PolarFace.Jet K) (hx : j.x ≠ 0)
    (hw : PolarFace.w11 j = 0) (hm : PolarFace.w30 j = 0)
    (hd : PolarFace.w31 j = 0) (hc : PolarFace.c3 j = 0) :
    Faces (chart j) (j.dl/j.x^2) (j.dp/j.x^2) (j.ddl/j.x^3) (j.ddp/j.x^3) (profileValue j) := by
  have cancel (w : ℕ) (e : K) (he : j.x^w*e = 0) := (mul_eq_zero.mp he).resolve_left (pow_ne_zero w hx)
  constructor
  · apply cancel 2
    rw [←hw]
    simp [traceBase,traceBaseCoeffs,traceL,traceLCoeffs,traceP,tracePCoeffs,
      PolarFace.w11,chart,Expr.dense4,Expr.dense3,Expr.dense2,Expr.dense1,Expr.horner,Expr.eval]
    field_simp <;> ring
  · apply cancel 2
    rw [←hm]
    simp [mixedBase,mixedBaseCoeffs,mixedL,mixedLCoeffs,mixedP,mixedPCoeffs,
      PolarFace.w30,chart,Expr.dense4,Expr.dense3,Expr.dense2,Expr.dense1,Expr.horner,Expr.eval]
    field_simp <;> ring
  · apply cancel 3
    rw [←hd]
    simp [differenceBase,differenceBaseCoeffs,differenceL,differenceLCoeffs,differenceP,differencePCoeffs,differenceLL,differenceLLCoeffs,differencePP,differencePPCoeffs,
      PolarFace.w31,chart,Expr.dense4,Expr.dense3,Expr.dense2,Expr.dense1,Expr.horner,Expr.eval]
    field_simp <;> ring
  · apply sub_eq_zero.mp
    apply cancel 2
    rw [←hc]
    simp [radialBase,radialBaseCoeffs,radialL,radialLCoeffs,radialP,radialPCoeffs,
      PolarFace.c3,chart,profileValue,Expr.dense4,Expr.dense3,Expr.dense2,Expr.dense1,Expr.horner,Expr.eval]
    field_simp <;> ring

def delta : Expr 4 := (traceL.mul mixedP).sub (mixedL.mul traceP)

private theorem solved (z : Fin 4 → K) (u v uu vv q : K) (hb : Transcendental ℤ (z 0))
    (faces : Faces z u v uu vv q) : den.eval z*u = uNum.eval z ∧ den.eval z*v = vNum.eval z := by
  have hp := parameter_factor_ne 0 z hb delta pivot (.lit 1) (by decide +kernel)
    (by simp [Expr.eval]) (by decide +kernel)
  have H (c a b : Expr 4)
      (ht : (((den.mul c).add (a.mul uNum)).add (b.mul vNum)).test = true)
      (h : c.eval z+a.eval z*u+b.eval z*v=0) :
      a.eval z*(den.eval z*u-uNum.eval z)+b.eval z*(den.eval z*v-vNum.eval z)=0 := by
    have h' := Expr.test_sound ht z
    simp only [Expr.eval] at h'
    linear_combination den.eval z*h-h'
  have w := H traceBase traceL traceP (by decide +kernel) faces.trace
  have r := H mixedBase mixedL mixedP (by decide +kernel) faces.mixed
  simp only [delta,Expr.eval_sub,Expr.eval] at hp
  constructor
  · apply sub_eq_zero.mp; apply (mul_eq_zero.mp _).resolve_left hp
    linear_combination mixedP.eval z*w-traceP.eval z*r
  · apply sub_eq_zero.mp; apply (mul_eq_zero.mp _).resolve_left hp
    linear_combination traceL.eval z*r-mixedL.eval z*w

private def second (f : Expr 4) : Expr 4 :=
  ((den.mul (f.deriv velocities)).sub (f.mul (den.deriv velocities))).add
    ((((.lit 2 : Expr 4).mul offset).mul f).mul (den.pow 2))

private def cubicNumerator : Expr 4 :=
  ((((den.pow 3).mul differenceBase).add
    ((den.pow 2).mul ((differenceL.mul uNum).add (differenceP.mul vNum)))).add
    (differenceLL.mul (second uNum))).add (differencePP.mul (second vNum))

structure OpenChart (E : Derivation ℤ K K) (z : Fin 4 → K) (q : K) : Prop where
  velocity : ∀ i, den.eval z * E (z i) = (velocities i).eval z
  factors : fFactor.eval z = 0 ∨ gFactor.eval z = 0
  profile : 4*den.eval z*q = profileNum.eval z

theorem open_chart (E : Derivation ℤ K K) (z : Fin 4 → K) (u v uu vv q : K)
    (hb : Transcendental ℤ (z 0)) (m : Motion E z u v uu vv) (r : Faces z u v uu vv q) :
    OpenChart E z q := by
  obtain ⟨hu,hv⟩ := solved z u v uu vv q hb r
  let D := den.eval z • E
  have vel (i : Fin 4) : D (z i) = (velocities i).eval z := by
    fin_cases i
    · have eq := Expr.eq_of_test (den.mul ((Expr.var 0).mul (((Expr.lit 2).mul (.var 2)).sub (.var 1)))) velocity0
        (by decide +kernel) z
      change den.eval z*E (z 0) = velocity0.eval z
      rw [m.db]
      simpa only [Expr.eval,Expr.eval_sub,Int.cast_ofNat] using eq
    · have eq := Expr.eq_of_test (uNum.sub (den.mul ((Expr.var 1).mul offset))) velocity1 (by decide +kernel) z
      simp only [Expr.eval_sub,Expr.eval,offset,Int.cast_one,←hu] at eq
      change den.eval z*E (z 1) = _; rw [m.dl,mul_sub]; exact eq
    · have eq := Expr.eq_of_test (vNum.sub (den.mul ((Expr.var 2).mul offset))) velocity2 (by decide +kernel) z
      simp only [Expr.eval_sub,Expr.eval,offset,Int.cast_one,←hv] at eq
      change den.eval z*E (z 2) = _; rw [m.ds,mul_sub]; exact eq
    · have eq := Expr.eq_of_test (den.mul ((((Expr.lit (-2)).mul (.var 3)).mul offset))) velocity3 (by decide +kernel) z
      change den.eval z*E (z 3) = velocity3.eval z
      rw [m.dy]
      simpa only [Expr.eval,offset,Expr.eval_sub,Int.cast_neg,
        Int.cast_ofNat,Int.cast_one] using eq
  have second_eq (f : Expr 4) (a a' : K) (he : den.eval z*a = f.eval z)
      (ha : E a = a'-2*a*(z 3-1)) : den.eval z^3*a' = (second f).eval z := by
    have e := congrArg D he
    rw [D.leibniz] at e
    simp only [second,Expr.eval,Expr.eval_sub,Expr.eval_pow,Expr.eval_deriv D z velocities vel,
      offset,Int.cast_ofNat,Int.cast_one,←he]
    change den.eval z*(den.eval z*E a)+a*D (den.eval z) = D (f.eval z) at e
    rw [ha,←he] at e
    linear_combination den.eval z*e
  have hU := second_eq _ _ _ hu m.du
  have hV := second_eq _ _ _ hv m.dv
  refine ⟨vel,?_,?_⟩
  · have eq := Expr.eq_of_test cubicNumerator (multiplier.mul (fFactor.mul gFactor)) (by decide +kernel) z
    have hn := parameter_factor_ne 0 z hb multiplier unitB (.lit 1) (by decide +kernel)
      (by simp [Expr.eval]) (by decide +kernel)
    simp only [cubicNumerator,Expr.eval,Expr.eval_pow,←hu,←hv,←hU,←hV] at eq
    apply mul_eq_zero.mp; apply (mul_eq_zero.mp _).resolve_left hn
    linear_combination den.eval z^3*r.cubic-eq
  · have eq := Expr.eq_of_test (((den.mul radialBase).add (radialL.mul uNum)).add (radialP.mul vNum))
      profileNum (by decide +kernel) z
    simp only [Expr.eval,←hu,←hv] at eq
    linear_combination eq-den.eval z*r.radial

end QS.TStar.MovingWall
