module

public import QS.Lib.ThreefoldFibreAxisChart
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.Ring

/-! Cancellation of the two radial powers in the valuation-ring quotient.
After the cancellation the formula remains valid at W=0. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime] {k : Constants ℂ} {s : Bool}
variable {δ : Derivation ℂ (FunctionField I) (FunctionField I)}

abbrev axisHead {A : Type*} [CommRing A] (side : Bool) (mode : AxisExpansion) (v : ℕ → A) :=
  let t := v 9
  let c := v 10
  let d := v 11
  let y := if side then c else d
  match mode with
  | .quadratic => axisQuadratic t c d y (v 1) (v 2) (v 3) (v 4) (v 5)
  | .cubic => axisCubic side t c d y (v 1) (v 2) (v 3) (v 4) (v 5)
  | .exceptional => t^2*c*d*58*(v 1)^2

theorem map_axisHead {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B) (side : Bool) (mode : AxisExpansion)
    (v : ℕ → A) : f (axisHead side mode v) = axisHead side mode (f ∘ v) := by
  cases side <;> cases mode <;> simp only [axisHead,axisCubic,axisQuadratic,Bool.false_eq_true,ite_true,ite_false,
    Function.comp_apply,map_add,map_sub,map_mul,map_pow,map_ofNat]

theorem expectValue_radial {A : Type*} [CommRing A] (side : Bool) (mode : AxisExpansion) (v : ℕ → A) :
    expectValue side mode v=v 0^(mode.order-1)*axisHead side mode v := by cases mode <;> rfl

namespace AxisModel
variable (M : AxisModel I k s δ)

theorem head_quadratic {A : Type*} [CommRing A] (f : positionField I →+* A) (Q W : A) :
    axisHead s .quadratic (M.values f 0 Q W) =
    axisQuadratic (f (positionParam I 0)) (f (positionParam I 1)) (f (positionParam I 2))
      (f M.Y) Q W (f M.U) (f M.R₂) (f M.V) := by cases s <;> rfl

theorem head_cubic {A : Type*} [CommRing A] (f : positionField I →+* A) (Q W : A) :
    axisHead s .cubic (M.values f 0 Q W) =
    axisCubic s (f (positionParam I 0)) (f (positionParam I 1)) (f (positionParam I 2))
      (f M.Y) Q W (f M.U) (f M.R₂) (f M.V) := by cases s <;> rfl

theorem head_exceptional {A : Type*} [CommRing A] (f : positionField I →+* A) (Q W : A) :
    axisHead s .exceptional (M.values f 0 Q W) =
      (f (positionParam I 0))^2*f (positionParam I 1)*f (positionParam I 2)*58*Q^2 := rfl

theorem initial_equation (P : InfinityPlace I) (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (hr : nineRowIdeal k ≤ I)
    (mode : AxisExpansion) (hc : axisCheck s mode = true) (ε Q W x q : P.ring)
    (hh : P.residue ε=0) (hn : ε ≠ 0) (hq : ε*Q=q) (hx : (if mode=.exceptional then ε else ε*ε)*W=x)
    (ha : (q:Closure I)=(x:Closure I)*velocity I 0) (hv : (x:Closure I)*velocity I (freeIndex s)=1)
    (he : mode=.exceptional → M.U=1 ∧ P.residue W=0) :
    axisHead s mode (M.values P.residueBase 0 (P.residue Q) (P.residue W))=0 := by
  let B := positionField I
  let O := P.ring
  letI : Algebra ℚ P.ring := (P.baseMap.comp (algebraMap ℚ B)).toAlgebra
  let n := mode.order-1
  let J := initialIdeal ε n
  let π := Ideal.Quotient.mk J
  let w := M.values P.baseMap ε Q W
  have hmode : n+1 = mode.order := by cases mode <;> rfl
  have hp (ij) (h : ij ∈ axisPairs) : (π ∘ w) ij.1*(π ∘ w) ij.2=1 := by
    change ij ∈ [(9,16),(10,17),(11,18)] at h
    simp only [List.mem_cons,List.mem_nil_iff,or_false] at h
    rcases h with rfl | rfl | rfl
    all_goals
      change (π.comp P.baseMap) (positionParam I _)*(π.comp P.baseMap) ((positionParam I _)⁻¹)=1
      rw [← map_mul,mul_inv_cancel₀ (position_nonzero _),map_one]
  have e0 : (π ∘ w) 0 ^ mode.order=0 := hmode ▸ initial_nilpotent ε n hh
  have eW (hm : mode=.exceptional) : (π ∘ w) 0^2*(π ∘ w) 2=0 := by
    change π ε^2*π W=0
    rw [← map_pow,← map_mul,Ideal.Quotient.eq_zero_iff_mem]
    apply Ideal.mem_span_singleton_mul.mpr
    exact ⟨W,(IsLocalRing.residue_eq_zero_iff _).mp (he hm).2,by cases hm; rfl⟩
  have H := axis_jet_identity s mode hc (π ∘ w) hp e0 eW
  have H₀ := M.actual_rows P hδ hr mode ε Q W x q hq hx ha hv (fun hm => (he hm).1)
  change axisValue s mode w=0 at H₀
  rw [← map_axisValue π,H₀,map_zero,expectValue_radial] at H
  have hr0 : π (ε^n*axisHead s mode w) = 0 := by
    rw [map_mul,map_pow,map_axisHead]; exact H.symm
  have H' := initial_cancel ε _ n hn hr0
  change P.residue (axisHead s mode w)=0 at H'
  rw [map_axisHead,M.values_map,hh] at H'
  exact H'

end AxisModel
end
end QS.ThreefoldFibreProof
