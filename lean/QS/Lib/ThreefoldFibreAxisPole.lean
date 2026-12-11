module

public import QS.Lib.ThreefoldFibreAxisResidue
public import QS.Lib.ThreefoldFibreAxisScale
import QS.Lib.ThreefoldFibreAxisCheckQuadratic
import QS.Lib.ThreefoldFibreAxisCheckCubic
import QS.Lib.ThreefoldFibreSlope
import Mathlib.Tactic.LinearCombination

/-! The two initial equations imply the cubic slope equation directly,
including when the residue of v/a² vanishes. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section

private theorem axis_ode {K : Type*} [Field K] [CharZero K] (s : Bool) (t c d y U R V W Lu : K)
    (ht : t ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0) (hR : R=U^2-U-2*Lu) (hV : V=y*(2-U))
    (a : axisQuadratic t c d y 1 W U R V=0) (b : axisCubic s t c d y 1 W U R V=0) :
    16*(32*U+41)*Lu=96*U^3-632*U^2-1293*U-288 := by
  have H := (mul_eq_zero.mp a).resolve_left (mul_ne_zero (mul_ne_zero (pow_ne_zero _ ht) hc) hd)
  simp only [one_pow,mul_one] at H
  have hh : 8*(1-U)*W*y = 9+20*U+16*Lu := by rw [hR,hV] at H; linear_combination -H/2
  have hh' : (256*U+328)*W*y+96*U^2+104*U-81=0 := by
    cases s
    · have C := (mul_eq_zero.mp b).resolve_left (mul_ne_zero (mul_ne_zero (pow_ne_zero _ ht) hc) hd)
      simp only [one_pow,mul_one,one_mul] at C
      linear_combination -(C+(11+3*U)*H)/3
    · have C := (mul_eq_zero.mp b).resolve_left (mul_ne_zero (mul_ne_zero (pow_ne_zero _ ht) hc) hd)
      simp only [one_pow,mul_one,one_mul] at C
      linear_combination -(C+(7+9*U)*H)
  linear_combination (1-U)*hh'-(32*U+41)*hh

private theorem slope_deriv {F : Type} [Field F] [Algebra ℂ F] (θ : Derivation ℂ F F) (l : F) :
    θ (-2*l) = -2*θ l := by
  rw [θ.leibniz,smul_eq_mul,smul_eq_mul,map_neg,show θ 2=0 from θ.map_natCast 2]; ring

private theorem slope_acc_coeff {F K : Type} [Field F] [Field K] [Algebra ℂ F] (g : F →+* K)
    (D : Derivation ℂ F F) (l : F) :
    g (4*l^2+2*l+4*D l)=(g (-2*l))^2-g (-2*l)-2*g (D (-2*l)) := by
  rw [slope_deriv]
  simp only [map_add,map_mul,map_pow,map_neg,map_ofNat]
  ring

variable {I : Ideal ChartRing} [I.IsPrime] {k : Constants ℂ} {s : Bool}
variable {δ : Derivation ℂ (FunctionField I) (FunctionField I)}
namespace AxisModel
variable (M : AxisModel I k s δ)

-- The slope lives on the algebraic time curve, whereas its two jet equations live in the pole's residue field.
set_option maxHeartbeats 700000 in
theorem nonexception_excluded (P : InfinityPlace I) (hP : if s then ConicCentre P 1 0 else ConicCentre P 0 1)
    (hδ : ∀ g, δ (toFF I g)=toFF I (D k g)) (hr : nineRowIdeal k ≤ I)
    (ht : ¬ ConstMod I (coord .t)) (hne : M.U ≠ 1) : False := by
  let B := positionField I
  let K := IsLocalRing.ResidueField P.ring
  let F := ParameterCurve (positionParam I 0)
  let f := P.residueBase
  let g := f.comp F.val.toRingHom
  letI : CharZero B := Algebra.charZero_of_charZero ℂ B
  letI : CharZero K := charZero_of_injective_ringHom f.injective
  letI : CharZero F := Algebra.charZero_of_charZero ℂ F
  have hp (i : Fin 3) : f (positionParam I i) ≠ 0 := (map_ne_zero _).mpr (position_nonzero i)
  have uV : f M.V = f M.Y*(2-f M.U) := by
    change f (2*M.Y*(1+(M.l:B)))=f M.Y*(2-f (-2*(M.l:B)))
    simp only [map_mul,map_add,map_one,map_neg,map_ofNat]
    ring
  obtain ⟨x,q,hx,hq,ha,hv⟩ := axis_scale P s hP
  have xn : x ≠ 0 := fun h => by rw [h] at hv; exact zero_ne_one ((zero_mul _).symm.trans hv)
  rcases axis_compare P x q xn hx with ⟨e,b,en,ee,bb,eq,qx⟩ | ⟨qn,W,qx⟩
  · have H := M.initial_equation P hδ hr .quadratic (axis_quadratic_check s) e b 1 x q ee en eq
      (by simpa using qx) ha hv (by simp)
    rw [M.head_quadratic,bb,map_one] at H
    have H' := (mul_eq_zero.mp H).resolve_left (mul_ne_zero (mul_ne_zero (pow_ne_zero _ (hp 0)) (hp 1)) (hp 2))
    simp only [zero_pow (by decide : 2 ≠ 0),mul_zero,zero_add,mul_one] at H'
    rw [uV] at H'
    apply hne
    apply f.injective
    rw [map_one]
    apply (mul_eq_zero.mp (show f M.Y*(f M.U-1)=0 by linear_combination H'/16)).resolve_left (hp (freeIndex s)) |> sub_eq_zero.mp
  · have A := M.initial_equation P hδ hr .quadratic (axis_quadratic_check s) q 1 W x q hq qn (mul_one _) qx ha hv (by simp)
    have C := M.initial_equation P hδ hr .cubic (axis_cubic_check s) q 1 W x q hq qn (mul_one _) qx ha hv (by simp)
    rw [M.head_quadratic,map_one] at A
    rw [M.head_cubic,map_one] at C
    let u : F := -2*M.l
    have uR : f M.R₂ = (g u)^2-g u-2*g (M.θ u) := slope_acc_coeff g M.θ M.l
    have E := axis_ode s (f (positionParam I 0)) (f (positionParam I 1)) (f (positionParam I 2))
      (f M.Y) (g u) (f M.R₂) (f M.V) (P.residue W) (g (M.θ u)) (hp 0) (hp 1) (hp 2) uR uV A C
    have htn : Transcendental ℂ (curveTime (positionParam I 0)) :=
      fun h => (time_transcendental ht) (h.algHom (F.val.restrictScalars ℂ))
    apply cubic_slope_excluded M.θ (curveTime (positionParam I 0)) M.n u htn
      (fun h => position_nonzero (axisIndex s) (M.hn.symm.trans (congrArg Subtype.val h)))
      (parameter_curve_dimension _) M.θt (by rw [M.hl]; dsimp only [u]; ring)
    apply g.injective
    simpa only [map_mul,map_sub,map_add,map_pow,map_ofNat] using E

end AxisModel
end
end QS.ThreefoldFibreProof
