module

public import QS.Lib.PositionTangentBound
import QS.Lib.AdjoinTrdeg
import QS.Lib.DerivationTrdeg
import QS.Proofs.SurfaceParameters
import QS.Proofs.Places
import QS.Proofs.PlaceInduced
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The affine velocity plane over a two-dimensional position image (X88 §5). -/

public section
namespace QS.TStar

open IntermediateField
open scoped IntermediateField

noncomputable section

abbrev positionParam (I : Ideal ChartRing) [I.IsPrime] (j : Fin 3) : positionField I :=
  ⟨positionImage I j, positionImage_mem I j⟩

private theorem positionParam_gen (I : Ideal ChartRing) [I.IsPrime] :
    adjoin ℂ (Set.range (positionParam I)) = ⊤ :=
  QS.adjoin_generators_top (positionImage I)

private theorem exists_second_position (I : Ideal ChartRing) [I.IsPrime]
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2) :
    ∃ j : Fin 3, j ≠ 0 ∧ IsTranscendenceBasis ℂ ![positionParam I j, positionParam I 0] := by
  let B := positionField I
  let p := positionParam I
  let T := adjoin ℂ {p 0}
  have ht' : Transcendental ℂ (p 0) := by
    intro h
    exact transcendental_of_nonconstant I _ ht ((isAlgebraic_algHom_iff (positionField I).val Subtype.val_injective).mpr h)
  have hj : ∃ j, Transcendental T (p j) := by
    by_contra! h
    let M := algebraicClosure T B
    have hgen : ⊤ ≤ M.restrictScalars ℂ := by
      rw [← positionParam_gen I]
      apply adjoin_le_iff.mpr
      rintro _ ⟨j,rfl⟩
      exact mem_algebraicClosure_iff.mpr (not_not.mp (h j))
    letI : Algebra.IsAlgebraic T B := (algebraicClosure.eq_top_iff T B).mp
      ((restrictScalars_eq_top_iff (K := ℂ)).mp (top_unique hgen))
    have hsum := trdeg_add_eq ℂ T (A := B)
    rw [trdeg_eq_zero (R := T) (A := B), add_zero, hb] at hsum
    have hle := QS.trdeg_adjoin_range_le (K := ℂ) (fun _ : Fin 1 => p 0)
    rw [Set.range_const, Cardinal.mk_fin] at hle
    exact (by norm_num : ¬(2 : Cardinal) ≤ 1) (hsum ▸ hle)
  obtain ⟨j,hj⟩ := hj
  have hj0 : j ≠ 0 := fun he => hj (he ▸ isAlgebraic_algebraMap (⟨p 0, mem_adjoin_simple_self _ _⟩ : T))
  have hi := independent_pair_of_transcendental (p j) (p 0) ht' hj
  exact ⟨j,hj0,hi.isTranscendenceBasis_of_trdeg_le_of_finite (by rw [hb, Cardinal.mk_fin]; norm_num)⟩

private theorem independent_pair_of_generates {B F : Type} [Field B] [Field F] [Algebra B F]
    {x y : Fin 2 → F} (hy : AlgebraicIndependent B y)
    (h : ∀ j, y j ∈ adjoin B (Set.range x)) : AlgebraicIndependent B x := by
  let M := adjoin B (Set.range x)
  let z (i : Fin 2) : M := ⟨y i,h i⟩
  have hz : AlgebraicIndependent B z := (M.val.algebraicIndependent_iff M.val.injective).mp hy
  exact QS.algebraicIndependent_of_card_le_trdeg_adjoin x hz.cardinalMk_le_trdeg

/-- With two independent coordinates x,y, the line parameter y/x is transcendental
and the inverse radius 1/x is transcendental over the resulting coefficient field. -/
theorem independent_inverse_and_ratio {B F : Type} [Field B] [Field F] [Algebra B F]
    {w a : F} (hi : AlgebraicIndependent B ![w,a]) :
    Transcendental B (a⁻¹*w) ∧ Transcendental B⟮a⁻¹*w⟯ a⁻¹ := by
  let x : Fin 2 → F := ![a⁻¹, a⁻¹*w]
  let M := adjoin B (Set.range x)
  have ha : a ≠ 0 := hi.ne_zero 1
  have hm (i) : x i ∈ M := subset_adjoin B _ ⟨i,rfl⟩
  have ha' : a ∈ M := inv_inv a ▸ M.inv_mem (hm 0)
  have hw : w ∈ M := by
    simpa only [x, Matrix.cons_val_one, Matrix.cons_val_zero, ← mul_assoc, mul_inv_cancel₀ ha, one_mul]
      using M.mul_mem ha' (hm 1)
  have hx : AlgebraicIndependent B x :=
    independent_pair_of_generates hi (fun j => by fin_cases j; exact hw; exact ha')
  refine ⟨hx.transcendental 1, IntermediateField.transcendental_adjoin_iff.mpr ?_⟩
  have h := hx.transcendental_adjoin (s := {1}) (i := 0) (by decide)
  rw [show x '' ({1} : Set (Fin 2)) = {a⁻¹*w} from Set.image_singleton] at h
  exact h


abbrev planeVelocity (I : Ideal ChartRing) [I.IsPrime] : Fin 3 → FunctionField I :=
  fun j => toFF I (coord (![Coord.a, .u, .v] j))

/-- The map from velocities to position derivatives is diagonal affine over the position field. -/
private theorem position_derivatives_affine (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] :
    ∃ o m : Fin 3 → positionField I, (∀ j, m j ≠ 0) ∧ ∀ j,
      toFF I (D k (coord (position j))) = (o j : FunctionField I) + m j * planeVelocity I j := by
  let p := positionParam I
  let dl := algebraMap ℂ (positionField I) k.dl
  let s := dl * p 0 + 2 * (p 1 - p 2)
  have hn (j) : p j ≠ 0 := fun h => positionImage_ne_zero I j (congrArg Subtype.val h)
  letI : CharZero (positionField I) := Algebra.charZero_of_charZero ℂ _
  have coe_two : ((2 : positionField I) : FunctionField I) = 2 := map_ofNat (positionField I).val 2
  refine ⟨![p 0 * (2 * (p 1 + p 2) - dl * p 0), p 1 * s, -p 2 * s],
    ![-2 * p 0, p 1, p 2], ?_, ?_⟩
  · intro j
    fin_cases j
    · exact mul_ne_zero (by norm_num) (hn 0)
    · exact hn 1
    · exact hn 2
  · intro j
    fin_cases j
    · change toFF I (D k (coord .t)) = _
      rw [D_coord_t]
      simp [position, s, dl, p, positionParam, positionImage, planeVelocity, toFF_complex,
        Matrix.cons_val, map_ofNat, coe_two]
      <;> ring
    · change toFF I (D k (coord .c)) = _
      rw [D_coord_c]
      simp [position, s, dl, p, positionParam, positionImage, planeVelocity, toFF_complex, sigma,
        Matrix.cons_val, map_ofNat, coe_two]
      <;> ring
    · change toFF I (D k (coord .d)) = _
      rw [D_coord_d]
      simp [position, s, dl, p, positionParam, positionImage, planeVelocity, toFF_complex, sigma,
        Matrix.cons_val, map_ofNat, coe_two]
      <;> ring

/-- A generic point on the line at infinity in the chart a=1. Before specializing h to
zero, both scaled velocities are polynomials over the slope field, and one is its
transcendental generator. -/
theorem exists_tangent_slope (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t)) (hr : nineRowIdeal k ≤ I)
    (hb : Algebra.trdeg ℂ (positionField I) = 2) (h4 : trdegMod I = 4) :
    let a := planeVelocity I 0
    let h := a⁻¹
    ∃ j : Fin 3, j ≠ 0 ∧
      let s := h * planeVelocity I j
      let K := (positionField I)⟮s⟯
      Transcendental (positionField I) s ∧ Transcendental K h ∧
      ∀ l, h * planeVelocity I l ∈ Algebra.adjoin K {h} := by
  let E := FunctionField I
  let B := positionField I
  let p := positionParam I
  let v := planeVelocity I
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  obtain ⟨j,hj,hbase⟩ := exists_second_position I ht hb
  obtain ⟨δ,hδ,_⟩ := PlaceInduced.proof k I inferInstance hs E
  have hd (f : ChartRing) : δ (toFF I f) = toFF I (D k f) := by simpa [E,toExt] using hδ f
  let d (l : Fin 3) := δ ((p l : B) : E)
  have hrow : row k 0 ∈ I :=
    hr (Ideal.subset_span (show chargedRow k 0 ∈ Set.range (chargedRow k) from ⟨0,rfl⟩))
  have hi := independent_derivatives_of_position_basis k I hrow hb h4 _ hbase δ hd
  have hid : AlgebraicIndependent B ![d j,d 0] := by
    convert hi using 1
    funext l
    fin_cases l <;> rfl
  obtain ⟨o,m,hm,hdm⟩ := position_derivatives_affine k I
  have eqn (l : Fin 3) : d l = (o l : E) + m l * v l := (hd _).trans (hdm l)
  let y : Fin 2 → E := ![v j, v 0]
  let N := adjoin B (Set.range y)
  have hy (i) : y i ∈ N := subset_adjoin B _ ⟨i,rfl⟩
  have hiv : AlgebraicIndependent B y := by
    apply independent_pair_of_generates hid
    intro i
    fin_cases i
    · change d j ∈ N
      rw [eqn]
      exact N.add_mem (N.algebraMap_mem _) (N.mul_mem (N.algebraMap_mem _) (hy 0))
    · change d 0 ∈ N
      rw [eqn]
      exact N.add_mem (N.algebraMap_mem _) (N.mul_mem (N.algebraMap_mem _) (hy 1))
  let h := (v 0)⁻¹
  let s := h * v j
  let K := B⟮s⟯
  let A := Algebra.adjoin K {h}
  have ha : v 0 ≠ 0 := hiv.ne_zero 1
  obtain ⟨hst,hht⟩ := independent_inverse_and_ratio hiv
  refine ⟨j,hj,hst,hht,?_⟩
  have hc (x : B) : (x : E) ∈ A := A.algebraMap_mem (algebraMap B K x)
  have hh : h ∈ A := Algebra.subset_adjoin (Set.mem_singleton _)
  have haj : h * v j ∈ A := A.algebraMap_mem (⟨s,mem_adjoin_simple_self _ _⟩ : K)
  have ha0 : h * v 0 ∈ A := by simpa only [h,inv_mul_cancel₀ ha] using A.one_mem
  have hd' (l : Fin 3) (hl : h * v l ∈ A) : h * d l ∈ A := by
    rw [eqn,mul_add,mul_left_comm h (m l : E)]
    exact A.add_mem (A.mul_mem hh (hc _)) (A.mul_mem (hc _) hl)
  intro l
  have H := QS.derivation_mem_span_of_transcendenceBasis _ hbase (δ.compAlgebraMap B) (p l)
  have hrange : Set.range (fun i : Fin 2 => (δ.compAlgebraMap B) (![p j,p 0] i)) = {d j,d 0} := by
    ext x
    constructor
    · rintro ⟨i,rfl⟩
      fin_cases i
      · exact Or.inl rfl
      · exact Or.inr rfl
    · rintro (rfl | he)
      · exact ⟨0,rfl⟩
      · exact ⟨1,Set.mem_singleton_iff.mp he |>.symm⟩
  rw [hrange, Submodule.mem_span_pair] at H
  obtain ⟨b,c,he⟩ := H
  change (b : E) * d j + (c : E) * d 0 = d l at he
  have H' : h * d l ∈ A := by
    rw [← he,mul_add,mul_left_comm h (b : E),mul_left_comm h (c : E)]
    exact A.add_mem (A.mul_mem (hc _) (hd' j haj)) (A.mul_mem (hc _) (hd' 0 ha0))
  have hml : (m l : E) ≠ 0 := Subtype.coe_ne_coe.mpr (hm l)
  have e : h * v l = ((m l : E))⁻¹ * (h * d l - h * o l) := by
    rw [eqn,mul_add,add_sub_cancel_left]
    field_simp
  rw [e]
  exact A.mul_mem (hc ((m l)⁻¹)) (A.sub_mem H' (A.mul_mem hh (hc _)))

end
end QS.TStar
