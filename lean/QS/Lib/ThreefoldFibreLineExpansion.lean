module

public import QS.Lib.ThreefoldFibreLineInvariant
import Mathlib.Tactic.LinearCombination

/-! Over the invariant curve z, the forced scalar equation has a particular
solution of degree two in w=1/t. The remaining homogeneous solution B
satisfies B⁴w algebraic over z. -/

@[expose] public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading IntermediateField
open scoped IntermediateField
noncomputable section

def forceForm {F : Type} [Field F] (s : Bool) (z κ n dl h g w : F) :=
  let p := z+κ/2*w
  let c := p/n
  (p+3/8*w)*(n+c)+dl*g/4*(if s then c-n else n-c)+h*g/4*w+κ/(8*n)*w^2+(if s then κ*dl/2 else 0)

theorem map_forceForm {F L : Type} [Field F] [Field L] (i : F →+* L) (s : Bool) (z κ n dl h g w : F) :
    i (forceForm s z κ n dl h g w) = forceForm s (i z) (i κ) (i n) (i dl) (i h) (i g) (i w) := by
  cases s <;> simp only [forceForm,Bool.false_eq_true,ite_true,ite_false,map_mul,map_add,map_sub,map_pow,
    map_div₀,map_ofNat,map_zero]

theorem force_polynomial {F : Type} [Field F] [CharZero F] (s : Bool) (z κ n dl h g w : F) :
    let B := forceForm s z κ n dl h g
    B w=B 0+(B 1-B (-1))/2*w+((B 1+B (-1))/2-B 0)*w^2 := by
  cases s <;> simp only [forceForm,Bool.false_eq_true,ite_true,ite_false] <;> ring

theorem LineTrace.force_form {L : Type} [Field L] [CharZero L] (r : LineTrace L) (s : Bool)
    (ht : r.t ≠ 0) (hc : r.c ≠ 0) (hd : r.d ≠ 0) :
    r.force s=forceForm s r.z r.κ (r.n s) r.dl r.h r.g r.w := by
  cases s <;> simp only [forceForm,LineTrace.z,LineTrace.w,LineTrace.force,LineTrace.n,LineTrace.p,
    Bool.false_eq_true,ite_true,ite_false] <;> field_simp [ht,hc,hd] <;> ring

private theorem solve_euler {L : Type} [Field L] [CharZero L] [Algebra ℂ L] (D : Derivation ℂ L L)
    (w a b c S : L) (dw : D w=2*w) (da : D a=0) (db : D b=0) (dc : D c=0)
    (ds : D S= -S/2+(a+b*w+c*w^2)) :
    let J := 2*a+(2/5)*b*w+(2/9)*c*w^2
    D ((S-J)^4*w)=0 := by
  let A := 2*a
  let B := (2/5)*b
  let C := (2/9)*c
  have dconst (p q : ℕ) : D ((p:L)/(q:L))=0 := by
    rw [D.leibniz_div_const _ _ (D.map_natCast q),D.map_natCast p,smul_zero]
  have dA : D A=0 := by
    rw [show A=2*a from rfl,D.leibniz,show D 2=0 from D.map_natCast 2,da]; simp
  have dB : D B=0 := by
    rw [show B=(2/5)*b from rfl,D.leibniz,db,show D (2/5)=0 from dconst 2 5]; simp
  have dC : D C=0 := by
    rw [show C=(2/9)*c from rfl,D.leibniz,dc,show D (2/9)=0 from dconst 2 9]; simp
  let J := A+B*w+C*w^2
  have dJ : D J=2*B*w+4*C*w^2 := by
    simp only [J,map_add,D.leibniz,D.leibniz_pow,dA,dB,dC,dw,smul_eq_mul,nsmul_eq_mul]
    norm_num; ring
  change D ((S-J)^4*w)=0
  rw [D.leibniz,D.leibniz_pow,map_sub,dJ,ds,dw]
  simp only [smul_eq_mul,nsmul_eq_mul,J,A,B,C]
  norm_num; ring

structure LineExpansion {L : Type} [Field L] [Algebra ℂ L] (r : LineTrace L) (s : Bool) where
  n : ParameterCurve r.z
  hn : (n:L)=r.n s
  a₀ : ParameterCurve r.z
  a₁ : ParameterCurve r.z
  a₂ : ParameterCurve r.z
  b : L
  sum : r.p*r.H=(a₀:L)+(a₁:L)*r.w+(a₂:L)*r.w^2+b
  quartic : b^4*r.w ∈ ParameterCurve r.z
  time : Transcendental (ParameterCurve r.z) r.t

variable {L : Type} [Field L] [Algebra ℂ L] [CharZero L] {s : Bool} {r : LineTrace L}

theorem LineMotion.expansion (M : LineMotion r s) (dim : Algebra.trdeg ℂ L ≤ 2)
    (hz : Transcendental ℂ r.z) (ht : r.t ≠ 0) (hc : r.c ≠ 0) (hd : r.d ≠ 0)
    (κ dl h g : ℂ) (eκ : r.κ=algebraMap ℂ L κ) (eδ : r.dl=algebraMap ℂ L dl)
    (eh : r.h=algebraMap ℂ L h) (eg : r.g=algebraMap ℂ L g) : Nonempty (LineExpansion r s) := by
  let F := ParameterCurve r.z
  let f := F.val.toRingHom
  let cst := algebraMap ℂ F
  let Z : F := curveTime r.z
  letI : CharZero F := Algebra.charZero_of_charZero ℂ F
  have dt : M.ξ r.t ≠ 0 := M.ξt ▸ mul_ne_zero (by norm_num) ht
  have dz := M.ξz (eκ ▸ M.ξ.map_algebraMap κ) ht (mul_ne_zero hc hd)
  have mem (y : L) (dy : M.ξ y=0) : y ∈ F := mem_algebraicClosure_iff.mpr
    (first_integral_algebraic M.ξ hz dim dz dy dt)
  obtain ⟨θ,hθ⟩ := curve_euler r.z hz
  have fixed (b : F) : M.ξ (f b)=0 := by
    have H := on_parameter_curve (B := L) (E := L) r.z hz M.ξ θ hθ 0 (by simpa using dz) b
    change M.ξ (f b)=0*_ at H
    simpa only [zero_mul] using H
  have tn : Transcendental F r.t := by
    intro e
    let b : F := ⟨r.t,mem_algebraicClosure_iff.mpr (e.restrictScalars ℂ⟮r.z⟯)⟩
    exact dt (fixed b)
  let N : F := ⟨r.n s,mem _ M.ξn⟩
  let G := forceForm s Z (cst κ) N (cst dl) (cst h) (cst g)
  let a := G 0
  let b := (G 1-G (-1))/2
  let c := (G 1+G (-1))/2-a
  have ff (v : F) : f (G v)=forceForm s r.z r.κ (r.n s) r.dl r.h r.g (f v) := by
    dsimp only [G]; rw [map_forceForm,eκ,eδ,eh,eg]; rfl
  have force : r.force s=f a+f b*r.w+f c*r.w^2 := by
    have H := force_polynomial s r.z r.κ (r.n s) r.dl r.h r.g r.w
    rw [r.force_form s ht hc hd]
    simpa only [b,c,a,map_add,map_div₀,map_sub,ff,map_zero,map_one,map_neg,map_ofNat] using H
  let J := f (2*a)+f (2/5*b)*r.w+f (2/9*c)*r.w^2
  let E := r.p*r.H-J
  refine ⟨⟨N,rfl,2*a,2/5*b,2/9*c,E,?_,mem _ ?_,tn⟩⟩
  · change _ = J+(r.p*r.H-J); ring
  · have H := solve_euler M.ξ r.w (f a) (f b) (f c) (r.p*r.H) (M.ξw ht) (fixed _) (fixed _) (fixed _)
      ((M.sum_equation (mul_ne_zero hc hd)).trans (congrArg _ force))
    simpa only [E,J,map_mul,map_div₀,map_ofNat] using H

end
end QS.ThreefoldFibreProof
