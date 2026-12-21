module

public import FifthDraft
public import FifthResponse
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Transported-pair entries for the lower table. This is separate from the
linear step. Compatibility is needed only for the shear split in the last lemma. -/

@[expose] public section

namespace QS.Fifth

open Polynomial Quartic

noncomputable section

/-- A complex-valued function represented by two real pairs in the b basis. -/
structure Wave where
  re : Pair
  im : Pair

namespace Wave

def Z (A : ℝ) : Wave := ⟨⟨X-C A,0⟩,⟨0,-1⟩⟩

def square (z : Wave) (A : ℝ) : Wave :=
  ⟨(z.re.prod A z.re).minus (z.im.prod A z.im), (z.re.prod A z.im).scale 2⟩

def rotate (z : Wave) (p q : ℝ) : Wave :=
  ⟨(z.re.scale p).minus (z.im.scale q), (z.re.scale q).sum (z.im.scale p)⟩

def Valid (d : PressureData) (J : Set ℝ) (ω : ℝ) (u v : ℝ → ℝ) (z : Wave) : Prop :=
  Rep d J ω 0 u z.re ∧ Rep d J ω 0 v z.im

def Mode (d : PressureData) (J : Set ℝ) (ω : ℝ) (j m : ℕ) (z : Wave) : Prop :=
  Valid d J ω (d.modes.a j m) (d.modes.b j m) z

variable {d : PressureData} {J : Set ℝ} {a A ω l₀ U V : ℝ}
variable {u v : ℝ → ℝ} {z : Wave} {j m : ℕ}

theorem base : Valid d J ω (ξ d A) (η d ω) (Z A) := by
  constructor <;> intro l hl <;> simp [Z, Pair.atK, ξ]

theorem Valid.square (hz : Valid d J ω u v z) (hr : d.RegularOn J)
    (ho : Orbit d J A ω) : Valid d J ω (reSq u v) (imSq u v) (z.square A) := by
  constructor
  · have h := (hz.1.mul hz.1 hr ho).minus (hz.2.mul hz.2 hr ho)
    refine h.congr ?_
    intro l hl
    simp [reSq, sq]
  · have h := (hz.1.mul hz.2 hr ho).scale 2
    refine h.congr ?_
    intro l hl
    simp [imSq, mul_assoc]

theorem Valid.mode (hz : Valid d J ω u v z)
    (hp : Phases J u v (d.modes.a j m) (d.modes.b j m) U V) :
    Mode d J ω j m (z.rotate U V) :=
  ⟨((hz.1.scale U).minus (hz.2.scale V)).congr (fun l hl => (hp l hl).1),
   ((hz.1.scale V).add (hz.2.scale U)).congr (fun l hl => (hp l hl).2)⟩

theorem absent (h : d.modes.AbsentOn J j m) : Mode d J ω j m ⟨Pair.empty,Pair.empty⟩ :=
  ⟨Rep.zero.congr (fun l hl => (h l hl).1),Rep.zero.congr (fun l hl => (h l hl).2)⟩

theorem quartics (hne : J.Nonempty) (hj : IsPreconnected J) (hr : d.RegularOn J)
    (hc : d.HasConicOn J a A ω l₀) :
    ∃ p₂ q₂ p₄ q₄ : ℝ, let z := Z A
      (a = 1 → Mode d J ω 4 2 (z.rotate p₂ q₂) ∧ Mode d J ω 4 4 ((z.square A).rotate p₄ q₄)) ∧
      (a = 2 → Mode d J ω 4 2 ((z.square A).rotate p₂ q₂) ∧
        Mode d J ω 4 4 (((z.square A).square A).rotate p₄ q₄)) := by
  have ho := orbit hr hc
  have hz : Valid d J ω (ξ d A) (η d ω) (Z A) := base
  have hz₂ := hz.square hr ho
  have h₂ := spin_of_pair hr.isOpen (hr.modes 4 2 (by decide) (by unfold TransportPairs.slot; decide))
  have h₄ := spin_of_pair hr.isOpen (hr.modes 4 4 (by decide) (by unfold TransportPairs.slot; decide))
  rcases hc.1 with h | h <;> subst a
  · rw [hc.2.2.2.1, one_mul, show (↑(2:ℕ) : ℝ) = 2 by norm_num] at h₂
    rw [hc.2.2.2.1, show (↑(4:ℕ) : ℝ) * (1*ω) = 2*(2*ω) by push_cast; ring] at h₄
    obtain ⟨p,q,hp⟩ := ho.spin.phases h₂ hne hr.isOpen hj ho.nonzero
    obtain ⟨t,s,ht⟩ := ho.spin.double.phases h₄ hne hr.isOpen hj (double_nonzero ho.nonzero)
    exact ⟨p,q,t,s,fun _ => ⟨hz.mode hp,hz₂.mode ht⟩,fun h => by norm_num at h⟩
  · rw [hc.2.2.2.1, show (↑(2:ℕ) : ℝ) = 2 by norm_num] at h₂
    rw [hc.2.2.2.1, show (↑(4:ℕ) : ℝ) * (2*ω) = 2*(2*(2*ω)) by push_cast; ring] at h₄
    obtain ⟨p,q,hp⟩ := ho.spin.double.phases h₂ hne hr.isOpen hj (double_nonzero ho.nonzero)
    obtain ⟨t,s,ht⟩ := ho.spin.double.double.phases h₄ hne hr.isOpen hj
      (double_nonzero (double_nonzero ho.nonzero))
    exact ⟨p,q,t,s,fun h => by norm_num at h,fun _ => ⟨hz₂.mode hp,(hz₂.square hr ho).mode ht⟩⟩

theorem lower (hc : d.HasConicOn J a A ω l₀) (hw : d.HasLowerWaveOn J a A ω U V) :
    let z := (Z A).rotate U V
    let o : Wave := ⟨Pair.empty,Pair.empty⟩
    Mode d J ω 1 1 o ∧ Mode d J ω 3 3 o ∧
    (a = 1 → Mode d J ω 2 2 z ∧ Mode d J ω 3 1 o) ∧
    (a = 2 → Mode d J ω 2 2 o ∧ Mode d J ω 3 1 z) := by
  have hz : Valid d J ω (ξ d A) (η d ω) (Z A) := base
  refine ⟨absent hw.1, ?_⟩
  rcases hw.2 with ⟨ha,h₂,h₃,h₄⟩ | ⟨ha,h₂,h₃,h₄⟩ | ⟨ha,_⟩
  · subst a
    exact ⟨absent h₄, fun _ => ⟨hz.mode h₂, absent h₃⟩, fun h => by norm_num at h⟩
  · subst a
    exact ⟨absent h₄, fun h => by norm_num at h, fun _ => ⟨absent h₂,hz.mode h₃⟩⟩
  · rcases hc.1 with h | h <;> rw [h] at ha <;> norm_num at ha

theorem inactive (ho : Orbit d J A ω) (hne : J.Nonempty) (ha : d.modes.AbsentOn J j m)
    (hp : Phases J (ξ d A) (η d ω) (d.modes.a j m) (d.modes.b j m) U V) :
    U = 0 ∧ V = 0 := by
  obtain ⟨l,hl⟩ := hne
  obtain ⟨h₁,h₂⟩ := hp l hl
  rw [(ha l hl).1] at h₁
  rw [(ha l hl).2] at h₂
  have h := ho.nonzero l hl
  constructor
  · apply mul_right_cancel₀ h
    rw [zero_mul]
    linear_combination -(ξ d A l) * h₁ - η d ω l * h₂
  · apply mul_right_cancel₀ h
    rw [zero_mul]
    linear_combination η d ω l * h₁ - ξ d A l * h₂

theorem shear (hne : J.Nonempty) (hr : d.RegularOn J) (hco : d.CompatibleOn J)
    (hc : d.HasConicOn J a A ω l₀) (hw : d.HasLowerWaveOn J a A ω U V) :
    (U = 0 ∧ V = 0) ∨ (d.profiles.j₂ = 0 ∧ d.profiles.j₄ = 0) := by
  rcases hco.2.2 with ha | hs
  · left
    rcases hw.2 with ⟨_,h₂,_⟩ | ⟨_,_,h₃,_⟩ | ⟨ha',_⟩
    · exact inactive (orbit hr hc) hne (ha 2 2 (by decide) (by unfold TransportPairs.slot; decide)) h₂
    · exact inactive (orbit hr hc) hne (ha 3 1 (by decide) (by unfold TransportPairs.slot; decide)) h₃
    · rcases hc.1 with h | h <;> rw [h] at ha' <;> norm_num at ha'
  · exact Or.inr ⟨hs.1, hs.2.1⟩

end Wave

end

end QS.Fifth

#print axioms QS.Fifth.Wave.quartics
#print axioms QS.Fifth.Wave.lower
#print axioms QS.Fifth.Wave.shear
