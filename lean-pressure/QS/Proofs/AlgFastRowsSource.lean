module

public import QS.Proofs.AlgFastRowsWithout
public import QS.Lib.ParticularPlaceN
import QS.Lib.CertSum
import Mathlib.Tactic.Ring

/-! The shared, unrestricted real-arclength identity of X218.
The two support tests and weight test can be run directly on its
remainder before passing to the fast frame. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Rows.Bridge

open HahnSeries LaurentSeries Cert RowLift PressureRowModel

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {d : PressureData} {s : ℝ} {J : Set ℝ}
  {w : Frame d s F}


open Pressure PressurePlace.Face TaylorField Filter Topology
open scoped ContDiff

theorem leading_slots : suppOk supportedSlots 39 (orAll nLeading.poly) = true := by decide +kernel

theorem leading_weight : checkWeight nLeading.poly = true := by decide +kernel

structure Source where
  args : PressureData → ℕ → ℝ → ℝ
  remainder : CPoly
  base : ∀ d i, i < 39 → args d i = vars (ParticularAlg.Rows.auxData d) i
  extra : ∀ d i, i ∈ [44,45,46,47] → args d i = fun _ => strengths d i
  slots : suppOk allowed 48 (orAll remainder) = true
  weight : checkWeight remainder = true
  n_residual : ∀ {d : PressureData} {J : Set ℝ} {l : ℝ},
    d.RegularOn J → P4 d J → l ∈ J →
    inputValue (ParticularAlg.Rows.auxData d) rowN l -
      PressureInput.val (args d) l remainder = 360 * C d 4 3 l

variable (b : Source)

theorem below {i : ℕ} (hi : i ∈ supportedSlots) : i < 39 := by
  have he : ∀ j ∈ supportedSlots, j < 39 := by decide
  exact he i hi

theorem original (h : Chart d J s) (i : ℕ) (hi : i ∈ supportedSlots) :
    Matches (raw d i) (extended d s i) := by
  have hl := below hi
  rw [extended,ite_eq_right (by omega : ¬44 ≤ i)]
  exact raw_input h _ hi

theorem assigned (h : Chart d J s) (i : ℕ) (hi : i ∈ allowed) :
    Matches (b.args (d.without 3) i) (extended d s i) := by
  rcases List.mem_append.mp hi with hi|hi
  · rw [b.base _ _ (below hi)]
    exact original h _ hi
  · have hh : 44 ≤ i := by
      simp only [List.mem_cons,List.mem_nil_iff,or_false] at hi
      omega
    rw [b.extra _ _ hi,extended,ite_eq_left hh]
    exact ⟨contDiffAt_const,by rw [taylor_const]; rfl⟩

def germ (h : Chart d J s) : state d s :=
  Subalgebra.inclusion h.orbit_le (start (residual d s))

theorem germ_match (h : Chart d J s) :
    Matches (C (d.without 3) 4 3) (germ h) := by
  have hs : ContDiffOn ℝ ∞ (C (d.without 3) 4 3) J :=
    ((axial_inputs h.regular h.center h.particular).column (le_refl 4) 3).1
  exact ⟨hs.contDiffAt (h.regular.isOpen.mem_nhds h.center),rfl⟩

theorem source_germ (h : Chart d J s) :
    eval (inputs d s) jet_N_0 + eval (extended d s) nLeading.poly -
      eval (extended d s) b.remainder = 360 * germ h := by
  have hp := Matches.row pilot_slots (raw_input h)
  have hn := Matches.row leading_slots (original h)
  have hr := Matches.row b.slots (assigned b h)
  have he := (hp.add hn).sub hr
  have ht := (Matches.int 360).mul (germ_match h)
  have hh : (fun t => eval (fun i => raw d i t) jet_N_0 +
      eval (fun i => raw d i t) nLeading.poly - eval (fun i => b.args (d.without 3) i t) b.remainder)
      =ᶠ[𝓝 s] (fun t => ((360:ℤ):ℝ) * C (d.without 3) 4 3 t) := by
    refine eventuallyEq_of_mem (h.regular.isOpen.mem_nhds h.center) fun t ht => ?_
    have hw := b.n_residual (regular h) (lower h) ht
    unfold inputValue rowN at hw
    rw [eval_append] at hw
    rw [Int.cast_ofNat]
    exact hw
  apply Subtype.ext
  exact he.2.symm.trans ((taylor_congr hh).trans (by simpa only [Int.cast_ofNat] using ht.2))

end

end QS.ParticularAlg.Fast.Rows.Bridge
