module

public import QS.Statements.RankOneDisk

/-! M225. The free identities of companion 12 (statements/RankOneDisk.md, "Free identities"). -/

@[expose] public section

namespace QS.RankDisk

open QS.Pressure QS.RankOne
open scoped ContDiff

/-- The free change of the curl columns. -/
theorem change (d : RankOne.Data) (J : Set ℝ) :
    ∀ m : ℕ, 2 ≤ m → m ≤ 4 → ∀ f : ℝ → ℝ, ContDiffOn ℝ ∞ f J →
      ∀ i : ℕ, i < m → ∀ l ∈ J,
        coeff (d.residual (Data.addFree m (d.before m) f) m) (m - 1 - i) i l =
          d.initial m i l + coeff (d.increment m f) (m - 1 - i) i l := sorry

/-- The second column at degree two for `b = 0`. -/
theorem recentered (d : RankOne.Data) (J : Set ℝ) (hreg : d.RegularOn J) (hric : d.RiccatiOn J) :
    d.c.b = 0 → ∀ l ∈ J,
      d.row 2 1 l = 4 * deriv d.energy l +
        d.K l * (d.c.d₃ - 2 * d.s l * d.c.e + d.s l ^ 2 * d.c.j) + d.c.j / d.K l := sorry

theorem freeIdentitiesOn (d : RankOne.Data) (J : Set ℝ) (hreg : d.RegularOn J)
    (hric : d.RiccatiOn J) : d.FreeIdentitiesOn J :=
  ⟨change d J, recentered d J hreg hric⟩

end QS.RankDisk
