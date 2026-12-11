module

public import QS.Proofs.CurveNoPoleICover
import Mathlib.Tactic

/-! Descent from the exponent monoid of a normalized pole. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert TStar HahnSeries LaurentSeries LaurentSubstitution
noncomputable section

/-- In the fifth-root chart the allowed indices are m times ⟨3,5⟩.
The other four charts allow all multiples of m. -/
def allowed (ch : FiniteChart) (m : ℕ) : AddSubmonoid ℕ where
  carrier := {j | ∃ a, j = m*a ∧ ch.gap a = false}
  zero_mem' := ⟨0,by simp,by simp [FiniteChart.gap]⟩
  add_mem' := by
    rintro j k ⟨a,rfl,ha⟩ ⟨b,rfl,hb⟩
    refine ⟨a+b,(Nat.mul_add ..).symm,?_⟩
    cases ch <;> simp [FiniteChart.gap,FiniteChart.exceptional] at * <;> omega

theorem allowed_iff (ch : FiniteChart) (m j : ℕ) :
    j ∈ allowed ch m ↔ ∃ a, j = m*a ∧ ch.gap a = false := Iff.rfl

/-- The number of original parameter ticks per integral power of t (bounded
spin) or its square root (wall spin). -/
def tick (ch : FiniteChart) (m : ℕ) := if ch.exceptional then 5*m else m

theorem tick_allowed (ch : FiniteChart) (m : ℕ) : tick ch m ∈ allowed ch m := by
  rw [allowed_iff]
  cases ch <;> first
    | exact ⟨1,by simp [tick,FiniteChart.exceptional],rfl⟩
    | exact ⟨5,by simp [tick,FiniteChart.exceptional,Nat.mul_comm],rfl⟩

theorem Lifted.descend {ch m k φ B} (h : Lifted ch m k φ B)
    (hs : ∀ i j, j ∉ allowed ch m → (expanded ch m k φ i).coeff (j : ℤ) = 0) :
    ∃ ψ V, Canonical ch k ψ V := by
  let F := expanded ch m k φ
  have existsP (i : Fin 3) : ∃ g, ram h.positive g = F i :=
    exists_unramified h.positive _ (h.bounded i) (fun j hj => hs i j (fun ⟨a,ha,_⟩ => hj ⟨a,ha⟩))
  choose P hP using existsP
  have atZero (i : Fin 3) : (P i).coeff 0 = (F i).coeff 0 := by
    simpa only [mul_zero,hP] using (ram_coeff h.positive (P i) 0).symm
  refine QS.CurveNoPoleIProof.descend h.positive k φ B h.germ h.delta h.t_eq P hP ?_ ?_
  · refine ⟨fun i => RegularLead_nonneg (ramify_reflect_regular h.positive.ne' (f := P i)
        (a := (F i).coeff 0) ?_), (atZero 0).trans h.x,(atZero 1).trans h.l,
        fun he => (atZero 2).trans (h.signed he),?_⟩
    · change RegularLead (ram h.positive (P i)) _
      rw [hP]
      exact regularLead_of_order _ (h.bounded i)
    · intro i j hj
      rw [← ram_coeff h.positive (P i),hP,← Nat.cast_mul]
      apply hs i (m*j)
      rintro ⟨a,ha,hf⟩
      have he := Nat.eq_of_mul_eq_mul_left h.positive ha
      simp [← he,hj] at hf
  · have H := h.spin
    cases ch <;> first | trivial | simpa only [atZero] using H

/-- Ordinary strong induction once the first outgoing coefficient has been excluded. -/
theorem support_of_first {ch m k φ B} (h : Lifted ch m k φ B)
    (first : ∀ d : ℕ, d ∉ allowed ch m →
      (∀ j < d, j ∉ allowed ch m → ∀ i, (expanded ch m k φ i).coeff (j : ℤ) = 0) →
      ∀ i, (expanded ch m k φ i).coeff (d : ℤ) = 0) : ∃ ψ V, Canonical ch k ψ V := by
  apply h.descend
  intro i j
  suffices H : j ∉ allowed ch m → ∀ i, (expanded ch m k φ i).coeff (j : ℤ) = 0 from fun hj => H hj i
  induction j using Nat.strong_induction_on with
  | ind d ih => exact fun hd => first d hd ih

end
end QS.CurveNoPoleIProof
