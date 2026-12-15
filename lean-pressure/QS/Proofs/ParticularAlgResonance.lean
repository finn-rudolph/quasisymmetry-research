module

public import QS.Proofs.ParticularAlgVariation

/-! No free coefficients after the fourth order. In the first four
orders only X₁,V₁,U₁,V₂,U₃,U₄ have to be supplied. -/

@[expose] public section

namespace QS.ParticularAlg.Fast

open LaurentSeries

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {K : IntermediateField ℂ F}
  {d : PressureData} {J : Set ℝ} {s : ℝ} {w : Frame d s F} {r : ℤ}

theorem Frame.start (w : Frame d s F) {i : ℤ} (hi : i ≤ 0) : Slots K w.X w.V w.U i := by
  unfold Slots
  rcases hi.lt_or_eq with h | rfl
  · rw [w.regular.1 _ h, w.regular.2.1 _ h, w.regular.2.2 _ h]
    exact ⟨zero_mem _,zero_mem _,zero_mem _⟩
  · rw [w.center.1, w.center.2.1, w.center.2.2]
    exact ⟨zero_mem _,one_mem _,zero_mem _⟩

namespace Earlier

variable (h : Earlier w K r) (hc : Chart d J s)
include h hc

theorem second :
    shift w.L (r-2) (w.V.coeff r) ∈ K ∨ r = 1 := by
  by_cases hr : r = 1
  · exact .inr hr
  have hi := h.indicial hc
  have hs : shift w.L (r-1) (shift w.L (r-1) (w.X.coeff r)) ∈ K := by
    rw [shift, h.horizontal _ hi.1, add_zero]
    exact mul_mem (intCast_mem _ _) hi.1
  left
  apply unshift h.horizontal ((w.nil r).2.1.shifted _) (by omega : r-1 ≠ 0)
  simpa using sub_mem hi.2.1 hs

theorem resolve (hx : r = 1 → w.X.coeff r ∈ K)
    (hv : r = 1 ∨ r = 2 → w.V.coeff r ∈ K)
    (hu : r = 1 ∨ r = 3 ∨ r = 4 → w.U.coeff r ∈ K) : Slots K w.X w.V w.U r := by
  obtain ⟨ha,hb,hc'⟩ := w.nil r
  have hi := h.indicial hc
  refine ⟨?_,?_,?_⟩
  · by_cases hr : r = 1
    · exact hx hr
    exact unshift h.horizontal ha (by omega : r-1 ≠ 0) hi.1
  · by_cases hr : r = 1 ∨ r = 2
    · exact hv hr
    exact unshift h.horizontal hb (by omega : r-2 ≠ 0)
      ((h.second hc).resolve_right (by omega))
  · by_cases hr : r = 1 ∨ r = 3 ∨ r = 4
    · exact hu hr
    exact unshift h.horizontal hc' (by omega : r-4 ≠ 0)
      (unshift h.horizontal (hc'.shifted _) (by omega : r-3 ≠ 0)
        (unshift h.horizontal ((hc'.shifted _).shifted _) (by omega : r-1 ≠ 0) hi.2.2))

end Earlier

theorem Frame.zlog (w : Frame d s F) (hc : Chart d J s) (hd : DegreeOne F) :
    w.L (w.L (w.V.coeff 2)) = 0 := by
  by_contra hn
  have h : Earlier w (⊥ : IntermediateField ℂ F) 2 := by
    refine ⟨by decide, ?_, ?_⟩
    · rintro _ ⟨c,rfl⟩
      exact w.L.map_algebraMap _
    · intro i hi
      by_cases he : i = 1
      · subst i
        exact ⟨hd.scalar w.first.1 hn,hd.scalar w.first.2.1 hn,hd.scalar w.first.2.2 hn⟩
      exact w.start (by omega)
  have hm := (h.second hc).resolve_right (by decide)
  rw [sub_self, shift, Int.cast_zero, zero_mul, zero_add] at hm
  exact hn (h.horizontal _ hm)

structure Initial (w : Frame d s F) : Prop where
  X : ∃ c : ℂ, algebraMap ℂ F c = w.X.coeff 1
  V : ∃ c : ℂ, algebraMap ℂ F c = w.V.coeff 1
  T : ∃ c : ℂ, algebraMap ℂ F c = w.U.coeff 1
  Z : ∃ c : ℂ, algebraMap ℂ F c = w.V.coeff 2

theorem Initial.recurrence (hi : Initial w) (hc : Chart d J s) :
    Recurrence w.L w.X w.V w.U := by
  refine ⟨fun i _ => w.nil i, ?_, fun K hl i hh h => Earlier.indicial ⟨by omega,hl,h⟩ hc⟩
  intro K hl hr hh
  have hs {a : F} (ha : ∃ c : ℂ, algebraMap ℂ F c = a) : a ∈ K := by
    obtain ⟨c,rfl⟩ := ha
    exact K.algebraMap_mem c
  suffices h : ∀ n : ℕ, ∀ j : ℤ, j ≤ n → Slots K w.X w.V w.U j from
    fun j hj => h 4 j hj
  intro n
  induction n with
  | zero => exact fun j hj => w.start (by omega)
  | succ n ih =>
    intro j hj
    by_cases he : j ≤ n
    · exact ih _ he
    have h : Earlier w K j := ⟨by omega,hl,fun i hi => ih _ (by omega)⟩
    apply h.resolve hc
    · rintro rfl
      exact hs hi.X
    · rintro (rfl|rfl)
      · exact hs hi.V
      · exact hs hi.Z
    · rintro (rfl|rfl|rfl)
      · exact hs hi.T
      · exact hr
      · exact hh

end

end QS.ParticularAlg.Fast
