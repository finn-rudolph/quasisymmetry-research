module

public import QS.Lib.ThreefoldFibreTiltedJet
import QS.Lib.AdjoinTrdeg
import QS.Proofs.Places
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! Integral values and first derivatives of the antidiagonal coordinates.
The derivative is multiplied by 2h², so the surviving position derivatives
are cM and −dM, where M is the residue of h²(u−v). -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

namespace InfinityPlace
variable (P : InfinityPlace I)

structure TiltCoordinates where
  h : P.ring
  hh : P.residue h = 0
  a : P.ring
  s : P.ring
  m : P.ring
  e : P.ring
  ha : (a : Closure I) = (h : Closure I)*velocity I 0
  hs : (s : Closure I) = (h : Closure I)*(velocity I 1+velocity I 2)
  hm : (m : Closure I) = (h : Closure I)^2*(velocity I 1-velocity I 2)
  he : (e : Closure I) = (h : Closure I)^3*incl I (toFF I (coord .eta))

namespace TiltCoordinates
variable {P} (z : P.TiltCoordinates)

abbrev C (x : ℂ) := P.baseMap (algebraMap ℂ (positionField I) x)
abbrev p (j : Fin 3) := P.baseMap (positionParam I j)
abbrev speed := 2*(z.h : Closure I)^2
abbrev posDot (k : Constants ℂ) : Fin 3 → P.ring :=
  ![2*z.h*p 0*(z.h*P.baseMap (timeOffset k I)-2*z.a),
    p 1*(z.h*z.s+z.m+2*z.h^2*P.baseMap (positionOffset k I)),
    p 2*(z.h*z.s-z.m-2*z.h^2*P.baseMap (positionOffset k I))]

-- Compare the coordinate and intermediate-field embeddings in all three charts.
set_option maxHeartbeats 800000 in
theorem posDot_val (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (j : Fin 3) :
    (z.posDot k j : Closure I) = z.speed*incl I (δ (positionImage I j)) := by
  obtain ⟨dt,dc,dd,_⟩ := position_equations k δ hδ
  let φ := incl I
  let f : positionField I →+* Closure I := φ.comp (positionField I).val.toRingHom
  fin_cases j
  · change 2*(z.h:Closure I)*φ (positionImage I 0)*((z.h:Closure I)*f (timeOffset k I)-2*(z.a:Closure I)) = z.speed*φ (δ (positionImage I 0))
    conv_rhs => rw [dt,map_mul φ,map_sub φ,map_mul φ,map_ofNat φ]
    rw [z.ha]
    change 2*(z.h:Closure I)*φ (positionImage I 0)*((z.h:Closure I)*f (timeOffset k I)-2*((z.h:Closure I)*velocity I 0)) =
      2*(z.h:Closure I)^2*(φ (positionImage I 0)*(f (timeOffset k I)-2*velocity I 0))
    ring
  · change φ (positionImage I 1)*((z.h:Closure I)*(z.s:Closure I)+(z.m:Closure I)+2*(z.h:Closure I)^2*f (positionOffset k I)) = z.speed*φ (δ (positionImage I 1))
    conv_rhs => rw [dc,map_mul φ,map_add φ]
    rw [z.hs,z.hm]
    change φ (positionImage I 1)*((z.h:Closure I)*((z.h:Closure I)*(velocity I 1+velocity I 2))+(z.h:Closure I)^2*(velocity I 1-velocity I 2)+2*(z.h:Closure I)^2*f (positionOffset k I)) =
      2*(z.h:Closure I)^2*(φ (positionImage I 1)*(velocity I 1+f (positionOffset k I)))
    ring
  · change φ (positionImage I 2)*((z.h:Closure I)*(z.s:Closure I)-(z.m:Closure I)-2*(z.h:Closure I)^2*f (positionOffset k I)) = z.speed*φ (δ (positionImage I 2))
    conv_rhs => rw [dd,map_mul φ,map_sub φ]
    rw [z.hs,z.hm]
    change φ (positionImage I 2)*((z.h:Closure I)*((z.h:Closure I)*(velocity I 1+velocity I 2))-(z.h:Closure I)^2*(velocity I 1-velocity I 2)-2*(z.h:Closure I)^2*f (positionOffset k I)) =
      2*(z.h:Closure I)^2*(φ (positionImage I 2)*(velocity I 2-f (positionOffset k I)))
    ring

theorem baseDot_mem (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (b : positionField I) :
    z.speed*incl I (δ (b : FunctionField I)) ∈ P.ring := by
  let B := positionField I
  let E := FunctionField I
  let π := incl I
  let V := P.ring.toSubring
  have H (b : B) : π (b:E) ∈ V := P.base b
  have hgen : IntermediateField.adjoin ℂ (Set.range (positionParam I)) = ⊤ := QS.adjoin_generators_top (positionImage I)
  have hy : b ∈ IntermediateField.adjoin ℂ (Set.range (positionParam I)) := hgen ▸ Set.mem_univ _
  induction hy using IntermediateField.adjoin_induction with
  | mem x hx => obtain ⟨j,rfl⟩ := hx; exact z.posDot_val k δ hδ j ▸ (z.posDot k j).property
  | algebraMap x =>
    change z.speed*π (δ (algebraMap ℂ E x)) ∈ V
    rw [δ.map_algebraMap,map_zero,mul_zero]; exact V.zero_mem
  | add x y _ _ hx hy =>
    change z.speed*π (δ ((x:E)+y)) ∈ V
    rw [map_add,map_add,mul_add]; exact V.add_mem hx hy
  | mul x y _ _ hx hy =>
    change z.speed*π (δ ((x:E)*y)) ∈ V
    rw [δ.leibniz,smul_eq_mul,smul_eq_mul,map_add,map_mul,map_mul]
    convert V.add_mem (V.mul_mem (H x) hy) (V.mul_mem (H y) hx) using 1 <;> ring
  | inv x _ hx =>
    change z.speed*π (δ ((x:E)⁻¹)) ∈ V
    rw [Derivation.leibniz_inv,smul_eq_mul,map_mul,map_neg,map_pow,map_inv₀]
    have hx' := H x⁻¹
    change π ((x:E)⁻¹) ∈ V at hx'
    rw [map_inv₀] at hx'
    convert V.mul_mem (V.neg_mem (V.pow_mem hx' 2)) hx using 1 <;> ring

abbrev baseDot (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (b : positionField I) : P.ring :=
  ⟨_,z.baseDot_mem k δ hδ b⟩

theorem baseDot_pos (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (j : Fin 3) :
    z.baseDot k δ hδ (positionParam I j) = z.posDot k j := Subtype.ext (z.posDot_val k δ hδ j).symm

theorem baseDot_const (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (x : ℂ) :
    z.baseDot k δ hδ (algebraMap ℂ (positionField I) x) = 0 := by
  apply Subtype.ext
  change z.speed*incl I (δ (algebraMap ℂ (FunctionField I) x)) = 0
  rw [δ.map_algebraMap,map_zero,mul_zero]

theorem scaled_acceleration (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) :
    ∃ b : P.ring, (b : Closure I) = (z.h : Closure I)^2*incl I (δ (planeVelocity I 0)) := by
  let f := P.baseMap
  let b := algebraMap ℂ (positionField I) k.hF -
    2*algebraMap ℂ (positionField I) k.dl*positionParam I 0*positionParam I 1
  refine ⟨z.h^2*f b-z.a^2,?_⟩
  change (z.h:Closure I)^2*incl I (b:FunctionField I)-(z.a:Closure I)^2 =
    (z.h:Closure I)^2*incl I (δ (toFF I (coord .a)))
  rw [hδ,D_coord_a,z.ha]
  have hb : (b : FunctionField I) = algebraMap ℂ _ k.hF - 2*algebraMap ℂ _ k.dl*positionImage I 0*positionImage I 1 := rfl
  rw [hb]
  simp only [map_sub,map_mul,map_pow,map_ofNat,toFF_complex]
  change _ = (z.h:Closure I)^2*(_-(velocity I 0)^2-2*_*incl I (positionImage I 0)*incl I (positionImage I 1))
  ring

end TiltCoordinates
end InfinityPlace
end
end QS.ThreefoldFibreProof
