module

public import QS.Statements.VelocityBoundary
public import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp

/-! The rational chart-ideal equality applies at points over every characteristic-zero
field. Both velocity slopes then belong to the field containing the position and G. -/

public section
namespace QS.TStar.Grading
open MvPolynomial

theorem velocity_face_relations (hv : QS.VelocityBoundary) {L : Type*} [Field L] [CharZero L]
    (u v e G : L) (h : ∀ i : Fin 9, aeval ![1,u,v,e,G] (boundaryForm i) = 0) :
    3*(u+v)-4*G = 0 ∧ 2*e-(u-v) = 0 ∧ u*v = 0 := by
  let x := X (R := ℚ) (σ := Fin 4)
  let φ : MvPolynomial (Fin 5) ℚ →ₐ[ℚ] MvPolynomial (Fin 4) ℚ := aeval ![1,x 0,x 1,x 2,x 3]
  let ψ : MvPolynomial (Fin 4) ℚ →ₐ[ℚ] L := aeval ![u,v,e,G]
  have comp : ψ.comp φ = aeval ![1,u,v,e,G] := by
    ext j
    fin_cases j <;> simp [ψ,φ,x]
  have hle : Ideal.span (Set.range fun i => φ (boundaryForm i)) ≤ RingHom.ker ψ.toRingHom := by
    apply Ideal.span_le.mpr
    rintro _ ⟨i,rfl⟩
    change ψ (φ (boundaryForm i)) = 0
    rw [← AlgHom.comp_apply, comp, h]
  have heq : Ideal.span (Set.range fun i => φ (boundaryForm i)) =
      Ideal.span {3*(x 0+x 1)-4*x 3,2*x 2-(x 0-x 1),x 0*x 1} := hv.2.2.2.2.2
  rw [heq] at hle
  have hs := hle (Ideal.subset_span (Set.mem_insert (3*(x 0+x 1)-4*x 3) _))
  have hp := hle (Ideal.subset_span (show x 0*x 1 ∈ ({3*(x 0+x 1)-4*x 3,2*x 2-(x 0-x 1),x 0*x 1} : Set _) by simp))
  have he := hle (Ideal.subset_span (show 2*x 2-(x 0-x 1) ∈
      ({3*(x 0+x 1)-4*x 3, 2*x 2-(x 0-x 1), x 0*x 1} : Set _) by simp))
  change ψ _ = 0 at hs he hp
  simpa [ψ,x, map_ofNat] using And.intro hs (And.intro he hp)

theorem velocity_face_roots (hv : QS.VelocityBoundary) {L : Type*} [Field L] [CharZero L]
    (u v e G : L) (h : ∀ i : Fin 9, aeval ![1,u,v,e,G] (boundaryForm i) = 0) :
    (u = 0 ∧ v = 4*G/3) ∨ (u = 4*G/3 ∧ v = 0) := by
  obtain ⟨hs,_,hp⟩ := velocity_face_relations hv u v e G h
  rw [mul_eq_zero] at hp
  rcases hp with hu | hv
  · refine Or.inl ⟨hu, ?_⟩
    rw [hu, zero_add] at hs
    apply (eq_div_iff (by norm_num : (3 : L) ≠ 0)).mpr
    simpa [mul_comm] using sub_eq_zero.mp hs
  · refine Or.inr ⟨?_,hv⟩
    rw [hv, add_zero] at hs
    apply (eq_div_iff (by norm_num : (3 : L) ≠ 0)).mpr
    simpa [mul_comm] using sub_eq_zero.mp hs

theorem velocity_zero_face_roots (hv : QS.VelocityBoundary) {L : Type*} [Field L] [CharZero L]
    (u v e G : L) (h : aeval ![0,u,v,e,G] (boundaryForm 0) = 0) :
    e = u*(u+v) ∨ e = -v*(u+v) := by
  let x := X (R := ℚ) (σ := Fin 4)
  let φ : MvPolynomial (Fin 5) ℚ →ₐ[ℚ] MvPolynomial (Fin 4) ℚ := aeval ![0,x 0,x 1,x 2,x 3]
  let ψ : MvPolynomial (Fin 4) ℚ →ₐ[ℚ] L := aeval ![u,v,e,G]
  have comp : ψ.comp φ = aeval ![0,u,v,e,G] := by
    ext j
    fin_cases j <;> simp [ψ,φ,x]
  have heq : φ (boundaryForm 0) = 16*(x 0*(x 0+x 1)-x 2)*(x 2+x 1*(x 0+x 1)) := hv.2.2.2.1
  rw [← comp, AlgHom.comp_apply, heq] at h
  simp [ψ,x] at h
  rcases h with h | h
  · exact Or.inl (sub_eq_zero.mp h).symm
  · exact Or.inr (by simpa only [neg_mul] using eq_neg_of_add_eq_zero_left h)

theorem velocity_face_slopes_algebraic (hv : QS.VelocityBoundary) {B L : Type*}
    [Field B] [CharZero B] [Field L] [CharZero L] [Algebra B L] (u v e : L) (G : B)
    (h : ∀ i : Fin 9, aeval ![1,u,v,e,algebraMap B L G] (boundaryForm i) = 0) :
    IsAlgebraic B u ∧ IsAlgebraic B v := by
  have hG : IsAlgebraic B (4*algebraMap B L G/3) := by
    simpa only [map_div₀, map_mul, map_ofNat] using isAlgebraic_algebraMap (R := B) (A := L) (4*G/3)
  have hz : IsAlgebraic B (0 : L) := isAlgebraic_zero
  rcases velocity_face_roots hv u v e _ h with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact ⟨hz,hG⟩
  · exact ⟨hG,hz⟩

end QS.TStar.Grading
