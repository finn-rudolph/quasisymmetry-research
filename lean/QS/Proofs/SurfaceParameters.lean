module

public import QS.Proofs.SurfaceCoordinates
import Mathlib.RingTheory.FiniteType
import Mathlib.RingTheory.EssentialFiniteness
import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Algebra
import Mathlib.Logic.Equiv.Fin.Basic

namespace QS.TStar

open scoped IntermediateField

set_option backward.isDefEq.respectTransparency false in
public theorem functionField_essFiniteType (I : Ideal ChartRing) [I.IsPrime] :
    Algebra.EssFiniteType ℂ (FunctionField I) := by
  let cs : Fin 7 → Coord := ![.t, .c, .d, .a, .u, .v, .eta]
  let : Finite Coord := Finite.of_surjective cs (by
    intro i
    cases i
    all_goals first | exact ⟨0, rfl⟩ | exact ⟨1, rfl⟩ | exact ⟨2, rfl⟩ | exact ⟨3, rfl⟩ |
      exact ⟨4, rfl⟩ | exact ⟨5, rfl⟩ | exact ⟨6, rfl⟩)
  let : Algebra.EssFiniteType (ChartRing ⧸ I) (FunctionField I) :=
    Algebra.EssFiniteType.of_isLocalization (FunctionField I) (nonZeroDivisors (ChartRing ⧸ I))
  exact Algebra.EssFiniteType.comp ℂ (ChartRing ⧸ I) (FunctionField I)

public theorem transcendental_of_nonconstant (I : Ideal ChartRing) [I.IsPrime]
    (f : ChartRing) (h : ¬ ConstMod I f) : Transcendental ℂ (toFF I f) := by
  intro ha
  have hm := mem_algebraicClosure_iff.mpr ha
  rw [IntermediateField.eq_bot_of_isAlgClosed_of_isAlgebraic (algebraicClosure ℂ (FunctionField I))] at hm
  obtain ⟨b, hb⟩ := IntermediateField.mem_bot.mp hm
  apply h
  refine ⟨b, (toExt_eq_zero_iff I (FunctionField I) _).mp ?_⟩
  rw [map_sub, toExt_const]
  exact sub_eq_zero.mpr hb.symm

/-- Independence of a pair, with the second coordinate taken as the base parameter. -/
public theorem independent_pair_of_transcendental {F : Type} [Field F] [Algebra ℂ F] (y t : F)
    (ht : Transcendental ℂ t) (hy : Transcendental ℂ⟮t⟯ y) :
    AlgebraicIndependent ℂ ![y, t] := by
  let xs : Fin 1 → F := ![t]
  have hr : Set.range xs = {t} := by ext z; simp [xs, Matrix.range_cons]
  have ho : AlgebraicIndependent ℂ (fun i : Option (Fin 1) => i.elim y xs) := by
    apply AlgebraicIndependent.option_iff.mpr
    refine ⟨algebraicIndependent_iff_transcendental.mpr ht, IntermediateField.transcendental_adjoin_iff.mp ?_⟩
    rwa [hr]
  convert ho.comp (finSuccEquiv 1) (finSuccEquiv 1).injective using 1
  funext i
  fin_cases i <;> rfl

/-- At a nonconstant parameter, a nonzero relation modulo the prime makes the second
coordinate algebraic over the parameter field. -/
public theorem algebraic_of_relation_mod (I : Ideal ChartRing) [I.IsPrime] (t x : ChartRing)
    (ht : ¬ ConstMod I t)
    (h : ∃ P : MvPolynomial (Fin 2) ℂ, P ≠ 0 ∧ MvPolynomial.aeval ![t, x] P ∈ I) :
    IsAlgebraic ℂ⟮toFF I t⟯ (toFF I x) := by
  by_contra hx
  have hi := independent_pair_of_transcendental _ _ (transcendental_of_nonconstant I t ht) hx
  have hj : AlgebraicIndependent ℂ ![toFF I t, toFF I x] := by
    convert hi.comp (Equiv.swap (0 : Fin 2) 1) (Equiv.swap 0 1).injective using 1
    funext i
    fin_cases i <;> rfl
  obtain ⟨P, hP, hm⟩ := h
  apply hP
  apply hj.eq_zero_of_aeval_eq_zero
  have hv := (toExt_eq_zero_iff I (FunctionField I) _).mpr hm
  let φ := IsScalarTower.toAlgHom ℂ ChartRing (FunctionField I)
  change φ (MvPolynomial.aeval ![t, x] P) = 0 at hv
  rw [MvPolynomial.comp_aeval_apply] at hv
  convert hv using 2
  congr 1
  funext i
  fin_cases i <;> rfl

end QS.TStar
