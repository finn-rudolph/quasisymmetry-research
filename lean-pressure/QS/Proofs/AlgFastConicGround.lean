module

public import QS.Proofs.AlgFastConicRate
public import QS.Proofs.AlgFastConicChecks

/-! All zero-weight input slots except the norm guard belong to
the curvature field. The five added slots are constants. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch ActiveClock ActiveClock.Polar Pressure

noncomputable section

def slow := [0,1,2,3,19,20,21,22,25,26,27,28,29,30,31,32,33,34,35,36,37,38]

variable {d : PressureData} {J : Set ℝ} {s : ℝ} (h : Chart d J s)

private theorem plain {i : ℕ} (hi : i ∈ slow) : state h i = lift d s i := by
  have hh : ∀ i ∈ slow, i ∈ Symbols.slots ∧ i < 40 := by decide
  obtain ⟨hl,hu⟩ := hh _ hi
  rw [lift_spec h.regular h.center h.particular _ hl]
  unfold state phasePoint
  split <;> first | rfl | omega

theorem slow_base {i : ℕ} (hi : i ∈ slow) : state h i ∈ base (polar h).k := by
  rw [plain h hi]
  have hk : (polar h).k ∈ base (polar h).k :=
    IntermediateField.subset_adjoin ℂ _ (Set.mem_singleton _)
  have hc := (base (polar h).k).algebraMap_mem
  simp only [slow,List.mem_cons,List.mem_nil_iff,or_false] at hi
  rcases hi with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact hk
  · exact inv_mem hk
  · exact hc (d.profiles.n : ℂ)
  all_goals exact hc (constants d s _)

theorem extra_zero (j : ℕ) (hj : j ∈ extra) : laurentD.intDeriv (state h j) = 0 := by
  have he : ∀ j ∈ extra, j ∈ slow := by decide
  rw [plain h (he _ hj)]
  simp only [extra,List.mem_cons,List.mem_nil_iff,or_false] at hj
  rcases hj with rfl|rfl|rfl|rfl|rfl
  all_goals
    simp only [lift,Tilt.initial,Tilt.input]
    rw [algebraMap_C]
    exact TaylorField.derivative_C _

end

end QS.Conic20
