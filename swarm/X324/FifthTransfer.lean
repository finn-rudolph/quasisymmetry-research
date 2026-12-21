module

public import FifthDraft
public import FifthTables
public import FifthStencilH
public import FifthStencilL
public import FifthStencilB
import Mathlib.Tactic.Ring

/-! Conditional reduction of X325's exact 19π statement to four lower input
tables and the three lower weighted sums. No degree-five displacement occurs
in the obligations. This file also checks the use of Π by the two consumers. -/

@[expose] public section

namespace QS.Fifth

open Pressure Quartic Pair

noncomputable section

variable {d : PressureData} {S : Set ℝ} {a A ω U V l₀ : ℝ} {f : Forces}

def toD3 {z : ℝ → ℝ} (t : Expansion d S ω z) : ConicExpansion d S ω z :=
  ⟨t.p,t.q,t.holds⟩

def toOld {z : ℝ → ℝ} (t : ConicExpansion d S ω z) : Expansion d S ω z :=
  ⟨t.p,t.q,t.holds⟩

theorem read_neg (p : Polynomial ℝ) (i : ℤ) :
    read (-p) i = -read p i := by
  by_cases h : 0 ≤ i <;> simp [Pair.read, h]

namespace Represents

variable (h : Represents d S ω (shape d 4) f) (hc : Clock d S A ω)

def slots : FifthSlots d S ω :=
  ⟨toD3 (h.qExp hc),toD3 (h.c2Exp hc),toD3 (h.c3Exp hc)⟩

theorem read2 (j : ℤ) :
    read (h.slots hc).c₅₂.p j = (1/6) *
      read (f.c A ω d.profiles.n (alpha d A ω) (eps d ω) 2).p (j-2) := by
  change read (((f.c A ω d.profiles.n (alpha d A ω) (eps d ω) 2).scale (1/6)).liftK.liftK).p j = _
  simp only [Pair.liftK, Pair.scale, read_X, read_const, show j-1-1=j-2 by ring]

theorem read3 (j : ℤ) :
    read (h.slots hc).c₅₃.q j = -(1/6) *
      read (f.c A ω d.profiles.n (alpha d A ω) (eps d ω) 3).q (j-3) := by
  change read (-(((f.c A ω d.profiles.n (alpha d A ω) (eps d ω) 3).scale (1/6)).liftK.liftK.liftK).q) j = _
  rw [read_neg]
  simp only [Pair.liftK, Pair.scale, read_X, read_const, show j-1-1-1=j-3 by ring, neg_mul]

theorem full (hn : d.profiles.n = ω) :
    (h.slots hc).H = Stencil.H f A ω d.profiles.I₂ ∧
    (h.slots hc).L A = Stencil.L f A ω d.profiles.I₂ := by
  have he : eps d ω = 0 := by rw [eps, hn, sub_self]
  have ha : alpha d A ω = d.profiles.I₂ := by rw [alpha, he, mul_zero, sub_zero]
  constructor
  · rw [← Stencil.transpose_H]
    change read (f.q A ω d.profiles.n (alpha d A ω) (eps d ω)).p 8 = _
    rw [ha, he, hn]
    rfl
  · rw [← Stencil.transpose_L]
    change read (f.q A ω d.profiles.n (alpha d A ω) (eps d ω)).p 10 -
      2 * ω * read (h.slots hc).c₅₂.p 10 + 4/3*A*ω*read (h.slots hc).c₅₂.p 11 +
      4*A*ω*read (h.slots hc).c₅₃.q 10 +
      8/3*(3*A^2+1)*ω*read (h.slots hc).c₅₂.p 12 = _
    rw [h.read2 hc 10, h.read2 hc 11, h.read3 hc 10, h.read2 hc 12, ha, he, hn]
    norm_num [Stencil.L_Q]
    ring

theorem half (hn : d.profiles.n = 2*ω) :
    (h.slots hc).B A = Stencil.B f A ω d.profiles.I₂ := by
  have he : eps d ω = ω := by rw [eps, hn]; ring
  have ha : alpha d A ω = d.profiles.I₂ - A*ω := by rw [alpha, he]
  rw [← Stencil.transpose_B]
  change read (h.slots hc).c₅₂.p 12 - (5*A^2+1)*read (h.slots hc).c₅₂.p 14 = _
  rw [h.read2 hc 12, h.read2 hc 14, ha, he, hn]
  norm_num [Stencil.B_c]
  ring

end Represents

/-- Only lower data occur here. The fourth term in Represents is the
terminal of shape 4. We can supply the assumption before or after pivots. -/
def LowerCheck : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → P5 d J → ∀ a A ω l₀ U V : ℝ, d.HasConicOn J a A ω l₀ →
      d.HasLowerWaveOn J a A ω U V → ∃ f : Forces, Represents d J ω (shape d 4) f ∧
      (a = 1 → Stencil.H f A ω d.profiles.I₂ = FifthValues.H d.profiles A ω U V ∧
                Stencil.L f A ω d.profiles.I₂ = FifthValues.L d.profiles A ω U V) ∧
      (a = 2 → Stencil.B f A ω d.profiles.I₂ = FifthValues.B d.profiles A ω U V)

theorem of_lower (check : LowerCheck) : ConicFifthSlots := by
  intro d J hne hj hr hco hp a A ω l₀ U V hc hw
  obtain ⟨f,hf,hH,hB⟩ := check d J hne hj hr hco hp a A ω l₀ U V hc hw
  have ho := clock hr hc
  refine ⟨hf.slots ho, ?_, ?_⟩
  · intro ha
    obtain ⟨h₁,h₂⟩ := hf.full ho (by rw [hc.2.2.2.1, ha, one_mul])
    exact ⟨h₁.trans (hH ha).1, h₂.trans (hH ha).2⟩
  · intro ha
    exact (hf.half ho (by rw [hc.2.2.2.1, ha])).trans (hB ha)

/-- The version taking just the shape and scalar source tables. The last
two implications are polynomial identities in their entries. -/
def TableCheck : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → ∀ hr : d.RegularOn J,
    d.CompatibleOn J → P5 d J → ∀ a A ω l₀ U V : ℝ, ∀ hc : d.HasConicOn J a A ω l₀,
      d.HasLowerWaveOn J a A ω U V → ∃ x : Lower d J ω (shape d 4),
      let f := x.forces (clock hr hc)
      (a = 1 → Stencil.H f A ω d.profiles.I₂ = FifthValues.H d.profiles A ω U V ∧
                Stencil.L f A ω d.profiles.I₂ = FifthValues.L d.profiles A ω U V) ∧
      (a = 2 → Stencil.B f A ω d.profiles.I₂ = FifthValues.B d.profiles A ω U V)

theorem of_tables (check : TableCheck) : ConicFifthSlots := by
  apply of_lower
  intro d J hne hj hr hco hp a A ω l₀ U V hc hw
  obtain ⟨x,he⟩ := check d J hne hj hr hco hp a A ω l₀ U V hc hw
  exact ⟨x.forces (clock hr hc), x.force_rep (clock hr hc), he⟩

theorem of_p6 (h : P6 d S) : P5 d S ∧ Pressure.Pi d S := by
  refine ⟨h.1, ?_⟩
  intro J hJ hne hj hr a A ω l₀ U V hc _ t
  have ho := orbit hr hc
  have hQ := zero_pair hr ho hne hj (toOld t.q₅) (fun l hl => (h.2 l (hJ hl)).2.2.2)
  have h2 := zero_pair hr ho hne hj (toOld t.c₅₂) (fun l hl => (h.2 l (hJ hl)).1)
  have h3 := zero_pair hr ho hne hj (toOld t.c₅₃) (fun l hl => (h.2 l (hJ hl)).2.1)
  simp only [toOld] at hQ h2 h3
  simp [FifthSlots.H, FifthSlots.L, FifthSlots.B, hQ.1, h2.1, h3.2]

theorem exclude_arc (existence : ConicFifthSlots) (full : FullSpeedTest) (half : HalfSpeedTest)
    (hne : S.Nonempty) (hj : IsPreconnected S) (hr : d.RegularOn S)
    (hco : d.CompatibleOn S) (hp : P5 d S) (ht : Pressure.Pi d S)
    (hc : d.HasConicOn S a A ω l₀) (hw : d.HasLowerWaveOn S a A ω U V) : False := by
  obtain ⟨t,_⟩ := existence d S hne hj hr hco hp a A ω l₀ U V hc hw
  obtain ⟨hf,hh⟩ := ht S (Set.Subset.refl S) hne hj hr a A ω l₀ U V hc hw t
  rcases hc.1 with h | h <;> subst a
  · rcases full d S hne hj hr hco hp A ω l₀ U V hc hw t with hH | hL
    · exact hH (hf rfl).1
    · exact hL (hf rfl).2
  · exact half d S hne hj hr hco hp A ω l₀ U V hc hw t (hh rfl)

end

end QS.Fifth

#print axioms QS.Fifth.of_lower
#print axioms QS.Fifth.of_tables
#print axioms QS.Fifth.of_p6
#print axioms QS.Fifth.exclude_arc
