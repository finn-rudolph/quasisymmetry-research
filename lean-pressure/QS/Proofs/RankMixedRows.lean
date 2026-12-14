module

public import QS.Proofs.RankMixedJets
public import QS.Statements.RankOneDisk
import Mathlib.Tactic.Ring

/-! M232. The rows of companion 14 as undivided equations.

* `row21_eq` (proved from the free identities of 12): `R₂₁ = Q = 4 DE + 2 e w m` in L with `e ≠ 0`.
* `row32_identity` (open): `RankMixed.Row32Identity`, the exact evaluation of `R₃₂` needed for `Da = φ`.
* `no_moving_arc` (open): `RankMixed.NoMovingArc`, X157's projection, surface and curve steps. -/

public section

namespace QS.RankMixed

open QS.RankOne

/-- `R₂₁ = 4 DE + 2 e w m` in L with `e ≠ 0` (so `b = j = d₃ = 0`), from the recentered scalar identity in
the second part of 12 (`QS.RankOneDisk`, `FreeIdentitiesOn.recentered`). -/
theorem row21_eq (disk : RankOneDisk) (d : RankOne.Data) (J : Set ℝ) (hL : d.c.InL)
    (he : d.c.e ≠ 0) (reg : d.RegularOn J) (ric : d.RiccatiOn J) :
    ∀ l ∈ J, d.row 2 1 l = Q d l := by
  intro l hl
  obtain ⟨_, hb, hj, _, hd⟩ := hL
  rw [(disk.2 d J reg ric).recentered hb l hl, hd he, hj]
  simp only [Q, E_eq_energy, w, m]
  ring

/-- The exact evaluation of the actual row `R₃₂` in L (X177/result §14, X157/lpole.py `energy`).
Open: it needs the evaluation of `QS.RankOne.Data.row 3 2` from the definitions of `RankOneRows`,
`RankOneSources` (shape through degree three, sources through degree three). -/
theorem row32_identity : Row32Identity := sorry

/-- No moving arc (X157/lproject, lsurface, lcurve; X157/REVIEW §4). Open: see `swarm/M232/result.md`. -/
theorem no_moving_arc : NoMovingArc := sorry

end QS.RankMixed
