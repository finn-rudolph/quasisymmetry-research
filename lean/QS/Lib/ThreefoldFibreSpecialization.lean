module

public import QS.Lib.ThreefoldFibreRegular
public import QS.Lib.ThreefoldFibreFlow
import QS.Proofs.SurfaceParameters
import QS.Lib.AdjoinTrdeg
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.Adjoin.Polynomial.Basic
import Mathlib.RingTheory.Algebraic.Integral
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.FieldTheory.AlgebraicClosure

/-! A specialization with nonzero kernel of a one-variable domain over a
field has algebraic image. This applies to possibly non-discrete valuation
rings, and to the Taylor specialization of an invariant boundary divisor. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Polynomial
open scoped nonZeroDivisors IntermediateField
noncomputable section

theorem algebraic_over_adjoin {B S : Type} [Field B] [CommRing S] [Algebra B S]
    (hd : Algebra.trdeg B S ≤ 1) {y : S} (ht : Transcendental B y) (x : S) :
    IsAlgebraic (Algebra.adjoin B {y}) x := by
  by_contra hh
  have hi : AlgebraicIndependent B (fun _ : Unit => y) := (algebraicIndependent_unique_type_iff (x := fun _ : Unit => y)).mpr ht
  have H := (hi.option_iff_transcendental x).mpr (by rw [Set.range_const]; exact hh)
  have H' := H.cardinalMk_le_trdeg.trans hd
  rw [Cardinal.mk_option,Cardinal.mk_unit] at H'
  norm_num at H'

/-- Over a one-dimensional domain, killing one nonzero element makes
every specialized coordinate algebraic over the coefficient field. -/
theorem algebraic_specialization {B S A : Type} [Field B] [CommRing S] [IsDomain S]
    [Algebra B S] [CommRing A] [Algebra B A] (f : S →ₐ[B] A)
    (hd : Algebra.trdeg B S ≤ 1) (h : S) (hne : h ≠ 0) (hz : f h = 0) (y : S) :
    IsAlgebraic B (f y) := by
  by_contra hy
  have ht : Transcendental B y := fun ha => hy (ha.algHom f)
  let R := Algebra.adjoin B ({y} : Set S)
  have ha : IsAlgebraic R h := algebraic_over_adjoin hd ht h
  obtain ⟨r,hr,v,hv⟩ := ha.exists_ne_zero_dvd (mem_nonZeroDivisors_of_ne_zero hne)
  have hval : f (r : S) = 0 := by
    change f (algebraMap R S r) = 0
    rw [hv,map_mul,hz,zero_mul]
  obtain ⟨p,hp⟩ : ∃ p : B[X], aeval y p = (r : S) :=
    by
    have hmem : (r : S) ∈ Algebra.adjoin B {y} := r.property
    rwa [Algebra.adjoin_singleton_eq_range_aeval] at hmem
  have hp' : aeval (f y) p = 0 := by rw [aeval_algHom_apply,hp,hval]
  have hn : p ≠ 0 := by
    intro e
    apply hr
    apply Subtype.ext
    change (r : S) = 0
    simpa only [e,map_zero] using hp.symm
  exact hy ⟨p,hn,hp'⟩

variable {I : Ideal ChartRing} [I.IsPrime]

theorem closure_dimension (hd : Algebra.trdeg (positionField I) (FunctionField I) = 1) :
    Algebra.trdeg (positionField I) (Closure I) = 1 := by
  rw [← trdeg_add_eq (positionField I) (FunctionField I) (A := Closure I),
    hd,trdeg_eq_zero (R := FunctionField I) (A := Closure I),add_zero]

theorem InfinityPlace.residue_algebraic (P : InfinityPlace I)
    (hd : Algebra.trdeg (positionField I) (FunctionField I) = 1) :
    let := P.residueBase.toAlgebra
    Algebra.IsAlgebraic (positionField I) (IsLocalRing.ResidueField P.ring) := by
  let B := positionField I
  let W := P.ring
  let L := IsLocalRing.ResidueField W
  letI : Algebra B W := P.baseMap.toAlgebra
  letI : Algebra B L := P.residueBase.toAlgebra
  let f : W →ₐ[B] L := ⟨P.residue,fun _ => rfl⟩
  let i : W →ₐ[B] Closure I := ⟨W.subtype,fun _ => rfl⟩
  have hd' : Algebra.trdeg B W ≤ 1 :=
    (trdeg_le_of_injective i Subtype.val_injective).trans (closure_dimension hd).le
  obtain ⟨h,x,hh,hx,j,hj⟩ := P.exists_chart
  have hn : h ≠ 0 := by
    intro e
    have H := hx j
    rw [hj,e] at H
    simpa using H
  refine ⟨fun y => ?_⟩
  obtain ⟨v,rfl⟩ := IsLocalRing.residue_surjective y
  exact algebraic_specialization f hd' h hn hh v

theorem time_transcendental (ht : ¬ ConstMod I (coord .t)) : Transcendental ℂ (positionParam I 0) :=
  fun h => transcendental_of_nonconstant I _ ht (h.algHom (positionField I).val)

theorem InfinityPlace.residue_time_dimension (P : InfinityPlace I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hd : Algebra.trdeg (positionField I) (FunctionField I) = 1) :
    let := P.residueTime.toAlgebra
    Algebra.trdeg (TimeField I) (IsLocalRing.ResidueField P.ring) ≤ 1 := by
  let B := positionField I
  let T := TimeField I
  let L := IsLocalRing.ResidueField P.ring
  letI : Algebra B L := P.residueBase.toAlgebra
  letI : Algebra T L := P.residueTime.toAlgebra
  letI : IsScalarTower T B L := .of_algebraMap_eq (fun _ => rfl)
  letI : Algebra.IsAlgebraic B L := P.residue_algebraic hd
  have hd' : Algebra.trdeg T B + Algebra.trdeg B L = Algebra.trdeg T L := by
    exact @trdeg_add_eq T B _ _ _ _ L _ _ _ _ _ _ (IsScalarTower.of_algebraMap_eq (fun _ => rfl))
  rw [trdeg_eq_zero (R := B) (A := L),add_zero] at hd'
  let t : T := ⟨positionParam I 0,IntermediateField.mem_adjoin_simple_self _ _⟩
  have ht' : Transcendental ℂ t := fun e => time_transcendental ht (e.algHom T.val)
  have ht1 := ((algebraicIndependent_unique_type_iff (x := fun _ : Unit => t)).mpr ht').cardinalMk_le_trdeg
  rw [Cardinal.mk_unit] at ht1
  have hsum := trdeg_add_eq ℂ T (A := B)
  rw [hb] at hsum
  dsimp only
  rw [← hd']
  by_contra! h
  have h2 : 2 ≤ Algebra.trdeg T B := by
    simpa only [Nat.cast_one,one_add_one_eq_two] using (Cardinal.natCast_add_one_le_iff (n := 1)).mpr h
  exact (by norm_num : ¬ ((1:Cardinal)+2 ≤ 2)) ((add_le_add ht1 h2).trans_eq hsum)

end
end QS.ThreefoldFibreProof
