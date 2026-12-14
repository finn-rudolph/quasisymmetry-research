module

public import QS.Proofs.RankMixedJets
public import QS.Proofs.RankMixedFormal
public import QS.Statements.RankOneDisk
import Mathlib.Tactic.Ring

/-! M232. The rows of companion 14 as undivided equations.

* `row21_eq` (proved from the free identities of 12): `R₂₁ = Q = 4 DE + 2 e w m` in L with `e ≠ 0`.
* `row32_identity` (open, exact computation): `RankMixed.Row32Identity`, the evaluation of `R₃₂` giving `Da = φ`.
* `reduced_rows` (open, exact computation): `RankMixed.ReducedRows`, the evaluation of `R₂₀, R₃₁, R₄₂, R₄₃`.
* `formal_moving_arc` (open): `RankMixed.FormalMovingArc`, X157's projection, surface and curve steps for
  real power series at one center; `moving_arc_algebra` follows (`RankMixedFormal`, no analyticity).
The two exact computations are checked on free jets by `lean-pressure/gen/rank_mixed_rows.py --check`
(`swarm/M232/rank_mixed_rows_check.txt`): on free jets `ident(R₃₂) = (w/6) D² R₂₀` exactly, and the rows after
the prescriptions agree with X157/disk.py (`swarm/M232/xcheck_disk.py`). -/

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
On free jets the left side equals `(w/6) D² R₂₀` exactly (`gen/rank_mixed_rows.py`, `multipliers`), so it
vanishes where `R₂₀ = 0` on an open set.
Open: it needs the evaluation of `QS.RankOne.Data.row 3 2` from the definitions of `RankOneRows`,
`RankOneSources` (shape through degree three, sources through degree three). -/
theorem row32_identity : Row32Identity := sorry

/-- The evaluation of `Df₂` (from `R₂₀`), `R₃₁`, `R₄₂`, `R₄₃` after `R₂₀ = R₃₀ = 0` in the state jets.
Open: the same row evaluation as `row32_identity`, through degree four. -/
theorem reduced_rows : ReducedRows := sorry

/-- X157's moving-arc exclusion (lproject, lsurface, lcurve; REVIEW §4) for real power series at one center
of the arc, as in the route of M207/M212 for companion 10 (`formal_mixed_arc_S_const`).
Open: see `swarm/M232/result.md`. -/
theorem formal_moving_arc : FormalMovingArc := sorry

/-- X157's moving-arc exclusion on explicit equations, from the formal statement at the midpoint. -/
theorem moving_arc_algebra : MovingArcAlgebra := movingArcAlgebra_of_formal formal_moving_arc

end QS.RankMixed
