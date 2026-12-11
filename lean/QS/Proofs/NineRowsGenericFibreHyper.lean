module

public import QS.Lib.NineRowsGenericFibreDirections
public import QS.Lib.NineRowsGenericFibreCompare
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place

noncomputable section

/-- Eliminate a by a = -u-v, dropping its slot from the alphabet. -/
@[expose] def hyperImage : ℕ → Place.Poly
  | 0 => ⟨[(-1,1),(-1,256)],1⟩
  | j+1 => varPoly j

@[expose] def hyperPoint {A : Type*} [CommRing A] (x : ℕ → A) : ℕ → A
  | 0 => -(x 0+x 1)
  | j+1 => x j

theorem hyperImage_value {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (j : ℕ) :
    (hyperImage j).qeval x = hyperPoint x j := by
  cases j with
  | zero =>
    have h0 : mono x 1 = x 0 := mono_unit x 0
    have h1 : mono x 256 = x 1 := mono_unit x 1
    simp [hyperImage,hyperPoint,Place.Poly.qeval,h0,h1,add_comm]
  | succ j => exact qeval_varPoly x j

@[expose] def hyperCheck (d : Direction) (i : Fin 14) : Bool :=
  proportional (substituteSource 5 hyperImage (d.fullAt i)) (d.hyperAt i)

set_option maxRecDepth 16000 in
-- Each direction checks fourteen full substitutions and primitive integer scalings.
set_option maxHeartbeats 1200000 in
private theorem hyperChecks (d : Direction) (i : Fin 14) : hyperCheck d i = true := by
  cases d <;> fin_cases i <;> decide +kernel

/-- In every rational algebra the primitive hyperplane rows differ from the
restrictions of all fourteen full rows by nonzero rational units. -/
theorem hyper_restriction {A : Type*} [CommRing A] [Algebra ℚ A]
    (d : Direction) (i : Fin 14) (x : ℕ → A) :
    ∃ c : ℚ, c ≠ 0 ∧ Cert.eval (hyperPoint x) (d.fullAt i) =
      algebraMap ℚ A c * Cert.eval x (d.hyperAt i) := by
  have hi (j : ℕ) : 0 < (hyperImage j).den := by cases j <;> exact Nat.zero_lt_one
  obtain ⟨hc,he⟩ := proportional_value x (substituteSource_rep x 5 hyperImage hi (d.fullAt i)) (hyperChecks d i)
  exact ⟨_,hc,by simpa only [hyperImage_value] using he⟩

theorem hyper_of_full {A : Type*} [CommRing A] [Algebra ℚ A] (d : Direction) (x : ℕ → A)
    (h : ∀ dp ∈ d.full, Cert.eval (hyperPoint x) dp.2 = 0) :
    ∀ dp ∈ d.hyper, Cert.eval x dp.2 = 0 := by
  intro dp hdp
  obtain ⟨j,hj,rfl⟩ := List.getElem_of_mem hdp
  let i : Fin 14 := ⟨j,d.hyper_length ▸ hj⟩
  have hf : j < d.full.length := d.full_length ▸ i.isLt
  obtain ⟨c,hc,he⟩ := hyper_restriction d i x
  have hz : Cert.eval (hyperPoint x) (d.fullAt i) = 0 := by
    simpa [Direction.fullAt,List.getD,i,hf] using h _ (List.getElem_mem hf)
  rw [hz] at he
  have hu := (isUnit_iff_ne_zero.mpr hc).map (algebraMap ℚ A)
  have hh := hu.mul_right_eq_zero.mp he.symm
  simpa [Direction.hyperAt,List.getD,i,hj] using hh

end
end QS.NineRowsGenericFibreProof
