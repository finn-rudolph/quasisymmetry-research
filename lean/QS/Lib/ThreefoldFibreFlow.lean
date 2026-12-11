module

public import QS.Lib.ThreefoldFibreConic
import QS.Lib.AdjoinTrdeg
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FinCases

/-! Restriction of the velocity-leading field to the position surface at a
rational boundary section. Only its values on the three positions are needed. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
open scoped IntermediateField
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

abbrev TimeField (I : Ideal ChartRing) [I.IsPrime] := ℂ⟮positionParam I 0⟯

namespace InfinityPlace
variable (P : InfinityPlace I)
abbrev residueBase := P.residue.comp P.baseMap
abbrev residueTime := P.residueBase.comp (TimeField I).val.toRingHom

/-- The rescaled field on a conic chart. In the chart u=1 only the
v/u equation is needed, and in the chart v=1 only the u/v equation. -/
@[expose] def HasConicFlow (x : Fin 3 → P.ring) (e : P.ring) : Prop :=
  let L := IsLocalRing.ResidueField P.ring
  let T := TimeField I
  let := P.residueTime.toAlgebra
  let q := P.residueBase ∘ positionParam I
  let u := P.residue (x 1)
  let v := P.residue (x 2)
  let E := P.residue e
  Algebra.trdeg T L ≤ 1 ∧ ∃ D : Derivation T L L,
    D (q 1) = u*q 1 ∧ D (q 2) = v*q 2 ∧
    (x 1 = 1 → D v = -(1+v)*E) ∧ (x 2 = 1 → D u = (1+u)*E)

private theorem restrict_derivation {K B T L : Type*} [Field K] [Field B] [Field T] [Field L]
    [Algebra K B] [Algebra T L] (f : B →+* L) (D : Derivation T L L)
    (hconst : ∀ z : K, D (f (algebraMap K B z)) = 0)
    (stable : ∀ y : B, ∃ z, f z = D (f y)) :
    ∃ d : Derivation K B B, ∀ y, f (d y) = D (f y) := by
  let g (y : B) := (stable y).choose
  have hg (y) : f (g y) = D (f y) := (stable y).choose_spec
  refine ⟨{ toFun := g
            map_add' := fun x y => f.injective (by rw [hg,map_add,map_add,map_add,hg,hg])
            map_smul' := ?_
            map_one_eq_zero' := f.injective (by change f (g 1) = f 0; rw [hg,map_one,D.map_one_eq_zero,map_zero])
            leibniz' := ?_ },hg⟩
  · intro z y
    apply f.injective
    simp only [RingHom.id_apply,Algebra.smul_def]
    rw [hg,map_mul,Derivation.leibniz,hconst,smul_eq_mul,smul_eq_mul,mul_zero,add_zero,map_mul,hg]
  · intro x y
    apply f.injective
    change f (g (x*y)) = f (x*g y + y*g x)
    rw [hg,map_mul,Derivation.leibniz,smul_eq_mul,smul_eq_mul,map_add,map_mul,map_mul,hg,hg]

-- Checking the induced field map through both intermediate-field subtype towers takes extra reductions.
set_option maxHeartbeats 1200000 in
/-- A derivation over the time field whose logarithmic velocities are
integers descends to a complex derivation of the position field. -/
theorem descend_tangent (u v : ℤ) :
    let L := IsLocalRing.ResidueField P.ring
    let := P.residueTime.toAlgebra
    ∀ (D : Derivation (TimeField I) L L),
      D (P.residueBase (positionParam I 1)) = u*P.residueBase (positionParam I 1) →
      D (P.residueBase (positionParam I 2)) = v*P.residueBase (positionParam I 2) →
      ∃ d : Derivation ℂ (positionField I) (positionField I), d (positionParam I 0) = 0 ∧
        d (positionParam I 1) = u*positionParam I 1 ∧ d (positionParam I 2) = v*positionParam I 2 := by
  classical
  let L := IsLocalRing.ResidueField P.ring
  let B := positionField I
  let T := TimeField I
  let f := P.residueBase
  letI : Algebra T L := P.residueTime.toAlgebra
  dsimp only
  intro D h1 h2
  have hconst (z : ℂ) : D (f (algebraMap ℂ B z)) = 0 :=
    D.map_algebraMap (algebraMap ℂ T z)
  have h0 : D (f (positionParam I 0)) = 0 :=
    D.map_algebraMap (⟨_,IntermediateField.mem_adjoin_simple_self _ _⟩ : T)
  have hgen : IntermediateField.adjoin ℂ (Set.range (positionParam I)) = ⊤ :=
    QS.adjoin_generators_top (positionImage I)
  have stable (y : B) : ∃ z : B, f z = D (f y) := by
    have hy : y ∈ IntermediateField.adjoin ℂ (Set.range (positionParam I)) := hgen ▸ Set.mem_univ _
    induction hy using IntermediateField.adjoin_induction with
    | mem x hx =>
      obtain ⟨j,rfl⟩ := hx
      fin_cases j
      · exact ⟨0,(map_zero f).trans h0.symm⟩
      · exact ⟨u*positionParam I 1,by rw [map_mul,map_intCast]; exact h1.symm⟩
      · exact ⟨v*positionParam I 2,by rw [map_mul,map_intCast]; exact h2.symm⟩
    | algebraMap z => exact ⟨0,(map_zero f).trans (hconst z).symm⟩
    | add x y _ _ hx hy =>
      obtain ⟨a,ha⟩ := hx
      obtain ⟨b,hb⟩ := hy
      exact ⟨a+b,by simp only [map_add,ha,hb]⟩
    | mul x y _ _ hx hy =>
      obtain ⟨a,ha⟩ := hx
      obtain ⟨b,hb⟩ := hy
      exact ⟨x*b+y*a,by simp only [map_mul,map_add,ha,hb,Derivation.leibniz,smul_eq_mul]⟩
    | inv x _ hx =>
      obtain ⟨a,ha⟩ := hx
      exact ⟨-x⁻¹^2*a,by simp only [map_mul,map_neg,map_pow,map_inv₀,ha,Derivation.leibniz_inv,smul_eq_mul]⟩
  obtain ⟨d,hg⟩ := restrict_derivation f D hconst stable
  refine ⟨d,f.injective ((hg _).trans (h0.trans (map_zero f).symm)),?_,?_⟩
  · apply f.injective
    rw [hg,h1,map_mul,map_intCast]
  · apply f.injective
    rw [hg,h2,map_mul,map_intCast]

end InfinityPlace
end
end QS.ThreefoldFibreProof
