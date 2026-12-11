module

public import QS.Lib.ThreefoldFibreLineInvariant
import QS.Lib.ThreefoldFibreTraceCoefficient
import QS.Lib.ThreefoldFibreSlope
import QS.Proofs.SurfaceParameters
import Mathlib.Tactic.LinearCombination

/-! On cd−κ/(2t)=constant, the linear part of the velocity trace yields
a quadratic in the free position. Its middle coefficient is
h_F ω_G ± δ κ t. Time transcendence forces κ=0 and the outer coefficient
then forces 8tcd+3=0. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Polynomial IntermediateField
open scoped IntermediateField
noncomputable section

private theorem free_coeff {F L : Type} [Field F] [Field L] [Algebra F L] (c d : L) (p A B C' : F)
    (hp : c*d=algebraMap F L p) (hc : Transcendental F c)
    (H : algebraMap F L A*c+algebraMap F L B*d+algebraMap F L C'=0) : A=0 ∧ C'=0 := by
  let q : F[X] := C A*X^2+C C'*X+C (B*p)
  have eq : q=0 := (transcendental_iff_injective.mp hc) (by
    rw [map_zero]
    simp only [q,map_add,map_mul,aeval_C,aeval_X,map_pow,← hp]
    linear_combination c*H)
  have h1 := congrArg (fun f : F[X] => f.coeff 1) eq
  have h2 := congrArg (fun f : F[X] => f.coeff 2) eq
  simpa [q,coeff_C_mul_X_pow,coeff_C_mul_X,coeff_C] using And.intro h2 h1

private theorem cleared_surface {L : Type} [Field L] [CharZero L] (r : LineTrace L) (s : Bool)
    (ht : r.t ≠ 0) (hc : r.c ≠ 0) (hd : r.d ≠ 0)
    (H : r.force s+5*r.κ/(4*r.t)*r.τ+r.κ/r.t*(r.Y*r.pol s+r.dl*r.t)=0) :
    let A := r.p+3/(8*r.t)+5*r.κ/(2*r.t)
    let M := r.κ/(8*r.t^2*r.p)+r.κ^2/(r.t^2*r.p)
    (A-r.dl*r.g/4+(if s then 0 else M))*r.c+
      (A+r.dl*r.g/4+(if s then M else 0))*r.d+
      (r.h*r.g/(4*r.t)+(if s then 1 else -1)*r.κ*r.dl/4)=0 := by
  dsimp only
  convert H using 1
  cases s <;> simp only [LineTrace.force,LineTrace.p,LineTrace.pol,LineTrace.n,LineTrace.τ,LineTrace.Y,
    Bool.false_eq_true,ite_false,ite_true] <;> field_simp [ht,hc,hd] <;> ring

private theorem bad_constant {L : Type} [Field L] [CharZero L] [Algebra ℂ L] (r : LineTrace L) (s : Bool)
    (c₀ κ dl h g : ℂ) (hd : dl ≠ 0) (hh : h ≠ 0)
    (ht : Transcendental ℂ r.t) (hc : r.c ≠ 0) (hd' : r.d ≠ 0)
    (htc : Transcendental (ParameterCurve r.t) r.c)
    (hz : r.z=algebraMap ℂ L c₀) (hk : r.κ=algebraMap ℂ L κ) (hδ : r.dl=algebraMap ℂ L dl)
    (hF : r.h=algebraMap ℂ L h) (hG : r.g=algebraMap ℂ L g)
    (H : r.force s+5*r.κ/(4*r.t)*r.τ+r.κ/r.t*(r.Y*r.pol s+r.dl*r.t)=0) : False := by
  let F := ParameterCurve r.t
  let T : F := curveTime r.t
  let f := algebraMap ℂ F
  let i := algebraMap F L
  letI : CharZero F := Algebra.charZero_of_charZero ℂ F
  have Tn : T ≠ 0 := fun e => ht.ne_zero (congrArg Subtype.val e)
  have scalar (b : ℂ) : i (f b)=algebraMap ℂ L b := rfl
  have time : i T=r.t := rfl
  let p := f c₀+f κ/(2*T)
  have P : i p=r.p := by
    change i (f c₀+f κ/(2*T))=_
    rw [map_add,map_div₀,map_mul,map_ofNat,scalar,scalar,time,← hz,← hk]
    unfold LineTrace.z LineTrace.w
    field_simp [ht.ne_zero]; ring
  let A := p+3/(8*T)+5*f κ/(2*T)
  let M := f κ/(8*T^2*p)+(f κ)^2/(T^2*p)
  let a := A-f dl*f g/4+(if s then 0 else M)
  let b := A+f dl*f g/4+(if s then M else 0)
  let e := f h*f g/(4*T)+(if s then 1 else -1)*f κ*f dl/4
  have E : i a*r.c+i b*r.d+i e=0 := by
    have H' := cleared_surface r s ht.ne_zero hc hd' H
    cases s <;> simpa only [a,b,e,A,M,Bool.false_eq_true,ite_true,ite_false,map_mul,map_div₀,map_sub,map_add,
      map_pow,map_ofNat,map_neg,map_one,map_zero,P,time,scalar,hk,hδ,hF,hG] using H'
  obtain ⟨ha,he⟩ := free_coeff r.c r.d p a b e P.symm htc E
  let sg : ℂ := if s then 1 else -1
  have es : (if s then (1:F) else -1) = f sg := by cases s <;> simp [sg,f]
  have pure : f (sg*κ*dl)*T = f (-(h*g)) := by
    change f h*f g/(4*T)+(if s then (1:F) else -1)*f κ*f dl/4=0 at he
    rw [es] at he
    field_simp [Tn] at he
    simp only [map_mul,map_neg]
    linear_combination he
  have hn : sg*κ*dl=0 := by
    by_contra hne
    have eq : i (f (-(h*g)/(sg*κ*dl))) = r.t := by
      rw [map_div₀,← pure,mul_div_cancel_left₀ _ ((map_ne_zero f).mpr hne),time]
    exact ht (eq ▸ isAlgebraic_algebraMap (R := ℂ) (-(h*g)/(sg*κ*dl)))
  have kn : κ=0 := (mul_eq_zero.mp ((mul_eq_zero.mp hn).resolve_right hd)).resolve_left (by cases s <;> norm_num [sg])
  have gn : g=0 := by
    rw [kn,mul_zero,zero_mul,map_zero,zero_mul,eq_comm,map_eq_zero,neg_eq_zero] at pure
    exact (mul_eq_zero.mp pure).resolve_left hh
  have ap : f c₀+3/(8*T)=0 := by
    cases s <;> simpa [a,A,M,p,kn,gn] using ha
  have cp : c₀ ≠ 0 := by
    intro h0
    apply (mul_ne_zero hc hd')
    change r.p=0
    rw [← P]
    simp [p,h0,kn]
  have eq : i (f (-3/(8*c₀)))=r.t := by
    rw [map_div₀,map_neg,map_mul,map_ofNat,map_ofNat]
    apply congrArg i (a₂ := T)
    field_simp [Tn] at ap
    field_simp [(map_ne_zero f).mpr cp]
    linear_combination -ap
  exact ht (eq ▸ isAlgebraic_algebraMap (R := ℂ) (-3/(8*c₀)))

variable {I : Ideal ChartRing} [I.IsPrime]

-- Transfer the transcendental coordinate through the position-field and relative-closure embeddings.
set_option maxHeartbeats 850000 in
theorem line_constant_excluded (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I)=2) (s : Bool) (u v : FibreConstants I)
    (M : LineMotion (lineData k u v) s) (h : IsAlgebraic ℂ (lineData k u v).z) : False := by
  let B := positionField I
  let L := FibreConstants I
  letI : CharZero L := Algebra.charZero_of_charZero ℂ L
  let r := lineData k u v
  let f := algebraMap B L
  have hc₀ := mem_algebraicClosure_iff.mpr h
  rw [IntermediateField.eq_bot_of_isAlgClosed_of_isAlgebraic (algebraicClosure ℂ L)] at hc₀
  obtain ⟨c₀,h₀⟩ := IntermediateField.mem_bot.mp hc₀
  have hz : r.z=algebraMap ℂ L c₀ := h₀.symm
  have ht' : Transcendental ℂ r.t := fun H => time_transcendental ht
    ((isAlgebraic_algHom_iff (IsScalarTower.toAlgHom ℂ B L) (FaithfulSMul.algebraMap_injective B L)).mp H)
  have n (j : Fin 3) := (map_ne_zero f).mpr (position_nonzero (I := I) j)
  have prod : positionParam I 1*positionParam I 2 = algebraMap ℂ B c₀+
      algebraMap ℂ B (profileG k/12)/2*(positionParam I 0)⁻¹ := by
    apply f.injective
    rw [map_add,map_mul,map_mul,map_div₀,map_ofNat,map_inv₀]
    change r.p=algebraMap ℂ L c₀+r.κ/2*r.w
    linear_combination hz
  let T := TimeField I
  have hp : IsAlgebraic T (positionParam I 1*positionParam I 2) := by
    rw [prod]
    let b : T := algebraMap ℂ T c₀+algebraMap ℂ T (profileG k/12)/2*(AdjoinSimple.gen ℂ (positionParam I 0))⁻¹
    exact isAlgebraic_algebraMap b
  have hc := free_position_transcendental hb hp
  have hcT : Transcendental T (positionParam I 1) := by
    intro he
    let c : ParameterCurve (positionParam I 0) := ⟨positionParam I 1,mem_algebraicClosure_iff.mpr he⟩
    exact hc (isAlgebraic_algebraMap c)
  have hi := independent_pair_of_transcendental (positionParam I 1) (positionParam I 0) (time_transcendental ht) hcT
  have hi' : AlgebraicIndependent ℂ ![r.c,r.t] := by
    convert hi.map' (f := IsScalarTower.toAlgHom ℂ B L) (FaithfulSMul.algebraMap_injective (↥B) (↥L)) using 1
    funext j; fin_cases j <;> rfl
  have hf := hi'.transcendental_adjoin (s := ({1} : Set (Fin 2))) (i := (0 : Fin 2)) (by decide)
  have him : ![r.c,r.t] '' ({1} : Set (Fin 2)) = {r.t} := Set.image_singleton
  rw [him] at hf
  have hf' : Transcendental ℂ⟮r.t⟯ r.c := IntermediateField.transcendental_adjoin_iff.mpr hf
  have htc : Transcendental (ParameterCurve r.t) r.c := fun hc' => hf' (hc'.restrictScalars ℂ⟮r.t⟯)
  have H := M.constant_surface_equation (M.ξ.map_algebraMap _) (M.ζ.map_algebraMap _) (M.ξ.map_algebraMap _)
    ht'.ne_zero (mul_ne_zero (n 1) (n 2)) (by rw [show (lineData k u v).z=algebraMap ℂ L c₀ from hz,M.ζ.map_algebraMap])
  exact bad_constant r s c₀ (profileG k/12) k.dl k.hF k.omG (left_ne_zero_of_mul hk) (right_ne_zero_of_mul hk)
    ht' (n 1) (n 2) htc hz rfl rfl rfl rfl H

end
end QS.ThreefoldFibreProof
