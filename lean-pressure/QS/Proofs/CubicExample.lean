module

public import QS.Proofs.CubicExampleTransport
import QS.Proofs.CubicExampleRoot
import QS.Proofs.DiskRowsIncrements
import QS.Proofs.CubicFirstExclusionArc
import Mathlib.Tactic.Linarith

/-! The common moving example of companions 20 and 26. The hypotheses
of halfSpeed are the two computational checks of CubicExampleRows. -/

public section

namespace QS.CubicExample

open Pressure QuarticExample

structure Example (d : PressureData) : Prop where
  regular : d.RegularOn Set.univ
  compatible : d.CompatibleOn Set.univ
  analytic : d.AnalyticOn Set.univ
  moves : d.MovesOn Set.univ
  particular : d.ParticularThrough Set.univ 2
  p5 : P5 d Set.univ
  positive : 0 < d.profiles.n
  speed : d.profiles.g * d.profiles.n = 1
  pressure : 0 < d.profiles.pp
  gc : ∀ l, 0 < d.Gc l
  active : ∀ l, d.modes.ActiveAt l 3 1
  absent : d.modes.AbsentOn Set.univ 3 3
  trig : IsTrigOn (C (d.without 3) 4 3) Set.univ
  residual : ∀ l, C (d.without 3) 4 3 l = d.modes.a 3 1 l / 5
  varies : ∃ s t : ℝ, C (d.without 3) 4 3 s ≠ C (d.without 3) 4 3 t

theorem Example.present {d : PressureData} (h : Example d) : ¬d.modes.AbsentOn Set.univ 3 1 := by
  intro ha
  have hp := h.active 0
  obtain ⟨hu,hv⟩ := ha 0 (Set.mem_univ _)
  simp [TransportPairs.ActiveAt, hu, hv] at hp

theorem Example.lateCompatible {d : PressureData} (h : Example d) :
    (allLate d).CompatibleOn Set.univ := by
  obtain ⟨hg,hb,hc⟩ := h.compatible
  rcases hc with h0 | ⟨hj,hk,_⟩
  · exact (h.present (h0 3 1 (by decide) (by unfold TransportPairs.slot; decide))).elim
  exact CubicExample.compatible hg hb hj hk h.speed

/-- At the positive root both the pressure slope and bC are positive.
Combine the unforced formulas and the genuine cubic increments. -/
theorem halfSpeed (hi : clears inverseEq [] = true) (hc : allRows = true) :
    ∃ d : PressureData, Example d := by
  obtain ⟨t, ht, he, hA, hp, hb⟩ := root
  let A := Input.amp.read t
  let w := Input.freq.read t
  let b := Input.bC.read t
  let d := force (base t) A w b
  have hn : (profile t).n ≠ 0 := ht.ne'
  have hw : w ≠ 0 := right_ne_zero_of_mul (show 2*w ≠ 0 by rw [← speed]; exact hn)
  have hr : (base t).RegularOn Set.univ := conic_regular hA hn _ _
  have hg : (base t).HasConicOn Set.univ 2 A w 0 := conic_form (.inr rfl) hA hw (speed t)
  have hd : d.RegularOn Set.univ := force_regular hr hg
  have h5 : P5 d Set.univ := force_P5 hr hg rfl (target ht he hA hi hc)
  have hu : d.profiles.g * d.profiles.n = 1 := inv_mul_cancel₀ ht.ne'
  have h₃ : d.modes.AbsentOn Set.univ 3 3 := fun _ _ => ⟨rfl,rfl⟩
  have inc := DiskRows.increments hd
  have hN (l : ℝ) : C (d.without 3) 4 3 l = d.modes.a 3 1 l / 5 := by
    rw [h5.cubic_residual inc l (Set.mem_univ _), (h₃ l (Set.mem_univ _)).1, mul_zero, sub_zero]
  refine ⟨d, hd, compatible (inv_pos.mpr ht) ?_ rfl rfl hu, analytic hd hg, conic_moves hA hw (profile t) 2,
    ?_, h5, ht, hu, hp, ?_, force_active hr hg hb, h₃,
    h5.cubic_trig inc hd Set.univ_nonempty isPreconnected_univ, hN, ?_⟩
  · change Profile.read ⟨1,0,[]⟩ t = 0
    simp [Profile.read, horner]
  · intro j m hj _ l _
    simp [d, force, show j ≠ 3 by omega]
  · intro l
    change 0 < (conic (profile t) 2 A w).Gc l
    rw [conic_Gc hA (speed t)]
    exact mul_pos (mul_pos (by norm_num) (by nlinarith)) (sq_pos_of_ne_zero hw)
  · obtain ⟨s,u,hne⟩ := force_varies hr hg hb
    refine ⟨s,u,?_⟩
    rw [hN,hN]
    exact fun h => hne ((div_left_inj₀ (by norm_num : (5 : ℝ) ≠ 0)).mp h)

end QS.CubicExample
