module

public import QS.Proofs.NineRowsGenericFibreSpecialize
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Change the common projective scale of the covered coordinates so a
chosen unit has value one. The radial parameter and the profile are fixed. -/

public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading
noncomputable section

variable {E : Type} [Field E]

theorem family_velocity_scale {R : Type} [CommRing R] (i : Fin 9) (x : ℕ → R) (s z h : R) :
    familyRow i (fun j => s^rawVelocityWeight j*x j) z (s*h) = s^velocityTarget i*familyRow i x z h := by
  unfold familyRow
  rw [← List.sum_map_mul_left]
  congr 1
  apply List.map_congr_left
  intro t ht
  obtain ⟨hb,hv,_⟩ := packed_bounds i t ht
  have he := scale_packed_mono (1 : R) s x hb
  simp only [one_pow,one_mul] at he
  rw [he,mul_pow]
  have hs : s^(packedVelocity t.2) * s^(velocityTarget i-packedVelocity t.2) = s^velocityTarget i := by
    rw [← pow_add,Nat.add_sub_of_le hv]
  rw [← hs]
  ring

theorem RadialModel.rechart {k : TStar.Constants ℂ} {d : Direction} (m : RadialModel E k d) (i : Fin 5)
    (hu : IsUnit (m.y i)) : ∃ m' : RadialModel E k d, m'.y i = 1 := by
  obtain ⟨s,hs⟩ := hu.exists_left_inv
  have hs0 := left_ne_zero_of_mul (hs.trans_ne one_ne_zero)
  let y (j : Fin 5) := s*m.y j
  let σ := m.base.comp MvPowerSeries.C
  let p := m.base ∘ movingPosition d
  have he : rawInput σ k p y = fun j => s^rawVelocityWeight j*rawInput σ k p m.y j := by
    funext j
    by_cases hj : j < 7
    · suffices ∀ r : Fin 7, rawInput σ k p y r = s^rawVelocityWeight r*rawInput σ k p m.y r from this ⟨j,hj⟩
      intro r
      fin_cases r <;> simp [rawInput,rawVelocityWeight,Matrix.cons_val,y,mul_pow]
    · obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le (show 7≤j by omega)
      rw [Nat.add_comm]
      simp [rawInput,rawVelocityWeight,show ¬ n+7<7 by omega]
  have hr (a : Fin 9) : familyRow a (rawInput σ k p y) (m.base (MvPowerSeries.X 0)) (y 4) = 0 := by
    change familyRow a (rawInput σ k p y) _ (s*m.y 4) = 0
    rw [he,family_velocity_scale,m.rows,mul_zero]
  let m' : RadialModel E k d :=
    { m with
      y := y
      unit_coord := ⟨i,hs⟩
      h_nonzero := mul_ne_zero hs0 m.h_nonzero
      rows := hr }
  exact ⟨m',hs⟩

end
end QS.NineRowsGenericFibreProof
