module

public import QS.Lib.ThreefoldFibreAxisField
public import QS.Lib.ThreefoldFibreAxisJetSound
import QS.Lib.CertChart
import QS.Proofs.Places
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! Evaluate the axis jet on the given prime. All coefficients other than
the three scale letters are elements of the original position field. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime] {k : Constants ℂ} {s : Bool}
variable {δ : Derivation ℂ (FunctionField I) (FunctionField I)}

namespace AxisModel
variable (M : AxisModel I k s δ)

abbrev U : positionField I := -2*(M.l:positionField I)
abbrev R₂ : positionField I := ((4*M.l^2+2*M.l+4*M.θ M.l : ParameterCurve (positionParam I 0)) : positionField I)
abbrev Y (_M : AxisModel I k s δ) : positionField I := positionParam I (freeIndex s)
abbrev V : positionField I := 2*M.Y*(1+(M.l:positionField I))

@[expose] def values {A : Type*} (f : positionField I → A) (ε Q W : A) (j : ℕ) : A :=
  if hj : j < 9 then ![ε,Q,W,f M.U,f M.R₂,f M.V,f M.u₀,f M.r₁,f M.r₀] ⟨j,hj⟩
  else f (baseAlphabet k I (j-9))

theorem values_map {A B : Type*} (f : positionField I → A) (g : A → B) (ε Q W : A) :
    g ∘ M.values f ε Q W = M.values (g ∘ f) (g ε) (g Q) (g W) := by
  funext j
  by_cases h : j < 9
  · interval_cases j <;> rfl
  · simp only [Function.comp_apply,values,dif_neg h]

private theorem slope_one_coeff {F : Type} [Field F] [CharZero F] [Algebra ℂ F]
    (θ : Derivation ℂ F F) (l : F) (h : -2*l=1) : 4*l^2+2*l+4*θ l=0 := by
  have hl : l = -(1/2:F) := by linear_combination -h/2
  rw [hl,map_neg,show θ (1/2:F)=0 from by
    rw [show (1/2:F) = algebraMap ℂ F (1/2) by rw [map_div₀,map_one,map_ofNat],θ.map_algebraMap]]
  ring

theorem exceptional_parameters (h : M.U=1) : M.R₂=0 ∧ M.V=M.Y := by
  let F := ParameterCurve (positionParam I 0)
  letI : CharZero F := Algebra.charZero_of_charZero ℂ _
  have h' : -2*M.l=1 := Subtype.val_injective (p := fun x => x ∈ F) h
  constructor
  · exact congrArg Subtype.val (slope_one_coeff M.θ M.l h')
  · change 2*M.Y*(1+(M.l:positionField I))=M.Y
    change -2*(M.l:positionField I)=1 at h
    linear_combination -M.Y*h

private theorem row_inclusion (g : ChartRing →+* Closure I) (T : TermTable) :
    T.eval (g ∘ chartSymbols k) = g (proj (specialize k T)) := by
  rw [proj_specialize,map_mul,numerator_map]
  change algebraMap ℚ _ T.scale*_ = g (algebraMap ℚ ChartRing T.scale)*_
  congr 1
  exact congrArg (fun r : ℚ →+* Closure I => r T.scale) (Subsingleton.elim _ (g.comp (algebraMap ℚ ChartRing)))

private theorem scaled_acc {K : Type*} [Field K] (a v x q r₂ rv r₁ r₀ ρ : K)
    (hq : q=x*a) (hv : x*v=1) (hρ : ρ=rv*v+r₂*a^2+r₁*a+r₀) :
    r₂*(q*q)+rv*x+(r₁*(q*x)+r₀*(x*x))=x^2*ρ := by
  rw [hρ,hq]
  linear_combination -x*rv*hv

-- Transport the four normalized letters through the function-field, closure, and valuation-ring embeddings.
set_option maxHeartbeats 1100000 in
theorem actual_rows (P : InfinityPlace I) (hδ : ∀ g, δ (toFF I g) = toFF I (D k g))
    (hr : nineRowIdeal k ≤ I) (mode : AxisExpansion) (ε Q W x q : P.ring)
    (hq : ε*Q=q) (hx : (if mode=.exceptional then ε else ε*ε)*W=x)
    (ha : (q:Closure I)=(x:Closure I)*velocity I 0)
    (hv : (x:Closure I)*velocity I (freeIndex s)=1)
    (he : mode=.exceptional → M.U=1) :
    let := (P.baseMap.comp (algebraMap ℚ (positionField I))).toAlgebra
    axisValue s mode (M.values P.baseMap ε Q W) = 0 := by
  let B := positionField I
  let E := FunctionField I
  let g := (incl I).comp (toFF I)
  let φ := incl I
  let f := φ.comp (positionField I).val.toRingHom
  let raw := g ∘ Cert.chartSymbols k
  let w := M.values f (ε:Closure I) (Q:Closure I) (W:Closure I)
  have N := congrArg φ M.velocity_eq
  change φ (planeVelocity I (axisIndex s))=φ ((M.U:E)*planeVelocity I 0+(M.u₀:E)) at N
  simp only [map_add,map_mul] at N
  change velocity I (axisIndex s)=f M.U*velocity I 0+f M.u₀ at N
  have SR := congrArg φ M.acceleration_eq
  change φ (δ (planeVelocity I (axisIndex s))+(planeVelocity I (axisIndex s))^2) =
    φ ((M.V:E)*planeVelocity I (freeIndex s)+(M.R₂:E)*(planeVelocity I 0)^2+(M.r₁:E)*planeVelocity I 0+(M.r₀:E)) at SR
  simp only [map_add,map_mul,map_pow] at SR
  have hU : (if mode=.exceptional then 1 else w 3) = f M.U := by
    by_cases e : mode=.exceptional
    · rw [if_pos e,he e,map_one]
    · rw [if_neg e]; rfl
  have hR₂ : (if mode=.exceptional then 0 else w 4) = f M.R₂ := by
    by_cases e : mode=.exceptional
    · rw [if_pos e,(M.exceptional_parameters (he e)).1,map_zero]
    · rw [if_neg e]; rfl
  have hV : (if mode=.exceptional then w (if s then 10 else 11) else w 5) = f M.V := by
    by_cases e : mode=.exceptional
    · rw [if_pos e,(M.exceptional_parameters (he e)).2]; cases s <;> rfl
    · rw [if_neg e]; rfl
  have hn : raw (axisN s)=velocity I (axisIndex s) := by cases s <;> rfl
  have hy : raw (axisV s)=velocity I (freeIndex s) := by cases s <;> rfl
  have hF : (sideField s).eval raw=φ (δ (planeVelocity I (axisIndex s))) := by
    cases s
    · exact (row_inclusion g _).trans (congrArg φ (by change _ = δ (toFF I (coord .u)); rw [hδ,D,chartDerivation_coord]; rfl))
    · exact (row_inclusion g _).trans (congrArg φ (by change _ = δ (toFF I (coord .v)); rw [hδ,D,chartDerivation_coord]; rfl))
  have rz (j : Fin 4) (hj : row k j ∈ I) : (rowTable j).eval raw=0 :=
    (row_inclusion g _).trans ((congrArg φ ((toFF_eq_zero_iff_mem I _).mpr hj)).trans (map_zero _))
  letI : Algebra ℚ P.ring := (P.baseMap.comp (algebraMap ℚ B)).toAlgebra
  apply P.ring.subtype_injective
  rw [map_zero,map_axisValue,M.values_map]
  change axisValue s mode w = 0
  apply axis_normalized_rows s mode w raw (x:Closure I) (q:Closure I) ((x:Closure I)*raw (axisN s))
    ((x:Closure I)^2*((sideField s).eval raw+(raw (axisN s))^2)) (left_ne_zero_of_mul_eq_one hv)
  · exact congrArg Subtype.val hq
  · cases mode <;> exact congrArg Subtype.val hx
  · rw [hU,hn,N,ha]
    change f M.U*((x:Closure I)*velocity I 0)+f M.u₀*(x:Closure I) = (x:Closure I)*(f M.U*velocity I 0+f M.u₀)
    ring
  · rw [hR₂,hV,hn,hF]
    exact scaled_acc (velocity I 0) (velocity I (freeIndex s)) _ _ (f M.R₂) (f M.V) (f M.r₁) (f M.r₀) _ ha hv SR
  · exact ha
  · rfl
  · rw [hy]; exact hv
  · rfl
  · intro j h₃ h₄ h₅ h₆
    have hj : ¬ 9+j.val<9 := by omega
    simp only [w,values,dite_eq_right hj,Nat.add_sub_cancel_left]
    apply congrArg φ
    rw [← actual_letters (I := I) k j]
    fin_cases j <;> first | contradiction | rfl
  · exact rz 0 (hr (Ideal.subset_span (show chargedRow k 0 ∈ Set.range (chargedRow k) from ⟨0,rfl⟩)))
  · exact rz 1 (hr (Ideal.subset_span (show chargedRow k 3 ∈ Set.range (chargedRow k) from ⟨3,rfl⟩)))

end AxisModel
end
end QS.ThreefoldFibreProof
